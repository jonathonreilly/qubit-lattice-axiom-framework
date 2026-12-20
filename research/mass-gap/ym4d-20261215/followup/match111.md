# RM111. Rare readings, finite rank and a positive band on the same running

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, matching probe. Same-family working argument, independent verification open. No framework axiom, empirical scale or independent standing. The upper on the transfer trace and the continuum identification remain hypotheses.

## 1. Quantifiers

Take the ordinary isotropic pure four-dimensional SU(2) Wilson Gibbs law, probability Haar and exponent $\beta$ times the sum of half traces. Use [MI107 §§1–2](mixtures107.md) with the component hypotheses of [PH70 §1](phase70.md), [MA63 §§1–4](match63.md), the stationary path extension of [PE55 §1](period55.md) and the component symmetries of [CY110 §1](cylinder110.md). At each coupling take the infinite-volume Gibbs mixture $\mu=\int\mu_i\,d\rho(i)$ **first**. Choose dyadic inverse spacings $m\to\infty$ and, separately, periodic spatial cubes of even side $s$ with $S=s/m\to\infty$. Write $R$ for the cube transfer divided by its actual Perron value $\lambda_s$, including temporal integration and both spatial half weights, and $1=r_0>r_1\ge\cdots\ge0$ for its eigenvalues. With infinite-volume pressure $p$ write
$$
 d=\log\lambda_s-s^3p,\qquad a=md,\qquad
 0\le a\le (14/S)\log\operatorname{Tr} R^{s/2}.
$$
Here $a$ denotes an error parameter, not a lattice spacing.

For local gauge-invariant future readings $F=F_m$ of support in a fixed physical box and positive physical buffer let
$$
 b_i^2=E_i|F|^2,\quad \int b_i^2\,d\rho\le D^2<\infty,\quad
 \sigma_i^2=\operatorname{Var}_i(|F|^2).
$$
Allow infinite fourth moments. Use the actual translated reflected Grams, including each required whole product, with constants, on a common strongly continuous matched completion. Totality is needed only for whole-space conclusions. In particular a contradiction to nonsimplicity may use a single positive-band witness.

**Finite-rank exclusion.** Suppose $a\to0$. On any open energy interval $I\subset(0,\infty)$ for which
$$
 \#\{j:-m\log r_j\in K\}=o(S^3)
       \qquad\text{for every compact } K\subset I,                 \tag{1}
$$
the matched projection of $F$ is zero provided
$$
             \int\min\{b_i^2,\sqrt a\,\sigma_i/S\}\,d\rho=o(1).
                                                                    \tag{2}
$$
Use $-\log0=+\infty$. If $a=0$ the path comparison is exact and no moment condition beyond $D$ is required. The same conclusion holds by uniform reflected-norm approximation by families meeting the estimate, as the proof excludes each fixed filter already before matching. In particular uniformly integrable raw squares suffice by ordinary clipping. A different sufficient condition allowing nonuniform tails is $\|F\|_\infty\sqrt a=o(S)$, since $\sigma_i\le\|F\|_\infty b_i$.

Consider in particular even $B$ with $B/m\sim C_*\log S$, $0<C_*<\infty$, and the hypothesis
$$
               \operatorname{Tr} R^B\le2+O(S^{-\alpha}),\qquad \alpha>0.   \tag{3}
$$
Then (1) holds below $3/C_*$ since the count through any $E$ is at most $e^{EB/m}\operatorname{Tr}R^B$. We have $a=O(S^{-1})$. Thus $\|F\|_\infty=o(S^{3/2})$ suffices at bounded raw second norm.

If the matched vacuum is nonsimple, the same argument excludes $(0,(3+\alpha)/C_*)$ for every family with $\log(2+\|F\|_\infty)=o(S)$ and bounded raw second norm. The family detecting nonsimplicity need only have bounded integrated raw second norm. Consequently **one** such positive-band witness under (3) implies simplicity even on a larger total matched space of raw second-norm bounded generators. The larger space needs its own positive-energy tests. No matching assumption is imposed on arbitrary finite-volume eigenvectors.

## 2. Activating the doublet without uniform integrability

If the vacuum is nonsimple, totality supplies a generator whose projection onto the time kernel orthogonal to constants is nonzero. By MI107 (2), with $c_i=E_i F$, along the matched sequence
$$
 \iint|c_i-c_j|^2\,d\rho(i)d\rho(j)\ge 2v>0 .
$$
But the same integral of $b_i^2+b_j^2$ is at most $2D^2$. At each cutoff choose a pair satisfying the inputs with nonzero difference and $|c_i-c_j|^2\ge (v/(2D^2))(b_i^2+b_j^2)$. Rotate by a complex scalar of modulus one and take the real part, making the mean difference real positive. At a common time average over a $J^3$ spatial grid at even stride $w$ enclosing all support widths with margins, $w=O(m)$. In phase $k=i,j$ the variance is at most $C b_k^2/J^2$ by [MI107 §4](mixtures107.md). Threshold this mean at the midpoint of the two real component means. By Chebyshev, for **fixed** sufficiently large $J$ the resulting indicator has component means separated by at least $1/2$. It is bounded and still local of fixed physical width. The pair and threshold may change at every cutoff. There is no lower bound on either component probability.

Now use the finite-volume implication [CY110 (1)–(2)](cylinder110.md) under (3), with its remaining assumptions. It gives
$$
       sd+1-r_1^s=O(e^{-cS}),\qquad
       \sum_{j\ge2} r_j^B=O(S^{-\alpha}).
$$
The second estimate uses $B<s$ eventually. Hence (1) holds for compact positive intervals below $(3+\alpha)/C_*$ by counting at most two extra modes, and $a=O(e^{-cS}/S)$. This proves the advertised improvement once (1)–(2) are established. In particular the argument giving the doublet did not clip an unbounded normalized generator at any fixed level.

## 3. A single clipping of all spatial readings

Work in one component. Use the same even stride $w$ with $w\asymp m$, fitting all times in $[0,w]$. Put a $J^3$ grid of spatial translates $F_z$ strictly in the inner half-side box of PE55, now $J\asymp S$, $N=J^3$. Set $Y=N^{-1}\sum_z|F_z|^2$. Applying MA63 (1) to $|F|^2-b_i^2$ gives
$$
                E_iY=b_i^2,\qquad \operatorname{Var}_i Y\le C\sigma_i^2/S^2.   \tag{4}
$$
Indeed integrating the time angle leaves spatial density bounded by $C\sigma_i^2/|q|_\infty$. The averaging multiplier has squared modulus at most one and integral $J^{-3}$ against probability Haar. Integrate within radius $1/J$ directly and pay the supremum of the density outside.

For a positive threshold $L_i\ge2 b_i^2$, take $\widetilde F_z=F_z 1_{Y\le L_i}$ on the **same slab** for every $z$. Its reflected copy uses the reflected threshold rule. The omitted average raw square is
$$
       E_i[Y1_{Y>L_i}]\le 4\operatorname{Var}_i(Y)/L_i,
$$
since $Y-b_i^2\ge Y/2$ there. This use of a spatially extensive slab is confined to the comparison. The original matched readings retain their local supports.

Fix a nonnegative integer $j$ and let $t=2w+jm$. On the path space of the finite stationary cube $P_s$ use PE55 (2) with this component. Denote the root of its full extension on $[0,t]$ by $u$ relative to $P_s$, and the two endpoint roots by $l_e=\ell(X_e)$ for $e=0,t$. Then $\|u-l_e\|_2\le\sqrt{td}$, and the same row vector $\ell$ works at every $j$. On each end form a map with $N$ columns into $L^2(P_s)$ using $u$ times the original readings at that end, with geometric time reflection on the left and complex conjugation supplied by the inner product. Approximate it by the map with columns $l_e$ times the clipped readings on that end. By the triangle inequality the Hilbert–Schmidt error divided by $\sqrt N$ is at most
$$
          (4\operatorname{Var}_i(Y)/L_i)^{1/2}+\sqrt{L_i td}.
$$
The first term uses the exact reproduction of the inner history and component reflection symmetry. The second uses the pointwise bound on the entire **average** of squared clipped readings before multiplying by $|u-l_e|^2$.

For $a>0$ use $L_i=2b_i^2+\sigma_i/(S\sqrt a)$ if $\sqrt a\,\sigma_i/S<b_i^2$. Otherwise approximate by the zero map. Zero-norm cases use zero. Thus the normalized error on either end is at most $C_j\epsilon_i$ with
$$
           \epsilon_i^2=a b_i^2+\min\{b_i^2,\sqrt a\,\sigma_i/S\}.
$$
The choice is independent of $j$. At $a=0$ use the original readings with the exact roots. Define $V_i$ with columns $K_{\widetilde F_z}\ell$, where $K$ is the marked finite-cube slab transfer from its first row, taking zero in the omitted cases. In the exact case these columns are defined in second norm by conditional expectation. By the Markov path formula, the product of the two approximate maps, taking the adjoint on the left, is $V_i^*R^{jm}V_i$. For $j=0$ this is $V_i^*V_i$.

Let $U_i$ have columns $[F_z]_i$ in the component reflected space, and $R_i$ denote its one-step transfer. The corresponding original product is $U_i^*R_i^{jm}U_i$. Each original map has normalized Hilbert–Schmidt norm $b_i$. Subtract products and use $\|A^*B\|_1\le\|A\|_{\rm HS}\|B\|_{\rm HS}$, by trace duality and Cauchy. The trace norm obeys
$$
 N^{-1}\|U_i^*R_i^{jm}U_i-V_i^*R^{jm}V_i\|_1
            \le C_j(b_i+\epsilon_i)\epsilon_i .                   \tag{5}
$$
Under (2) its right side tends to zero in component integral by Cauchy. No summation of $N^2$ absolute entry errors is involved.

## 4. Project before integrating over phases

For $0\le f\le1$ continuous supported on compact $K\subset I$, regard $f(E)$ as a continuous function of $e^{-E}$ on $[0,1]$, zero at both endpoints. Approximate it uniformly within $\delta$ by a fixed polynomial. Equation (5) gives
$$
 N^{-1}\|A_i-C_i\|_1
 \le C_{f,\delta}(b_i+\epsilon_i)\epsilon_i+C\delta(b_i^2+\epsilon_i^2),
 \quad A_i=U_i^* f(-m\log R_i)U_i,\quad C_i=V_i^* f(-m\log R)V_i .       \tag{6}
$$
For the uniform remainder use $\|U_i\|_{\rm HS}^2\le Nb_i^2$ and (5) at zero. Both matrices are positive. By (1) the rank of $C_i$ is at most $k=o(N)$ uniformly.

For every projection $P$ of rank $r\le N$,
$$
                N^{-1}\operatorname{Tr} P A_i\le C b_i^2(r/N)^{2/3}.     \tag{7}
$$
The filter kills constants, so subtract the component mean from all original columns first. Reflected norm is bounded by raw norm and $f\le1$. By MA63 the resulting raw Gram is dominated by the integral of $e(q)e(q)^*$ against $C b_i^2\,dq/|q|_\infty$, where $e(q)$ has entries $e^{iz\cdot q}$. We have $\|Pe(q)\|^2\le N$ and its integral is $r$. Split at radius $(r/N)^{1/3}$ for $r>0$ and use zero directly otherwise. This proves (7).

Project onto the range of $C_i$ and use (7) there. On its orthogonal complement charge (6). Since the diagonal of $A_i$ is constant, the original single-reading filtered weight is at most
$$
 C b_i^2(k/N)^{2/3}
   + C_{f,\delta}(b_i+\epsilon_i)\epsilon_i+C\delta(b_i^2+\epsilon_i^2).
$$
Only this bound and the original filtered weight need be measurable in $i$. Integrate, refine at fixed $f,\delta$, then decrease $\delta$ to zero. Fixed-delay matching identifies the result by polynomial approximation, using zero constant term if matching is specified only at positive delays. Exhaust $I$ by compact filters. This proves the exclusion. An integrated mixture of the finite matrices need not retain small rank.

**Outside method.** Compare Carlo Garoni and Stefano Serra-Capizzano, [Generalized Locally Toeplitz sequences, §3, Lemma 3.2 and its proof, printed p. 35](https://uu.diva-portal.org/smash/get/diva2%3A812936/FULLTEXT01.pdf#page=35). For an $N$-square error with Schatten $p$ power at most $N\eta$, $1\le p<\infty$, they split its singular values at $\eta^{1/(p+1)}$. Counting those above threshold bounds their rank by $N\eta^{1/(p+1)}$, and the rest have norm at most the threshold. Applied at $p=1$ to (6), the large left singular subspace can be added to the range of $C_i$ in (7). The direct trace estimate above saves that extra rank. The needed restriction on the positive Gram in (7) is essential. A single eigenvalue $N$ in rank one has normalized trace one even though a vanishing fraction of eigenvalues is nonzero.

## 5. Every raw second-norm reading at a stated cost

For $\beta\ge2$ assume in addition [SW58 (1)–(4)](swap58.md) including its inputs from [CHM58 (2),(6)](chm58.md) and [MA58 §§2–3](match58.md). Put
$$
                             W_0=\beta+m^3\beta^{1/4}.
$$
For every fixed physical support and strictly positive buffer choose two enclosing cubes with radii fixed multiples of $m$, with a fixed positive gap in physical units between their surfaces and a positive time buffer retained. One can move the common center sufficiently far forward in time and take the outer radius only slightly larger than the inner one. Let $G$ be the ordinary Wilson conditional expectation of $F$ given the exterior of the larger cube. The finite conditional kernel is common to all Gibbs components. By the local action the value depends only on the outer surface. Gauge invariance follows by changing the integrated variables. Apply SW58 to the **mixture** inner marginal. Its density ratio for any prescribed exterior is bounded by $e^{C W_0}$, so
$$
           \|G\|_\infty\le D e^{C W_0/2},\qquad E_i|G|^2\le b_i^2.
$$
Every reflected-past test is exterior to the chosen cube. Therefore $[G]_i=[F]_i$ exactly in each component, including after forward translations. Make this replacement separately for each whole product to be tested. The constant $C$ may depend on support and buffer class.

It follows that (1) excludes $I$ for **all** the indicated buffered raw second-norm bounded families if $a\to0$ and $W_0=o(\log(S/\sqrt a))$, with the exact case understood as above. Under (3) the condition $W_0=o(\log S)$ suffices in general. If nonsimplicity is assumed for a contradiction, $W_0=o(S)$ suffices for the improved edge. This is a different size comparison on the same sequence. It does not assert that a bound on the trace holds on larger spatial sides.

An elementary alternative without SW58 is $W_0'=\beta m^3$ in place of $W_0$. Condition on the exterior of a single enclosing cube and compare any two pins. Only $O(m^3)$ crossing plaquettes in the conditional exponent change, each by at most $2\beta$. Pay this bound also for the normalizer, then integrate the reference pins. This gives the same conditional argument with $W_0'$ and all $\beta>0$.

## 6. Controls and scope

* A fair sign multiplied by $p^{-1/2}$ on a flag of probability $p=S^{-5/2}$ and zero elsewhere has second moment one, fourth moment $S^{5/2}$ and no uniform square integrability. In a single phase it satisfies (2) when $a=O(S^{-1})$. A flag confined instead to a rare **phase** can have arbitrarily small weight with $\sigma_i=0$ for all $i$. These examples exercise the moment criterion alone.
* A massless free Bose spectrum on a periodic box with the zero oscillator omitted has $\gtrsim S^3$ one-particle momenta in any fixed nonempty positive energy interval. Thus (1) fails. Its log heat at $T=B/m$ is at least $c(S/T)^3$ by retaining momenta of order $1/T$, so (3) also fails.
* Adding one hidden eigenstate of physical energy $S^{-2}$ costs one rank. It can be absent from every matched reading and still dominate a normalized long wait in a larger space. The conclusion on a total matched space makes no assertion that every cutoff-dependent normalization is a nonzero matched vector. A terminal static doublet alone obeys the rank tests. Without the positive witness or another simplicity test the two vacua remain possible.
* The short-running example [IR111i §5](return111i.md) with its stated inputs charges every compact band of positive length. If it also obeys the present phase and calibration hypotheses, (1) must fail whenever $a\to0$ on that running. There is no extrapolation of its Gaussian comparison to the large scales here.

Read the pushed handoff at 7b0aa01a1, including [round 110](sources110-slow.md), [NS110a](neutral110full.md), [MC107](match107x.md), [PV109](phase109.md), the cited phase and path arguments, and IR111i at f58a847fe. Default-branch searches for mass gap with uniform integrability and Wilson with Riesz and spectral found no code matches. The open-PR search for mass gap and vacuum included #10114. No such search established a bound used here. The Garoni and Serra-Capizzano comparison is proved in the paragraph following (7). No external spectral theorem about Wilson theory is invoked.

The trace upper on the physical running, its calibration, existence of a nonstatic total matched construction and all unconditional vacuum and gap conclusions remain open. The next test of (2) beyond this size regime is the actual tail $E_i[Y1_{Y>L_i}]$ in (4) with $a\int L_i\,d\rho=o(1)$, which also suffices directly in (5).

[Finite controls](match111.py) and [output](MATCH111.txt) use Python 3 with NumPy. Direct enumeration on two reversible chains with different stationary measures tests the endpoint factors, clipping and trace estimate at five gaps, including zero. The discrete Fourier comparison tests every rank on five grids, with separate phase, thermal and hidden-direction controls. These are internal checks of the argument only.
