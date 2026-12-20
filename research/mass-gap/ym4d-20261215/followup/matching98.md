# MC98. Four separated observations and bounded approximation on Wilson rows

20 December 2026 UTC. OpenAI GPT-6.3 Astra/max, delegated matching probe from f0cbe4049bfa1e5e5c73eaf00516cfb498cbf441. Same-family working argument. Use ordinary isotropic four-dimensional Wilson SU(2), probability Haar and exponent $\beta$ times the sum of plaquette half traces. No framework or empirical input. No independent verification.

**Result.** On selected phases, a single signed four-point geometry, tested at arbitrarily small fixed positive middle gaps, makes thin raw second-norm bounded readings approximable in reflected norm by uniformly bounded local ones. Uniform integrability of their squares is unnecessary. With [AR60](array60.md)'s auxiliary log heat this gives the centered edge $(3-\delta)/C_*$ there, with no rate relating the cutoff to spatial size, stationary-to-phase matching of readings, last crossing or growing-order product test. Section 3 extends this to thick ordered products with raw second-norm bounds and separated signed tests for their suffixes. It does not cover every generator of [MC97c](matching97c.md).

## 1. Finite inequality

Use either the infinite-time stationary law at finite spatial cutoff or [PH70 §1](phase70.md)'s translation invariant infinite-volume Gibbs law with its time reflection, conditional independence across full rows and positive transfer. Write $X_j$ for row $j$ and $R$ for its reversible Markov contraction, vacuum eigenvalue one, $0\le R\le I$ on the invariant row space. Take a real gauge-invariant local cylinder $F$ in $[0,w]$ with $E F^2\le 1$, allowing $w=0$. Put $v=E[F\mid X_0]$, the reflected vector $[F]$. Take integers $b\ge1$, $d\ge1$. Set
$$
 P=F\cdot\theta_{-b/2}F,\qquad Q^2=E[P\cdot\theta_{w+d}P],
 \qquad F_{J,N}=\frac1N\sum_{j=J+1}^{J+N} F\,1_{\{|F|\le 2^j\}},
$$
where $\theta_c$ is reflection around time $c$ and $J\ge0,N\ge1$ are integers. The gaps between the four readings are $b,2d,b$. Then
$$
 \boxed{\quad
 \|R^{b/2}([F]-[F_{J,N}])\|_2^2
 \ \le\ \sqrt{\frac{2(w+d)}{2b+1}}+\frac{18+2^{-J}Q}{N} .
 \quad}                                                        \tag{1}
$$
The replacement is local on exactly the old support and bounded by $2^{J+N}$. The estimate also holds for the centered difference, since subtracting the constant is orthogonal projection. The nonlocal quantities in the proof are never inserted as local readings.

Put $a=R^b v$ and $H_j(x)=\min(1,|a(x)|/2^j)$. Conditional independence gives
$$
 E[P\mid X_{w+d}]=E[F a(X_0)\mid X_{w+d}],\qquad
 Q=\|E[P\mid X_{w+d}]\|_2 .
$$
Indeed condition the reflected earlier mark first at row zero, then use the reflection at $w+d$ for the square. This uses four ordinary readings on a single path. Finite-cutoff truncations suffice. On disjoint finite supports the actual joint density is bounded relative to the product of the marginals at each fixed cutoff by the finite Wilson conditional weights, so these products are integrable for raw second-norm readings.

For real $z,z'$ and $T>0$,
$$
 |z|\,|\min(1,|z|/T)-\min(1,|z'|/T)|\le |z-z'|.
$$
When $|z|>T>|z'|$ multiply out, and otherwise use Lipschitz continuity or constancy. Consequently
$$
 |E[F a(X_0) H_j(X_0)]|
 \le 2^{-j}Q+\sqrt{2(w+d)/(2b+1)} .                             \tag{2}
$$
Indeed change the argument of $H_j$ to $X_{w+d}$. The changed term costs at most $Q\|H_j\|_2\le2^{-j}Q$. The error by Cauchy costs at most $\|a(X_0)-a(X_{w+d})\|_2$. Its square is $2\langle v,R^{2b}(1-R^{w+d})v\rangle$, and $\lambda^{2b}(1-\lambda^{w+d})\le(w+d)/(2b+1)$ on $[0,1]$ by summing the geometric series through $2b$.

Write $A=|F|$, $C=|a(X_0)|$, $D_j=F1_{\{A>2^j\}}$. Then
$$
 \|R^{b/2}[D_j]\|_2^2
 \le E[D_j a(X_0)]+2^j E[A1_{\{A>2^j\}}].
$$
Expand $[D_j]=v-[F-D_j]$ in the right slot and use Markov contraction in supremum norm. The second costs at most $2EA^2$ summed over $j$. To replace the indicator in the first term by $H_j(X_0)$ use
$$
 \sum_{j\in\mathbb Z} AC\,|1_{\{A>2^j\}}-\min(1,C/2^j)|
 \le 8(A^2+C^2).
$$
Zero factors give zero. Between the two levels count at most $1+|\log_2(A/C)|$ terms of size $AC$, above both sum a geometric series of cost at most $2AC$, and below both the error vanishes. Now $EA^2,EC^2\le1$. Apply (2), sum over the chosen $N$ indices and use convexity of squared norm. This proves (1).

## 2. Fixed physical tests

Let $m\to\infty$ be the inverse spacing, $w=o(m)$ and $b/m\to B>0$. Assume $Q$ stays bounded at each $d=\lceil\eta m\rceil$ for a list of fixed $\eta>0$ tending to zero. No common bound in $\eta$ is needed. In (1) use $J=0$, take cutoff limsup, send $N$ to infinity, then $\eta$ to zero. Thus the bounded local replacements converge in this iterated sense after the one buffer $b/2$. They also approximate uniformly on each bounded physical energy interval without that buffer, by multiplying the error in norm by at most $e^{b E/(2m)}$ through energy $E$. At any other fixed positive buffer the high-energy error is uniformly exponentially small by the two raw bounds. A single $b/m\to B$ therefore suffices.

For the phase application choose a jointly ergodic phase at each cutoff with [MA63](match63.md)'s full reflection and cone hypotheses and [AR60 §§1–2](array60.md)'s information comparison on the same laws. Bound each physical support by a fixed box, separately for each family. Use AR60's independent ordinary even auxiliary cube of side $s$, $S=s/m\to\infty$, $2u/m\sim C_*\log S$ and
$$
 G=\log\operatorname{Tr}(T_s/\|T_s\|)^{2u}\le S^{\delta+o(1)},
 \qquad G=o(S/\log S),\qquad 0\le\delta\le1,\quad C_*>0 .         \tag{3}
$$
At fixed $N$ center $F_{0,N}$ in that phase. Its raw norm is at most one. The spatial return $A$ in AR60 (1) is $O((1+u/m)^{-2})$ by MA63 (2) in the spatial direction with width $O(m)$. Its supremum is bounded by $2^{N+1}$. Thus AR60 (1) sends the norm through each $E<(3-\delta)/C_*$ to zero. Transfer back by (1) and §2. No limit of the individual clipped readings was assumed.

A common total matched completion generated by these centered buffered families, their translates and the vacuum therefore has simple vacuum and centered edge at least $(3-\delta)/C_*$. For example compare returns at any $T>T_0>0$ by first deleting the vanishing low band and bounding the rest by $e^{-(T-T_0)E+o(1)}$ times the earlier return. Pass to the limit and then increase $T$. Without (3), MA63 alone gives simplicity on these raw-bounded generators. A positive lower limit of one centered return at a fixed physical delay suffices for nontriviality. This does not prove it at an intended running or prove totality of single-row fields. For products with a nonvanishing temporal width use §3.

## 3. Thick ordered products by testing the first factor of each suffix

The same conclusion holds for an arbitrary fixed number of time-ordered thin factors at positive fixed physical gaps. For each nonempty suffix require a bounded raw second norm. Rescale by fixed constants so these norms are at most one. Assume real gauge-invariant factors of finite second norm at each cutoff. Their time widths are $o(m)$. For **each suffix**, move its first factor to $[0,w]$, denote that factor by $f$ and the suffix by $F=fG$. If $G$ is nonempty it starts at $g$, with $(g-w)/m$ tending to a positive constant. Replace the four-mark test by
$$
 P=f\,\theta_{-b/2}F,\qquad Q^2=E[P\,\theta_{w+d}P] .              \tag{4}
$$
Use the same boundedness hypothesis at arbitrarily small fixed positive $\eta$, now with $w+d<g$. Each suffix may use its own $b/m\to B>0$. The innermost marks are only the first factors. The two outer words are complete suffixes. All individual factors in (4) are strictly separated in physical time. Testing the full thick word four times would be different.

We prove the same bounded approximation for every suffix by induction from the last. Put $a=R^b[F]$. In (2) change the argument of $H_j$ from $X_0$ to $X_{w+d}$ as before. The same error uses $\|F\|_2\le1$. For the changed term condition first at zero to restore $\theta_{-b/2}F$, then use the Markov property at $w+d$. This gives
$$
 E[F a(X_0)H_j(X_{w+d})]
   = E[E[P\mid X_{w+d}]\, H_j(X_{w+d})\,\xi(X_{w+d})],
 \qquad \xi=R^{g-w-d}[G],
$$
using $[G]$ at its own first row. The first conditional expectation has norm $Q$ by reflection. For each fixed eligible $\eta$, $\xi$ has uniformly integrable squares. Indeed the induction hypothesis at the positive buffer $(g-w-d)/m$ approximates $\xi$ in row second norm to arbitrarily small cutoff limsup error by conditional predictions of uniformly bounded words. Such predictions have the same supremum bound. For a bound $D$, on $|\xi|>2D$ their error dominates $|\xi|/2$.

Consequently the changed term costs at most
$$
 Q\left(K2^{-j}+\|\xi 1_{\{|\xi|>K\}}\|_2\right)
$$
for every fixed $K>0$. Apply the dyadic comparison to the **whole** $F$ exactly as in §1. For $J=0$ the term $Q/N$ in (1) becomes $QK/N+Q\|\xi 1_{\{|\xi|>K\}}\|_2$. Take cutoff limsup at fixed $\eta,K,N$, then $N\to\infty$, $K\to\infty$, and finally $\eta\downarrow0$. This proves approximation at the chosen buffer and hence at all positive buffers by §2. It finishes the induction.

Thus the edge in §2 applies on a total system of these ordered words under (3). Convergence of the indicated signed separated expectations gives the needed $Q$ bounds. It still does not imply the raw second-norm bounds on the suffixes. The clipped representative for an entire product stays on its original support and need not factorize.

## 4. Controls and decision

**Wilson example.** Let $F^0$ be a spatial plaquette half trace in row 1. On another spatial edge there, take a gauge-invariant event of conditional probability $p$ by thresholding a different incident plaquette half trace at its conditional quantile given all other links. The one-link law is strictly positive against Haar, the half trace has continuous strictly increasing distribution on its interior, and the quantile uses just the six incident plaquette staples. Include their collar in $[0,2]$. Let $Y=(1_A-p)/\sqrt{p(1-p)}$ and $F=(F^0+Y)/2$. The raw second norm is at most one. As $p\downarrow0$ the squares fail uniform integrability, since on $A$ the bounded term cannot cancel the standardized spike. Conditioning on the chosen edge kills every monomial containing its $Y$ in the separated four-point test, and gives $[F]=[F^0]/2$. Thus $Q\le1/4$ uniformly. The centered reflected row plaquette has positive norm at finite positive delay at fixed cutoff by full support and [PH70 (1)](phase70.md)'s injectivity. This is no uniform lower.

**Hidden level and width restriction.** In the comparison chain with rare mass $p$ and transition $K_t=r^t I+(1-r^t)\Pi$, $\Pi$ redraw from stationarity, put $r=e^{-g/m}$ and let $p\downarrow0$. For the row mark $F=1_{\{X_0=1\}}/\sqrt p$ the centered return at gap $b$ is $(1-p)r^b$ and
$$
 Q^2=K_b(1,1)^2 K_{2d}(1,1)/p.
$$
It diverges for fixed physical gaps with bounded $g$. The centered normalized row escapes every uniformly bounded reading, by its vanishing first absolute moment, and becomes static when $g\to0$. An independent such factor adds at most $\log 2$ to log heat. It fails the selected-phase spatial tests if kept spatially constant.

For $w/m\to W>0$ and fixed $g>0$ instead take the event $X_0=1,X_w=0$ divided by $\sqrt{p h}$ where $h=K_w(1,0)$. Then $v=1_{\{X_0=1\}}\sqrt{h/p}$ and $E[P\mid X_w]=1_{\{X_w=0\}}h K_b(1,1)/(1-p)$. Thus
$$
 Q^2=h^2 K_b(1,1)^2 K_{2d}(0,0)/(1-p),\qquad
 \text{centered return}=h(1-p)r^b .
$$
The test stays bounded while the return stays positive, again invisible to bounded words. This adapts the transition control of [MA62 §5](match62.md). Temporal thinness cannot simply be dropped in the reversible Markov argument. For this transition (4) with $f=1_{\{X_0=1\}}/\sqrt{ph}$, $G=1_{\{X_w=0\}}$ gives $E[P\mid X_0]=1_{\{X_0=1\}}K_b(1,1)/p$, so the revised test diverges just as for the rare row. This is not a Wilson counterexample.

**Gapped and massless controls.** On the free scalar spatial torus with infinite time and mass $M$ fixed positive or $1/S$, any centered real unit-variance smeared Gaussian row has $Q^2\le3$ by pairing and covariance Cauchy. With dispersion $\sqrt{M^2+|2\pi k/S|^2}$, at $\tau=C_*\log S$ the Bose log heat is the sum of $-\log(1-e^{-\tau\sqrt{M^2+|2\pi k/S|^2}})$. For $C_*M>3$ fixed it tends to zero by $\sqrt{M^2+|q|^2}\ge(1-\epsilon)M+\epsilon|q|$ and three geometric sums for small $\epsilon>0$. For $M=1/S$ already $|k|_\infty\le S/(12\tau)$ costs at least order $(S/\tau)^3$. Smooth smears with nonzero integral see arbitrarily low energies in that limit, as the row density in momentum is proportional to $|\widehat f(q)|^2/(2|q|)$, integrable locally in three dimensions. Both pass the fourth test. The log heat hypothesis discriminates.

**Outside comparison.** Suvrit Sra, [A spectral Blakley–Roy inequality for nonnegative matrices, Theorem 1.2 and (2.1)–(2.5)](https://hexagonmath.org/pdf/2610.00624#page=2), alternates conditional transitions and their reversals on a finite path, preserving pair marginals with odd repetitions. Symmetry keeps edge weights and the remaining entropy loss is charged at the ends. For a finite reversible positive row kernel $K$ and nonnegative mark $h$, sandwich its symmetric stationary-coordinate matrix by $\operatorname{diag}\sqrt h$ and test on $\sqrt{\pi h}$. The three-edge case reads $(E h_0 h_1)^3\le (E h)^2 E h_0 h_1 h_2 h_3$, also immediate by spectral Jensen when $K$ is positive semidefinite. Signed Wilson marks cannot be substituted into the nonnegative construction. The proof above uses the same path reversal at the middle cut and a clipped conditional prediction instead. No outside inequality is required.

**Next test.** On a proposed row algebra first bound the actual signed four-point functions at one fixed outer gap and arbitrarily small positive middle gaps and exhibit a surviving centered return. For thick ordered products test (4) beginning at the last factor, retaining the raw suffix tests. The heat upper, total matching and physical calibration remain open. Reviewed the active slow-sector part, MC97c, FA97b, MA57, MA60–63, PH70, PE55, AR60 and GA30. Searched main and open PRs for reflection positivity, thermal trace and Yang Mills, including the #10132 lead, and external path inequalities. [Exact finite diagnostics](matching98.py) test (2), the dyadic comparison, a wrong gap and both rare controls. They do not verify the phase inputs or prove (3).
