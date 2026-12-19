# Repo search

FINISH row 1720. Research draft at `1ba281092`. The row-specific prior file is absent. Searched `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141` for planar loop equations, master loop equation, planar uniqueness, lattice bootstrap, Gross–Witten–Wadia and bulk transition. The broad search was capped at 65 lines. Narrow searches on all five refs for tracial/planar uniqueness, centre equations, free unitary dynamics, split girth or short arcs, exposed or singleton pivots, staple variance and pressure kinks found no matching theorem. The only hit of the exact-target pattern was the unrelated string “eps0_exact_form” in the same archived prompt on each ref.

- `docs/PLAQUETTE_BOOTSTRAP_FRAMEWORK_INTEGRATION_NOTE_2026-05-03.md`, Lemmas BB1 and BB1′, establishes a positive Gram matrix for the specified reflection-positive loop observables. It gives no uniqueness bound. `docs/BETA6_PLAQUETTE_CLOSURE_NOTE_2026-05-29.md`, row 3 of the route table, identifies the coupled resolvent for the master field in dimension greater than two as open. The local loop-equation survey records Anderson–Kruczenski’s positive open-path matrices and Kazakov–Zheng’s finite-cutoff upper and lower bounds on a plaquette in four dimensions. Those bounds leave a nonzero interval. [Local literature record](prior/gap-lit-loops.md)
- `research/mass-gap/library/prior/gap-tests-lit.md`, part (b), records Lucini, Teper and Wenger, §10 and Table 16 of hep-lat/0502003. Their Wilson simulations report a weak first-order bulk transition for SU(5) and a robust one in the higher ranks measured, through SU(12). Their thermal transition is a different measurement. `docs/BETA6_DELTA_ANALYTIC_CLASS_FRONTIER_NOTE_2026-05-30.md`, lines 187–201, also records the rank distinction. The infinite-rank slope jump remains unverified. [Local literature record, part (b)](prior/gap-tests-lit.md)
- **CITED, lane sources.** Row 1708, Lemma 1 and §7, gives the signed edge equation. Row 1717, Theorem R, relates local tails to stability of sourced means. Its Lemma I transfers finite-window stability to local tails above a rank cutoff. Row 1722, §4 and Lemma I′, adds the centre condition. Its Theorem U1 proves uniqueness in the one-plaquette model. The amended exact 4D problem is assigned to this row in `ladders/PS.md` as PS8. Row 1716, Theorem C and §§4.2–4.3, concerns the linear inverse and its weak-phase one-plaquette counterexample. The targeted registry search found no competing owner. [Edge equation](gap-largen-build-fable.md), [LD reduction](gap-largen-ld-build-fable.md), [amended system](gap-largen-ps7-fable.md)
- `prior/gap-largen-lit-luna.md` §1 reports Jafarov's finite-rank equation (Theorem 8.1) and strong-coupling expansions, and Shen–Zhu–Zhu's Theorem 1.1 and Corollary 1.5 on finite-rank Wilson laws at small coupling. Row 1717 proves its own estimate about finite-rank means for $0<\beta<1/48$ in the present convention. None of these local records gives global tracial uniqueness on the weak side. The November 8 repo-search digest treats the soft-route suppliers. On PR 10133, MASS_GAP_CROSSOVER_REDUCTION.md lines 89–99 require exponential decay through a crossover for the fixed-rank route.
- Sussman and Alpoge, with Claude and Codex, outline at `31a47c543775`. The chunk and obligations index has no hit for the planar master loop or tracial bootstrap target. The nearby fixed-spacing result at outline lines 418–469 constructs DLR subsequential limits and “gives no uniqueness or extremality of the limiting state.” Lines 2084–2117 prove link symmetry of periodic SU(2) states. CA-I lines 80–84 keep a blocking constant depending on the rank. These statements concern fixed rank.

## Result and scope

**PROVED by the author.** For the four-dimensional Wilson action $N\beta\sum_p\operatorname{Re}\operatorname{Tr}U_p$, the amended planar loop equations have exactly one normalized tracial loop function for

```math
                         0\le\beta\le19/200 .
```

Every free-boundary approximate solution on a sufficiently large cube is close to it on the central short loops. The free-boundary estimate below gives $L,\ell_1,\delta$ in terms of the requested accuracy and loop length. The interval contains couplings above $1/12$, where row 1717, Proposition B, exhibits failure of positive Bakry–Émery curvature at even rank. The proof stays on the side attached to zero. This draft has no audit or independent check.

**ARGUED from the measurements.** A theorem for the whole positive axis would have to exclude the reported bulk transition in the planar limit. A jump in the limiting plaquette pressure derivative would give two exact solutions at its coupling. Finite-rank data justify treating the two branches separately. Whether uniqueness actually fails at a finite positive coupling in four dimensions remains open.

The working plan was to establish the prior results and branch choice, test (P),(C) on unrestricted tracial loop functions, and carry the resulting statement through the local-deviation estimate. The proof uses loop cutting, a local trace inequality and the geometry of a maximal lattice vertex.

## Equations and cuts

A link carries a unitary in a tracial von Neumann algebra. Reversing the link takes its adjoint. Use a normal tracial state $\tau$ and write $w(l)=\tau(u_l)$ for the normalized trace of the ordered word, so $w(\emptyset)=1$ and $|w(l)|\le1$. Uniqueness here concerns values on closed lattice paths. No invariance of a competing function is assumed. At a link $e$ of $l$, let $n_e$ count its occurrences in both orientations, $\sigma_x=\pm1$ be the sign of an occurrence and $t_e=\sum_x\sigma_x$. Orient the six incident plaquettes to start with $e$. In row 1708's notation the map of row 1722, §4, is

```math
 F_0^e(w)(l)=\frac1{n_e}\left[
 -\sum_{x\ne y}\sigma_x\sigma_y w(l_{xy})w(l_{yx})+
 \frac{\beta}2\sum_x\sigma_x\sum_{p\ni e}
 \big(w(l^-_{x,p})-w(l^+_{x,p})\big)\right].
```

The two split factors are the cyclic arcs between cuts made before $e$ or after $e^{-1}$, at the same endpoint. The deformations insert $p^{-1}$ or $p$ at the cut. The exact equations are (P) $w(l)=F_0^e(w)(l)$ and (C) $\beta\sum_{p\ni e}\operatorname{Im}w(p)=0$. Before (C) the SU(N) equation has the extra term $i(t_e/n_e)w(l)\beta\sum_{p\ni e}\operatorname{Im}w(p)$.

Traciality and unitarity permit cyclic reduction of every word. If a nonempty reduced cyclic word has length $n$, successive cuts at the chosen vertex are at least four letters apart. The cubic lattice in four dimensions is bipartite, and a return of length two would backtrack. A positive and a negative cut at the same visit would also backtrack. For cuts separated by $s$ letters, both split factors have nontrivial cyclic cores of lengths at most $s,n-s$. Each arc before cyclic reduction is a nonempty freely reduced word and cannot represent the identity in the free link group.

For comparison take a length weight $a^n$, $a>1$. For a product difference write $uv-u'v'=(u-u')v+u'(v-v')$. The two child errors have weighted coefficients at most $a^{-(n-s)}$ and $a^{-s}$. Each face gives one child of length at most $n+4$. In the other orientation the pivot cancels and the child has length at most $n+2$. For example, modulus one alone gives the row bound $2/(a^4-1)+3\beta(a^4+a^2)$ by summing the two geometric series at each cut. As a check, $a^4=6$ already gives contraction when $\beta<1/[5(6+\sqrt6)]$. The larger interval uses the short-arc moments and the children with a singleton edge.

## Existence at fixed coupling and what latent heat would prove

**PROVED.** Consider cubic periodic tori of increasing side and rank, both tending to infinity, with the unsourced SU(N) Wilson law. Let the couplings tend to a finite positive $\beta_*$. Fix one oriented elementary plaquette $p_0$ and put $X=\operatorname{Re\,tr} U_{p_0}$. If the means of $X$ tend to $b$, the exact infinite-lattice system (P), (C) at $\beta_*$ has a tracial solution with $\operatorname{Re}w(p_0)\ge b$, and one with $\operatorname{Re}w(p_0)\le b$. They may agree. For any positive coupling a subsequence of the bounded unsourced plaquette means converges, so this construction gives existence there.

For the solution with the larger mean keep the observable $F_1=X$. For the smaller mean use $F_1=-X$. At stage $k$, list the real and imaginary parts of all loop traces needed for the first $k$ edge equations, including their split factors and plaquettes. Include $F_1$. Denote the number of entries by $M$ and the maximum length, enlarged to at least four, by $h$. The torus embeds the finite list for sufficiently large side. Use row 1717, Lemmas C and F, for the pressure $P(J)=N^{-2}\log E\exp(N^2J\cdot F)$. Take $s=1/(kh)$ and $u=s/(kM)$. Lemma F gives a $J\in s e_1+[0,u]^M$ with total variance at most $4M/(uN^2)$. The convexity proof of Lemma C gives

```math
 \partial_1P(J)\ \ge\ \partial_1P(0)-2Mu/s
                         = E F_1-2/k .
```

Indeed the two endpoints $J-se_1,J$ are within $Mu$ in $\ell^1$ of $0,se_1$, and both secant comparisons use convexity in direction 1. The source force on each link is at most $h(s+Mu)\le2/k$.

At stage $k$ choose a later member of the sequence with $h/N^2\le1/k$, with total listed variance at most $1/[k(h+6(1+\beta_*))]$, and with the finite-rank error in the sourced Lemma Z of row 1722 at most $1/k$. This is possible for each finite list. Row 1708, Lemma 1, gives the factorised equation with vanishing error. Each split or last-term covariance is bounded by the product of the two standard deviations. Also row 1717, Lemma I step 1, bounds the source terms by twice the source force. Lemma Z gives (C), so the last term vanishes in the limit. Pass to a diagonal subsequence of all word traces (extend link assignments periodically). For every polynomial $P$ in the link words, positivity of the trace of $P^*P$ passes to the limit. Cyclicity, the unitary identities and normalization also pass to the limit. Equivalently the limit is a state of the full group $C^*$-algebra of the free link generators, and its tracial GNS representation gives the required unitaries and a normal trace. The prescribed one-sided inequality survives the limit. The small sources supplied the factorisation used in the equations.

**PROVED, conditional coexistence test.** Normalize the periodic pressure by $N^2$ times the number of unoriented plaquettes. On cubic tori its derivative in $\beta$ equals $E X$, by lattice symmetry. Suppose along one sequence of sides and ranks tending to infinity these convex pressures converge on an open interval to $p$. At an interior point where $p'_-(\beta_*)<p'_+(\beta_*)$, there are two distinct tracial solutions of the amended equations, separated on $p_0$ by at least the slope jump. To see this, choose differentiability points approaching $\beta_*$ from either side. Slopes of the finite pressures at any fixed differentiability point converge to the limiting slope. Bound each derivative between left and right difference quotients, take the sequence limit, then shrink the increments. Choose a diagonal subsequence on each side. Along these subsequences the left means tend to $p'_-(\beta_*)$, the right means to $p'_+(\beta_*)$. Select a solution bounded above by the left mean and another bounded below by the right mean. The missing input for this test is a nonzero limiting slope jump in this normalization. Finite-rank hysteresis alone does not supply it.

## The force and the maximal vertex

**PROVED, force bound.** Let $A=\sum_{p\ni e}u_p$ for the six plaquettes oriented from $e$, and $Y=(A-A^*)/(2i)$. Sum the six single-occurrence equations for these plaquettes and take real parts. If $A=X+iY$ with $X,Y$ self-adjoint, traciality makes $\tau(XY)$ real. Hence

```math
 \sum_{p\ni e}\operatorname{Re}w(p)
 =\beta\operatorname{Re}\tau(-iAY)=\beta\tau(Y^2).
```

In any row the deformation term is an average of $\pm i\beta\tau(u_LY)$ for cyclic rotations $L$ of the parent. Cauchy–Schwarz gives the common bound $b=\sup_e\beta\sqrt{\tau(Y_e^2)}$. A loop with a singleton edge (one traversal in either orientation) has no split at that edge, so its modulus is at most $b$. With $m=\sup_p|w(p)|$ we have $b^2\le6\beta m$. If each of the six equations has defect at most $\delta$, the displayed identity has absolute error at most $6\delta$.

**PROVED, geometry of a deformation.** Put $H(x)=x_1+x_2+x_3+x_4$. At a vertex $v$ of maximal height on the parent, every used incident edge goes downward from $v$. Use the following properties, in order of increasing strength. Each refers to one maximal vertex.

| Property | Edges at that vertex |
|---|---|
| $B$ | At least one incident edge is a singleton. |
| $T$ | At least two incident edges are singletons. |
| $U$ | Exactly two incident edges are used, and both are singletons. |

Choose a vertex with the strongest available property. Select one of its singleton edges. If no such vertex exists, select any used edge at a maximal vertex. Write the pivot geometrically as $v,v-e_i$. Each of the three faces in a positive transverse direction introduces $v+e_j$ at a new maximal height. Its two incident face edges occur once and survive reduction. The child has property $U$ for either orientation. Each other face lies at or below the old maximal height.

On a $T$ row at most one inward face contains the other marked singleton. The other two preserve it, giving $B$. On a $U$ row those two faces each introduce a second singleton at the old vertex, giving $T$. In their cancelling orientation the pivot disappears, and the new singleton takes its place among the two used incident edges. That child still has $U$.

At each visit to the pivot at $v$, the adjacent letter at $v$ uses a different downward direction. One inward face contains that corner. Its cancelling deformation removes both letters, so the child length is at most the parent length. On a $U$ row this is the exceptional inward face. These counts hold for either direction in which the parent traverses the pivot.

## Moment bounds for the split coefficient

In this section $u=\beta/2$ and $g=6\beta$. Use $m,b$ from the force bound, and write $A_j=\sup|w(l)|$ over nontrivial cyclically reduced loops of length at most $4j+2$. The lengths are even. The finite-depth version below supplies the moment bounds in a cube.

**Splits.** Put $S_j=\sum_{i=1}^{j-1}A_iA_{j-i}$. At a fixed cut, the integers $\lfloor s/4\rfloor$ are distinct and lie in $1,\ldots,j-1$. The two arcs are nonempty reduced words before cyclic reduction and hence have nontrivial cyclic cores. The complementary arc has bin at most $j-\lfloor s/4\rfloor$. Thus the absolute split contribution to any row of bin at most $j$ is at most $S_j$. Only a parent with the cyclic word of a plaquette can have a deformation that reduces to the identity. This follows by multiplying the inserted plaquette word back at the cut and using free reduction. We obtain

```math
 A_j\le b+S_j,\qquad A_j\le\max\{m,\ S_j+g A_{j+1}\}.
```

**Two singleton edges.** Let $v$ be the supremum of the moduli of loops of length at most 12 with at least two singleton edges. Select one such edge. At most one of its six incident plaquettes contains the other chosen singleton. The other five preserve a singleton under both insertions. If the parent is not a plaquette, both exceptional children are nontrivial. Hence $v\le\max\{m,\beta(A_4+5b)\}$. Each product $p q^{\pm1}$ of two distinct plaquettes at the marked edge has six singleton edges. A deformation can affect at most four of them. The children have length at most 12 and still have two singletons. These products have modulus at most $g v$. The same argument holds for a six-step reduced circuit, which is simple since a repeated vertex would give two returns of length at least four.

**Powers of a plaquette.** Write $t_j=\sup_p|w(p^j)|$. At a plaquette, the two diagonal deformations give $1,p^2$. At $p^2$ they give $p,p^3$, and all ten off-diagonal deformations have three singleton edges and length at most 12. The splits at $p^2,p^3$ give one term $w(p)^2$, respectively two terms $w(p)w(p^2)$, in absolute value after the average. Therefore

```math
 \begin{split}
 b^2&\le g m,\qquad A_1\le\max(m,gv),\\
 m&\le u(1+t_2+10g v),\\
 t_2&\le\min\{b+m^2,\ m^2+u(m+t_3+10v)\},\qquad t_3\le b+2mt_2 .
 \end{split}
```

Trace positivity supplies both $|w|\le1$ and Cauchy–Schwarz for the force. The loop counts apply at every root and orientation.

For any caps $C_j\ge A_j$, and $z=a^{-4}<1$, the split coefficient in the error row is at most $2\sum_{j\ge1}C_j z^j$. In fact, for the term propagating error down the long complementary arc, multiply by the moment of the arc of length $s$ and by $a^{-s}$. Sum over the distinct bins in one direction, then reverse direction for the other product term. This proof works for two different tracial functions provided both obey the caps.

## A rational four-dimensional interval

**PROVED by hand.** The exact system has one tracial loop function for every $0\le\beta\le19/200$. The endpoint is a sufficient bound in the Wilson normalization fixed above.

All terminating decimals in this proof are exact fractions. It suffices to use the upper bounds $u=.0475,\ g=.57,\ \beta=.095$ in increasing functions. Since $t_2\le b+b^2$ and $v\le b$ for the loops in question, the preceding inequalities give

```math
 b^2\le3\beta^2[1+b^2+(1+60\beta)b].
```

Evaluated at the upper coupling .095, the quadratic obtained by moving the right side to the left has one positive root and is positive at .290. Thus $b\le.290$ and $A_1\le.166$, from the plaquette and six-step bounds.

The following rational substitutions give $b\le.225,\ A_1\le.090$. For input caps $b,d$ on $b,A_1$, put

```math
 \begin{split}
 E_2&=b+d^2,\quad E_3=b+2dE_2,\quad K_2=\min(E_2,\max(d,d^2+gE_3)),\\
 K_3&=b+2dK_2,\quad K_4=b+2dK_3+K_2^2,\quad V=\max(d,\beta(K_4+5b)),\\
 T_2&=\min(E_2,d^2+u(d+E_3+10V)),\qquad M=u(1+T_2+10gV).
 \end{split}
```

The two output caps are $\sqrt{gM}$ and $\max(M,gV)$. The table uses rational upper bounds. Its middle columns bound $V,T_2,M$. The unrounded formulas define the substitutions.

| Input $b,d$ | $V$ | $T_2$ | $M$ | Next $b,d$ |
|---|---:|---:|---:|---|
| .290, .166 | .184 | .142 | .104 | .245, .106 |
| .245, .106 | .149 | .102 | .093 | .231, .093 |
| .231, .093 | .140 | .093 | .090 | .227, .090 |
| .227, .090 | .137 | .091 | .089 | .225, .090 |

For example, in the last row $K_2<.162,\ K_3<.257,\ K_4<.300,\ V<.136325,\ T_2<.090$. Thus $gM<.57(.0475)(1+.090+5.7(.136325))<(.225)^2$.

Next apply the two bounds on $A_j$. After the initial row, read each row from left to right. Use $\min(b+S_j,\max(d,S_j+gA_{j+1}))$ whenever the next cap is available, or $b+S_j$ alone. The initial row starts with $A_2\le.234,\ A_3\le.268$, which give $A_2\le.161$. Use that cap to fill $j=3,4,5,6$ in increasing order.

| | $A_3$ | $A_2$ | $A_4$ | $A_5$ | $A_6$ |
|---|---:|---:|---:|---:|---:|
| Initial | .254 | .161 | .297 | .361 | .451 |
| 1 | .199 | .122 | .257 | .320 | .385 |
| 2 | .169 | .105 | .224 | .296 | .354 |
| 3 | .147 | .092 | .204 | .266 | .333 |
| 4 | .133 | .090 | .184 | .247 | .321 |
| 5 | .122 | .090 | .171 | .236 | .314 |
| 6 | .114 | .090 | .164 | .230 | .310 |

For example, row 4 gives $A_3\le .18(.092)+.57(.204)<.133$, $A_2\le\max(.09,.0081+.57(.133))=.09$, and $A_4\le .18(.133)+.0081+.57(.266)<.184$. For $j=5,6$, the two usable upper bounds are $b+S_j$ and $\max(d,S_j+gA_{j+1})$. Either one suffices.

Let $C_1,\ldots,C_5=(.090,.090,.115,.165,.230)$. For $j\ge6$ put $C_j=.225+\sum_{i=1}^{j-1}C_i C_{j-i}$. Induction gives $A_j\le C_j$. Write $z=9/16$, $a^2=4/3$, and

```math
 g_0(z)=\sum_{j=1}^{5}\Big(C_j-\sum_{i=1}^{j-1}C_iC_{j-i}\Big)z^j+\frac{.225z^6}{1-z}.
```

All coefficients in this expression are nonnegative. The generating function $F=\sum C_jz^j$ is the smaller root of $F=g_0+F^2$ wherever $4g_0<1$ on the positive real axis. Indeed iterating $F\mapsto g_0+F^2$ from zero stabilizes each coefficient and increases pointwise to that root. At $9/16$ the five coefficients are $.090,.0819,.0988,.1362,.1796$, with the last coefficient computed as $.230-2(.090)(.165)-2(.090)(.115)=.1796$. Direct substitution gives $g_0<.135$. Hence $S\le2F=1-\sqrt{1-4g_0}<.322$.

Use weight factors $1,.69,.60,.55$ for the unrestricted, $B,T,U$ rows, respectively, taking the strongest property of the loop. With $x=a^2=4/3$, set $D=6u(x^2+x),\ h=u(x-1)$. The four *unnormalized* weighted child sums, divided by the length weight of the parent, are at most

```math
 \begin{array}{ll}
 S+\frac D2(1+.55)-h &<1,\\
 \frac D2(1+.55)&<.69,\\
 \frac D2(.55)+\frac D3(.69)+\frac D6&<.60,\\
 (\frac D2+2ux)(.55)+2ux^2(.60)+\frac D6-h&<.55 .
 \end{array}
```

At the endpoint $D=133/150,\ h=19/1200$. The deformation part of the first row is below .672. All comparisons are strict. For two exact solutions the weighted supremum of the difference is finite because the traces are bounded, the class factors are at least .55 and the identity has zero error. Its value is at most a fixed fraction of itself, so it vanishes. The selection argument supplies existence at positive coupling. At zero coupling all nonempty reduced loops have zero trace by induction on length in (P), and free Haar link unitaries realize that trace. Translation, lattice symmetries and complex conjugation carry exact solutions to exact solutions. Uniqueness therefore gives those symmetries and real plaquette values for $W_\beta$.

## Free boundary with explicit constants

**PROVED.** The following choices work simultaneously for $0\le\beta\le19/200$. Set $a=\sqrt{4/3}, z=9/16,\ r=.55,\ q=.999,\ J=24,\ K=256,\ H=4J+2+4K,\ C=2H+5$. Define

```math
 \eta_*=10^{-4} C^{-K}.
```

For $0<\epsilon\le1$ and integer $\ell_0\ge1$, take the least $n\ge1$ with $4a^{\ell_0}q^n\le r\epsilon$, and use

```math
 L=n+K+4,\qquad
 \ell_1=4+\max\{\ell_0+4n,H\},\qquad
 \delta=\min\{\eta_*,(1-q)r\epsilon/(2a^{\ell_0})\}.
```

Use a cube $\Delta$ of side $L$, the links $\Delta^+$ at sup distance less than $L$ from it, and the incident plaquette closure of $\Delta^+$. Let $w$ be tracial on this closure. Test (P) with residual at most $\delta$ on every word of length $\le\ell_1-4$ and edge in $\Delta^+$ for which the deformations fit in the closure. Test (C) with absolute error at most $\delta$ at each edge in $\Delta^+$. Then every word of length $\le\ell_0$ in $\Delta$ satisfies the requested error bound. The bound on $\eta_*$ is deliberately small. Its role is to give an explicit width once for the fixed set of short loops.

To check locality, define caps $G_k(l;\eta)$ on reduced words. The initial cap is one and the empty-word cap is always one. Write $S_e(G)$ for the absolute split sum divided by $n_e$ and $D_e(G)$ for the absolute deformation sum including $u/n_e$, using $G$ for each moment. For a nonempty cyclic core set

```math
 G_{k+1}(l;\eta)=\min\left\{G_k(l;\eta),\,
 \eta+\min_{e\in l}\left[S_e(G_k)+
 \min\left(D_e(G_k),6\beta,\sqrt{\beta\sum_{p\ni e}(G_k(p;\eta)+\eta)}\right)\right]\right\}.
```

These are inequalities on finite words. Summing the six plaquette residuals and taking real parts gives the square-root bound, with absolute error at most $6\eta$ before multiplication by $\beta$. Induction bounds $|w(l)|$ by $G_k(l;\eta)$ if all required rows have defect at most $\eta$. Each update reaches at most one further lattice step and four further letters. The square-root branch uses only the six plaquette rows and their deformations at the same link. They lie in the same one-step plaquette closure. Its longest required word has eight letters. A nonempty parent has at least four letters.

Here is a finite depth check for the preceding short-moment proof at $\eta=0$. For a common force cap $b$ the updated force cap after at most five applications is at most

```math
 \Phi(b)=\sqrt{3\beta^2[1+b^2+(1+60\beta)b]} .
```

First bound singletons by $b$, then $p^2$ by $b+b^2$ and the two-face words by $g b$, then plaquettes by their equation, and use their new cap in the force. Starting at .570, successive upper bounds for $\Phi$ are .374, .315, .296 and .290 (square both sides). Five more updates suffice for $A_1\le.166$. Each row of the first table uses at most sixteen updates, including two for $E_2,E_3$, three for $K_2,K_3,K_4$, then the singleton, two-face, power and plaquette bounds and the force. The second table needs at most eight updates for its initial row and six for each later row. Each subsequent convolution bound through $C_J$ takes one update. Thus $4(5)+5+4(16)+8+6(6)+24<256$. Caps only decrease with the update number. This proves $G_K(l;0)\le C_j$ for every nontrivial loop in bin $j\le J$. No iteration over a list of lattice words is needed.

For positive defect the finite recursion is Lipschitz. Its zero-defect cap on *each plaquette* is at least $u=\beta/2$ at every step. Initially this is true. In a plaquette row the split is zero, the absolute deformation includes the identity with coefficient $u$, and the other two force caps are at least $6\beta$ and $\sqrt{6\beta u}$, respectively, before taking the minimum. Both are at least $u$. This lower bound concerns the auxiliary caps only.

All lengths in the dependency tree from a bin $j\le J$ are at most $H$. If the two preceding caps at defects $\eta,0$ differ by at most $E$, their products differ by at most $2E$ and their absolute deformation sums by at most $gE$. For $\beta>0$ both square roots in the force comparison are at least $\sqrt3\,\beta$, since the caps increase with the defect. Dividing the difference of their squares by their sum bounds their difference by $6\beta(E+\eta)/(2\sqrt3\,\beta)=\sqrt3(E+\eta)$. At $\beta=0$ both roots vanish. Minima preserve the maximum entry error. Hence $E_{\rm new}\le(2H+2)E+3\eta$. Starting from zero gives $E_K\le C^K\eta$, at most $10^{-4}$ for $\eta\le\eta_*$. For bins above $J$ use the bound one. The split row sum for the pair $w,W_\beta$ is therefore at most

```math
 .322+2(10^{-4})z/(1-z)+2z^{J+1}/(1-z)<.323 .
```

For the tail, $z^4<.11$. Dividing the four row bounds by their respective class factors now gives at most $q=.999$.

Finally run the comparison for $n$ rows from any short central loop. The parent residual contributes at most $\delta/r$ to the error divided by its class factor and length weight. The normalized error at any terminal word is at most $2/r$. Each comparison step increases the reached distance by at most one and length by at most four. Whenever a short split coefficient is used, its $K$ auxiliary layers also fit by the choices of $L,\ell_1$. A longer coefficient costs at most one. Adjacent inverse letters and cyclic reductions do not enlarge support. Restoring the initial length weight gives

```math
 |w(l)-W_\beta(l)|\le \frac{a^{\ell_0}}r\left(\frac{\delta}{1-q}+2q^n\right)\le\epsilon .
```

All boundary link values are free. The proof bounds the $F_0$ equation alone on this interval. It therefore applies to the smaller class satisfying (C) as well.

## A bulk flux test for Wilson states

**PROVED for Wilson laws at every $\beta>0$.** There is an additional restriction on the homogeneous-flux example suggested in row 1717, §7. In a block $[0,R]^4$ with its links integrated, let $Z$ be the mean of $w(p)$ over the $P=R^2(R+1)^2$ positively oriented plaquettes in one fixed coordinate plane (all their translates in the block). Write $c_N=\cos(\pi/N)$ for SU(N) and $c_N=1$ for U(N). Then

```math
 c_N|Z|-\operatorname{Re} Z\ \le\ 384(R+1)/R^2 .
```

Use row 1722's centre-displacement argument on several links at once. For an oriented $\nu$-link with both endpoints in the block multiply by $\exp(i\alpha x_\mu)$, where $x$ is its initial vertex, $\mu<\nu$. Take $\alpha=2\pi k/N$ for SU(N) and any angle for U(N). The phase on an interior plaquette equals $e^{i\alpha}$ in the chosen orientation and one in the other coordinate planes. An affected plaquette that leaves the block meets a boundary vertex. At most $8(R+1)^3$ boundary vertices and 24 plaquettes per vertex give at most $192(R+1)^3$ such faces. Haar invariance and Jensen give $E[\Delta S]\le0$. After division by $N^2\beta$, each boundary face costs at most two. Hence $P\,\operatorname{Re}[(e^{i\alpha}-1)Z]\le384(R+1)^3$. Choose the allowed angle closest to $-\arg Z$. This proves the inequality for every exterior.

In a translation-invariant planar limit of Wilson means, pass to the limit at fixed $R$, then let $R$ grow. Each oriented plaquette mean is real and nonnegative. This excludes the proposed translation-invariant physical Wilson limit with nonzero imaginary plaquette flux. The test concerns block averages. A general solution of (P),(C) has only the hypotheses in §4 of row 1722. Extending the finite-displacement inequality to that class would require proof. The connected response still needs a separate estimate.

## Coupling range of the test

There is a general sufficient interval that can be stated without choosing decimal caps. For $x>1$ use $a=\sqrt{x}$, $z=x^{-2}$, $u=\beta/2$, $D=6u(x^2+x)$, $h=u(x-1)$. For positive integers $J,K$, let

```math
 S_{J,K}=2\sum_{j=1}^J z^j\max_{4\le|l|\le4j+2}G_K(l;0)
                  +\frac{2z^{J+1}}{1-z}.
```

The maximum is over nonempty cyclically reduced lattice loops up to translation, a finite set. Choose $0<r_U\le r_T\le r_B\le1$. Uniqueness follows at $\beta$ whenever all four inequalities hold.

```math
\begin{aligned}
 S_{J,K}+\tfrac D2(1+r_U)-h &<1,\\
 \tfrac D2(1+r_U)-h &<r_B,\\
 \tfrac D2r_U+\tfrac D3r_B+\tfrac D6-h r_B &<r_T,\\
 (\tfrac D2+2ux)r_U+2ux^2r_T+\tfrac D6-h &<r_U.
\end{aligned}
```

The second row saves $h$ at its inward corner. In the third row that corner has assigned weight one or $r_B$, so it saves at least $h r_B$. The other counts were proved above. Strict margins and continuity of the finite caps also give a free-boundary modulus. In the explicit interval the simpler four row bounds already suffice.

If $\beta_{\rm test}$ is the supremum of the nonnegative $\beta$ passing this finite test for some $x,J,K,r_U,r_T,r_B$, the certified set is exactly $[0,\beta_{\rm test})$. For fixed parameters the caps are continuous and nondecreasing in nonnegative $\beta$, and the net weighted deformation costs have nonnegative coefficients. The strict witness above gives $\beta_{\rm test}>19/200$. Also $\beta_{\rm test}\le1/6$ because the last row has left side at least $(D-h)r_U$, and $D-h=u(6x^2+5x+1)\ge6\beta$. This limits this absolute-value test. The optimized endpoint and the endpoint of actual uniqueness are undetermined. For the mathematical continuation to negative coupling, the link signs of row 1717, Proposition B, have plaquette product $-1$. Multiplying each link unitary by its sign intertwines the systems at $\beta$ and $-\beta$, preserving positivity and the sizes of both defects. The same exact and local conclusions therefore extend to $|\beta|\le19/200$ at the level of the planar equations.

## The plaquette pressure on the proved interval

**PROVED.** Let $p_{N,R}(\beta)$ be the periodic pressure per $N^2$ per plaquette on the cubic torus of side $R$, with normalized Haar reference measure. Along every joint limit $N,R\to\infty$, its derivative converges on the proved interval to $\operatorname{Re}W_\beta(p_0)$. Indeed any subsequential limit $b$ of the mean plaquette is bounded on both sides by values of exact solutions by the selection argument. Both values equal $W_\beta(p_0)$. At $\beta=0$ the unsourced plaquette mean vanishes by Haar integration on all sufficiently large tori. Since $p_{N,R}(0)=0$ and the derivatives have modulus at most one, integration gives a common pressure limit.

The limiting derivative is Lipschitz there. Compare $W_\beta$ with $W_{\beta'}$ in the four weighted rows. Both obey the same short-moment bounds. Changing the deformation coefficient contributes at most $6|\beta-\beta'|$ per unweighted row. Taking the weighted supremum and absorbing $q=.999$ gives

```math
 |W_\beta(l)-W_{\beta'}(l)|\le
 \frac{6a^{|l|}}{.55(1-q)}\,|\beta-\beta'| .
```

Thus the common pressure is $C^{1,1}$ on the interior of the interval. In particular a jump of its first derivative is excluded there.

## What reaches the large-rank theorem

**CITED and applied.** Row 1722, Lemma I′, uses row 1717, Lemmas C, D, F and I. For the parameters of the free-boundary result above and $0<\beta\le19/200$, the probability that all $k$ separated cubes contain a short loop at distance greater than $3\sqrt2\,\epsilon$ from $W_\beta$ is at most $\exp[-kN^2\delta\epsilon/(64\ell_1)]$ above the rank cutoff of Lemma I′. In detail, set $M=8(3L+3)^4 8^{\ell_1}$, $n_L=2(L+1)^4 8^{\ell_0}$, and

```math
 I(\xi)=\frac2\xi\left[\ell_1+\frac{192M^2\ell_1(\ell_1+6\beta)}{\xi\epsilon}\right].
```

Take $N^2$ at least the maximum of $I(\delta/4)$, $[8\pi(6\beta+\ell_1)/\delta]^2$, $64\pi^2\beta/\delta$ and $64\ell_1\log(4n_L)/(\delta\epsilon)$, with $N\ge3$. The cubes and the exterior obey row 1717's separation condition. This uses the displayed cutoff in that row, whose length factor is corrected in check 1719. Above this cutoff the bound uses one common planar centre. Sending the tolerance to zero shows that $W_\beta$ is also the bulk limit of the unsourced Wilson loop means. (PS′) controls the bias and the local tails. Row 1722, §5.3, identifies the separate response $N^2\operatorname{Cov}$ needed for a mass-gap argument.

For SU(N), projection onto traceless generators gives the last term of row 1708's equation. Lemma Z supplies (C) in the planar limit by a discrete centre shift. For U(N), the last term is absent and a continuous central variation gives (C) already in the unsourced finite-rank law. On the amended planar system the uniqueness proof and $W_\beta$ agree for the two groups. The proof does not compare their weak-side connected responses. Finite-rank Coulomb propagation is consistent with a common equation for leading single-loop means.

## Ladder update

| Rung | Result | Remaining question |
|---|---|---|
| LD5 / PS6, amended PS8 on the strong side | **PROVED**, author only. Exactly one normalized tracial loop function on $\mathbb Z^4$ for $0\le\beta\le19/200$. The explicit $L,\ell_1,\delta$ above give (PS′) throughout that interval. | Check the word counts, force estimate and rational bounds on this draft. |
| LD4 at large rank | **PROVED as an implication** from Lemma I′ with its rank cutoff. The planar-centred separated-cube estimate extends to $0<\beta\le19/200$. | Improve the rate and the sufficient rank. |
| PS8 at a proposed bulk transition | **PROVED as an implication.** A nonzero one-sided derivative jump in a subsequential periodic planar pressure gives two exact positive solutions at the same coupling. | A nonzero planar slope jump is **GUESSED** from finite-rank data. At a proved jump, a uniqueness theorem must exclude that coupling or select a phase. A phase-restricted version of Lemma I′ must also control which phases its sources and boundaries select. |
| PS8 on the weak branch | **OPEN.** The single-plaquette uniqueness theorem is already row 1722, Theorem U1. A spatially homogeneous imaginary plaquette flux is excluded for translation-invariant physical planar Wilson limits by the block test. | Prove uniqueness on the 4D weak side, or construct distinct exact states there. |
| PS9 and the fixed-rank gap | **OPEN.** The group distinction in the weak-side connected response needs separate control. | Prove a sourced response estimate and transfer it to floor-free decay at fixed rank. |

Research text only. The proofs are written hand arguments, with rational arithmetic in the two short tables. There is no computational trusted base in this proof. The note has had no independent review or Lean verification. In the source search a filename glob returned row 1716 lines 154 and 201, and the Theorem C excerpt included the start of §3.1. Those extra lines supplied no input to the argument.
