# Equal-time cube test with a band of unknown rank

Working argument, 15 December 2026. No independent standing. The missing Wilson estimate is stated in (S). I found no failure of the algebra from (2555) through Theorem 1204 on its stated hypotheses. I checked the transition to (2443) and its positive-energy spectral consequence. I did not rederive the matching of observables, reconstruction, character selection, or the construction behind the ordered lists.

## Inputs and target

The source is [the ordinary cube argument, §§708–712](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L39674-L39938), credited there to OpenAI gpt-6.3-astra. I use (1017) at L16718–16739, (1691) at L26692–26701, (2541) at L39493–39509, (2554)–(2556) at L39678–39700, and the conditional interface (2443) at L38100–38134. A search for positive Wilson transfer and thermal trace criteria found Martin Lüscher's [physical positivity result](https://doi.org/10.1007/BF01614090) and Deep Bhattacharjee, Ushashi Bhattacharya, James Montgomery Lockwood, Tristan Romanov, Ikailo John Sessford and Sanjeevan Singha Roy’s conditional single-scale [preprint 202611.1282](https://www.preprints.org/manuscript/202611.1282). No step below depends on either. Positivity at finite cutoff alone supplies far less than these inputs.

Assume a single ordinary matched extraction, refining at each fixed physical rectangle, with all sides above a fixed threshold. After the common four-volume subtraction let

$$
F(t;L)=e^{t\beta(L)}M(t;L)=\sum_i e^{t\alpha_i(L)},\qquad
M(t;L)=\sum_i e^{-tE_i(L)},\qquad
\alpha_i=\beta-E_i.
$$

Assume finite traces, full permutation symmetry, continuous ordered heat weights, $0=E_1\le E_2\le\cdots$, and zero weights for missing positions. Here $\beta(L)=|L|p_3(L)$ is the spatial volume times the nonnegative, coordinatewise decreasing excess density with time opened. Write $A(s)=s\beta(s^3)=O(s^2)$ and $G(s)=\log F(s;s^3)$. Assume the ordered variation (1017) with (2556). When one spatial length changes from $y$ to $z\ge y$ with spectators fixed and earlier $v<y$, the quantity $E_i(y)+k(v)-k(y)$ varies by factors in $[R^{-1},R]$ with $R=(z-v)/(y-v)$ and $0\le k(w)\le\beta(w)$, suppressing the spectators. The earlier length must also exceed the fixed threshold. The derivative of $G$ exists as in §708, by separate heat sums, local bounds, and secant bracketing of partial derivatives.

**Claim.** There is an absolute $d_0>0$ such that for $0<d\le d_0$ the following is sufficient on **every sufficiently large cube**. For each such $s$ there is a finite rank $r\ge1$ such that, writing $y_i=sE_i(s^3)$,

$$
 y_r\le d,\qquad e^{-y_{r+1}}\le d,\qquad
                  \sum_{i>r}e^{-y_i}\le d r. \tag{S}
$$

Then the rank is eventually constant, its energies tend to zero, and $\liminf_{s\to\infty} E_{r+1}(s^3)>0$. The rank and size where the estimate starts may affect the final lower bound. Given all extra hypotheses of Theorem 1153 with trivial twist, this gives its conclusion for the selected theory. It says nothing about other extractions.

A sufficient partition-only test uses the times **$s,2s,3s$** at spatial side $s$, in place of $s/8,s/4,3s/8$. Set $Z_j=Z(js;s^3)$ with common tuning and use a small absolute tolerance for

$$
 \frac{Z_1^2}{Z_2}-\frac{Z_1Z_2}{Z_3}.
$$

Indeed, with $x_i=e^{-y_i}$, $m_j=\sum x_i^j$, $a=m_2/m_3$, this is $(m_1/m_2)\sum_i x_i(1-a x_i)^2$. If it is at most $e$, then $1\le a\le1+\sqrt e$ from $x_1=1$, the total for $x_i\le 1/2$ is at most $16e$, and the other $y_i$ are $O(\sqrt e)$. Thus (S) follows for small enough $e$. The original test at $s/8$ also implies (S), by taking eighth powers. The individual exclusion in (S) matters. Dividing the partition defect by the first ratio alone hides a single middle level among many ground positions.

## 1. Entropy controls the derivative at the endpoint

The rank cannot change on the connected tail of sizes by continuity of the two bordering ordered weights and the forbidden interval. Write $B(s)=G(s)-\log r$. Then $B(s)=A(s)+O(d)$ by (S). With $\mu=\sum y_i e^{-y_i}/M(s;s^3)$, permutation symmetry gives

$$
 \frac{dG}{d\log s}=4(A-\mu).
$$

The source's derivative estimate uses an earlier heat time. At the endpoint the same tail mass alone would leave its first moment uncontrolled. Instead take $u=s/2$. In going from $F(u;u^3)$ to $F(u;s^3)$, increase the last three lengths one by one. Each increase of log trace is bounded above by the added four-volume times $p_3(u^3)$ by reading that coordinate as time and using decrease of $M$. Hence

$$
 \log M(u;s^3)\le G(u)+7A(u)\le\log r+8A(u)+O(d).
$$

Let $w=r^{-1}\sum_{i>r} e^{-y_i}\le d$. Under the omitted weights normalized by $rw$, Jensen applied to $e^{y_i/2}$ gives

$$
 (rw)^{-1}\sum_{i>r} y_i e^{-y_i}
       \le 2\log\frac{M(u;s^3)}{rw}.
$$

Omit this step for zero tail. Since $M(s;s^3)\ge r e^{-d}$, we get $\mu(s)\le C d\log(1/d)+C d A(s/2)$, uniformly in rank. Integrating the identity for $B(s)/s^4$ **only to $2s$** yields

$$
 A(s)\le A(2s)/16 + C d\log(1/d)+ C d\sup_{s/2\le v\le s}A(v).
$$

For detail on absorption take $s_*$ beyond onset and $S\ge 2s_*$. Multiply by $w_S(s)=\min\{(s/S)^3,(S/s)^3\}$ and take the supremum on $s\ge s_*$. This supremum of $w_S A$ is finite by $A=O(s^2)$. On $s\ge2s_*$ the two terms involving $A$ cost at most $(1/2+8Cd)$ times it. On the initial compact interval the weighted value vanishes as $S\to\infty$. Thus $\limsup A\le C' d\log(1/d)$.

## 2. Wide boxes with control on individual positions

For $p$ sufficiently large and every spatial triple $L\in[p,8p]^3$,

$$
 \max_{i\le r}|p\alpha_i(L)|\le h,\qquad
 \max_{i>r}e^{p\alpha_i(L)}\le h,\qquad F(p;L)\le 2r, \tag{W}
$$

where $h=h(d)\to0$. For the first two bounds change the cube $p^3$ one length at a time using $v=p/2$, $R\le15$. All encountered $p\beta$ and $p k$ including earlier lengths are $O(d\log(1/d))$ by density monotonicity and the bound on $A$. Thus $pE_i$ at the end is between $15^{-3}y_i-O(d\log(1/d))$ and $15^3y_i+O(d\log(1/d))$ with $y_i$ taken at $p$. For the last bound use the same added-volume argument as in step 1, obtaining $\log F(p;L)\le G(p)+(8^3-1)A(p)$. All constants are fixed before shrinking $d$.

## 3. From individual control to exponential decay

For $p\ge X$, $L\in[p,4p]^3$ let $J(X),D(X)$ be the suprema of $Q=\sum_{i\le r}(p\alpha_i)^2$ and $T=\sum_{i>r}e^{p\alpha_i}$, respectively. Both are finite by (W). Write $J,D$ for brevity.

First $J\le C D$ by the triangle of Lemma 1202 with ratio two. Indeed at a shortest spatial side $t$, hold the other two lengths fixed and use $x,y\in\{t,2t,4t\}$. Symmetry gives
$$
 \frac{F(x;y,\ldots)-r}{xy}
 = f(y)+x q(y)+O(h x q(y)+D/t^2),
 \quad f(y)=\frac{\sum_{i\le r}\alpha_i(y)}{y},
 \quad q(y)=\frac{\sum_{i\le r}\alpha_i(y)^2}{2y}.
$$
Expand at time $x$ using (W) at time $t$. Sum differences between orientations $(t,2t),(2t,4t),(4t,t)$ and their reversals to cancel $f$. This gives $q(t)\le(3/2)q(2t)-(1/2)q(4t)+O((hJ+D)/t^3)$. Multiply by $2t^3$, use $p\le t$, and take suprema to get $J\le(3/4+Ch)J+CD$.

Next extend the ranges to $[p,8p]^3$ at **fixed time $p$** at cost $Q+T\le C D$. Change one interval at a time, writing $z$ for the changing length with the two others held in their current ranges. Use
$$
 V(z)=F(p;z,\ldots)-2F(3p/2;z,\ldots)+F(2p;z,\ldots)
      =\sum_i b_i(1-\sqrt{b_i})^2,\quad b_i=e^{p\alpha_i(z)}.
$$
By (W), $V$ is bounded above and below by absolute positive constants times $Q+T$. Cross each of its three traces to time $z$. Their new spatial lengths $p,3p/2,2p$ all belong to the old interval. On $p\le z\le8p$, each crossed trace is affine in $z$ up to $O(D)$ by Taylor expansion of the leading terms with old square sum $O(D)$ and by the old tail bound at $p$. Thus $V$ differs from an affine function by $O(D)$ throughout. At $z=p,2p$ it is already $O(D)$. Linear extrapolation proves the assertion for the enlarged interval. Three steps incur only a fixed constant.

Finally at $L\in[2p,8p]^3$ the tail at $2p$ is the sum of squares of the omitted weights at $p$. Therefore
$$
 D(2X)\le\min\{C h D(X),\ C^2D(X)^2\}.
$$
Choose $d_0$ small enough to make $C h<1/2$. The first estimate makes $D$ small even when $r$ is huge. Once $C^2D(X_0)\le1/2$, the second gives $C^2D(2^jX_0)\le2^{-2^j}$, enlarging $C$ to at least one. Since $\beta\ge0$, this yields $E_{r+1}(s^3)\ge(\log 2)/(2X_0)$ for $s\ge X_0$. The first $r$ energies are at most $d/s$. At a growing sequence of cubes take sufficiently fine matched cutoffs in each, approximating the first $r+1$ weights with the accuracy needed there. A missing next position permits arbitrarily large approximating energy. This supplies (2443) with vanishing errors.

## Test and unresolved step

Run `python3 tests/scrutiny.py` from the investigation root. Rational lists test the exact defect, entropy input via weighted AM–GM, the crossed filter, the triangle cancellation and tail squaring. A hidden middle level and a changed filter sign are negative controls. These tests do not verify the inputs on Wilson fields. In particular (S) on arbitrarily large physical sizes is open. The all-sizes proof uses a connected tail and differentiation. It gives no single-size or sparse-grid conclusion without additional arguments.

## A separate single-size version with one ground-energy difference

This variant uses the finite-rank criterion (428) and Theorems 142 and 144 (L7094–7118 and L7144 onward), with their own matching assumptions. Theorem 479 (L16633–16644) asks for an earlier **heat sum** and a small individual weight. Here only a difference of **leading logs** at two spatial shapes is needed in addition to the equal-time count and one ordered weight. The dependence on rank may be severe.

Fix a finite integer $r\ge1$, $a=32(r+1)$, $b=2a-1$, and a fixed physical $s$ with $v=s/2$ above threshold. Assume also, as in (2556) and Lemma 1205, that $k$ is decreasing and convex. Define

$$
 P=s^4[p_3(v,s,s)-p_3(s,s,s)]=2s\beta(v,s,s)-s\beta(s,s,s).
$$

This cancels the bulk. If $M(s;s^3)\le B$ and

$$
 s E_{r+1}(s^3)\ge C_r(1+\log B+P), \tag{P}
$$

then the limiting version of (428) holds at $2s$ with a strict margin, for a constant depending only on $r$. The difference $P$ is unproved at the required cost. Finiteness of $P$ at each fixed $s$ alone does not establish (P).

**Proof.** Starting at $s^3$, lengthen each of the three coordinates once, to at most $a s$. Set $U=p_3(v,s,s)$. At every step the density if that coordinate is replaced by $v$ is at most $U$ by monotonicity and symmetry. The density as a function of that coordinate $y$ is $p_2+k(y)/(yL_2L_3)$, with spectators denoted by $L_2,L_3$. This is convex because $k$ and $1/y$ are nonnegative, convex and decreasing. Hence by secants the new deficit $U-p_3$ is at most $1+(as-s)/(s-v)=b$ times its old value. All these deficits are bounded by $b^3 P/s^4$.

For $s\le z\le as$ the decrease $k(v)-k(z)$ is at most $vL_2L_3[p_3(v,L_2,L_3)-p_3(z,L_2,L_3)]\le a^2b^3P/(2s)$, by $p_3\ge p_2$. Thus (1017) with $R\le b$ at each step gives
$$
 s E_i(L)\ge b^{-3}s E_i(s^3)-3a^2b^3 P/2.
$$
The same volume comparison as in step 1 gives $\log M(s;L)\le\log B+a^3b^3 P$ after subtracting the final leading log. For $D_r$ the elementary symmetric sum of degree $r+1$ of normalized weights at $2s$, every monomial contains an omitted index. The omitted sum at $2s$ is at most $e^{-sE_{r+1}(L)}M(s;L)$. Consequently
$$
 D_r(2s;L)\le e^{-s E_{r+1}(L)} M(s;L)^{r+1}/r!.
$$
In particular (P) makes this at most $\epsilon_r/2$ on $[2s,as]^3$, with $\epsilon_r$ from Theorem 142. One can take $C_r=b^3[1+|\log(\epsilon_r/2)|+(r+1)+((r+1)a^3+3a^2/2)b^3]$.

For the continuum consequence require convergence of the normalized heat sums at the finitely many multiples $2js$, $1\le j\le r+1$, uniformly over the indicated shapes including nearby mesh roundings, along the choices of Theorem 144. Newton identities then transfer the bound with slack to fine meshes at rounded $2s$. The upper spatial side is precisely $16(r+1)$ times that rounded length. Theorem 144 still requires cofinally many physical periods with arbitrarily fine meshes at each, the prescribed matching, and a common finite upper bound on this physical test size. Its removal of the first $r$ exceptional positions uses the additional continuum inputs of §51. There is no inference of (2443) from (P) alone.

There is also a quantitative comparison with (1008) on these matched limits. Replace $v$ by $q s$ for any $1/2\le q<1$ and $b$ by $(a-q)/(1-q)$. Replace $3a^2/2$ in the constants by $3a^2$ since $v\le s$. The identical secant and variation arguments apply. Cross the rectangle $(qs,s,s,s)$ to find
$$
 q P=\log M(qs;s^3)-\log M(s;qs,s,s)\le\log M(qs;s^3),
$$
where $P=s^4[p_3(qs,s,s)-p_3(s^3)]$. Thus with a count bound $M(qs;s^3)\le B_0$, the sufficient individual threshold is $sE_{r+1}\ge C'_r(1-q)^{-6}(1+\log B_0)$. This gives a power dependence for the log threshold on the margin to equal time. The earlier count bounds both terms in (P), so dispensing with it still requires control of the opened pressure difference.

### Polynomial dependence on rank with the momentum input

Under the additional hypotheses of [the one-box argument](one-box.md), the fixed-rank constant in (P) can be replaced by an absolute constant in the following form. Use $v=s/2$, $P$ as above and $B=M(s;s^3)$. A sufficient test is
$$
 s E_{r+1}(s^3)\ge C\big[r^4+\log B+P\big]. \tag{P3a}
$$
Indeed apply just the secant and variation step with $a=2$, $b=3$. At $L=(2s)^3$ it gives
$$
 s E_{r+1}(L)\ge s E_{r+1}(s^3)/27-162 P,\qquad
 \log M(s;L)\le\log B+216 P.
$$
Now use (P2) of the one-box argument at spatial side $2s$ with its automatic prime. Its earlier count is precisely $M(s;L)$. Choosing $C$ sufficiently large proves the claim, conditional on that argument and its imports. No momentum labels from the initial cube need to be transferred in these first three length changes. By the crossed identity above $\log B+P\le 3\log M(s/2;s^3)$. Thus (P3a) also covers the sufficient regime of (P2) up to absolute constants. This comparison gives no estimate on either measured combination for the Wilson model.

### Why the earlier side cannot simply disappear from this proof

An exact counterexample applies to arguments using only symmetry and positive transfer spectra on integer boxes with **every side at least $n$**. For $n\ge4$, $c=1/8-n^{-5}$, take
$$
 Z(t;L)=1+2^{ct|L|-(t-n)\prod_{i=1}^3(L_i-n)} .
$$
It is symmetric in all four lengths. In each reading the second term is a power of $2^{c|L|-\prod_i(L_i-n)}$ with integer multiplicity $2^{n\prod_i(L_i-n)}$. At $n^3$ the largest base is simple and $M(n;n^3)=1+2^{-c n^4}$. On $(2n)^3$ the largest base is again simple, but the next base $2^{-8/n^2}$ has multiplicity $2^{n^4}$. With spacing $1/n$ its excitation energy is $8\log(2)/n$. Thus even a count exponentially close to one at equal time cannot give a uniform physical first gap over these doubled boxes from those restricted premises. The multiplicity formula can cease to be integral below the starting side. This construction supplies neither the earlier lengths nor Wilson matching. The divergent multiplicity also violates the required uniform compact heat bounds.
