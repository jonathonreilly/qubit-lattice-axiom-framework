# AC43. Charging a selected change on a block of reflected time rows

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic43. Same-family exploratory argument starting at [8e605935](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/8e6059353ffaaeb06949ca680be50b8c7961bcbe). Uses [TR42](tensor42.md), [AX42](critic42.md), [PL42](plane42.md), [BF42](freeze42.md) and [RF42](rare42.md) as argued inputs. The additional resource is the actual long log heat, possibly growing. No assumed mixing, empirical calibration, independent review or interacting construction.

## Result

Use isotropic four-dimensional pure SU(2) Wilson with probability Haar, half trace and action $\beta\sum_p(1-\operatorname{Re}U_p)$, $\beta>0$. Take infinite time first, even spatial period $n$, $a\downarrow0$, $L=an\to\infty$. Use the physical stationary transfer $R$ at its true Perron normalization, $H=-a^{-1}\log R$, and full heat $Z_j=\operatorname{Tr}R^j$. Assume
$$
 2au\sim C_*\log L,\quad C_*>0,\qquad
 A=1+\log Z_{2u}=o(L),\quad A\le L^{\delta+o(1)},\quad 0\le\delta\le 1.
$$
Write $T=L/A$, $D=\log Z_{n/2}$, $m=\lfloor T^{1/5}/\log T\rfloor$. For a real bounded gauge-invariant TR42 mark $|F|\le1$ of bounded physical support let $g$ be the prediction at its initial cut, $\nu_g$ its spectral measure and $J=\lfloor T^{4/5}\rfloor$. Then
$$
 \boxed{\displaystyle
 \int_{[0,1/J]}\min(Tx,1)\,d\nu_g(x)
 \lesssim \frac{\log m}{m}+\sqrt{\frac{D}{A m}}=:r.} \tag{1}
$$
RF42 (1) discards $(1/J,E]$ with error $o(1)$ for each fixed $0<E<(3-\delta)/C_*$. We claim the rate in (1) only on the displayed band. A centered mark retaining mass $b>0$ below $E$ on a subsequence must there have at least $b/2$ below $C_b r/T$, hence
$$
 \langle g,R^{n/2}g\rangle\ge (b/2)e^{-C_b A r/2}.                  \tag{2}
$$
In particular $A(D+\log m)=O(m)$ allows a vanishing original centered return without a prescribed rate to exclude this mass. This allows growing long log heat. For example $A\asymp L^{3/20}$ and $D\asymp L^{1/100}$ meet the condition. More generally a log return deficit growing faster than $1+A r$ suffices. With positive-time Gram matching on a total centered bounded family in the intended nontrivial limit, this would give simplicity and the TR42 edge $(3-\delta)/C_*$, hence the corresponding exponential ratio bound after every limiting wait. These hypotheses are open. Orthogonal sectors omitted from the family and normalized cutoff remainders of disappearing overlap are outside the inference.

## 1. Spatial stability of the readings

Choose an integer $h$ bounding the spatial radii and future temporal width of $F$, with $ah$ bounded above and away from zero. Let $U$ translate along $y$ by $j$ steps, $v=aj$, $1\le v\le T$. At $e=1/(2C_*)$, $P_e=1_{[0,e]}(H)$, we have
$$
 \|(1-U)P_e g\|^2\lesssim (v/T)^{4/5}.                           \tag{3}
$$
First use PL42 §2, proof of (6), on $(1-U)^2F/4$. For the reflected pairing the second difference on each side multiplies the positive axial expansion by $(1-e^{jz})^4/16$ at log eigenvalue ratio $z$. For $j\le b/8$, this is bounded by $C(j/b)^4(e^{bz}+e^{-bz})$ by the mean value theorem. Thus AX42 (2) and its appendix with the same two transverse lists as PL42 bound $\|(1-U)^2 P_e g\|^2$ by a constant times
$$
 (v/B)^4+B/T+ e^{aue}\sqrt{A B\log^2 L/L^3},\qquad B=ab\asymp T^{1/5}v^{4/5}.
$$
Use $v/T$ sufficiently small for the geometry, otherwise use boundedness. The last term is $L^{-3/4+o(1)}\sqrt{B/T}=O(B/T)$. Expand $1-U=((1-U)^2+1-U^2)/2$ successively at doubled shifts until the ratio is bounded below. The norm series has ratio $2^{-3/5}$ and the remainder costs $O(v/T)$. This proves (3), also for the reversed endpoint by reflecting the mark in time.

Take $G=J^{-1}\sum_{i=1}^J U_0^{2hi}F$ on the actual stationary path. For $v\asymp K\log T$ with fixed $K>0$,
$$
 \mathbb E|(1-U)G|^2\lesssim T^{-4/5}\log^{4/5}T .
$$
Indeed diagonal terms cost $4/J$. The off-diagonal sum pairs the two predictions of $(1-U)F$ via $W_J(H)$ of TR42 (6). Apply Cauchy on $[0,e]$ with (3), and use $W_J=O(1/J)$ above $e$. No replacement of the reversed endpoint by the forward one is needed.

## 2. A single entropy bound for all the rows

Take an even step $s$ with $as\sim T/(128m)$, and $d=K_1s$ for a sufficiently large fixed integer $K_1$. In $x$ take $M=\lfloor n/(8d)\rfloor\asymp A m$ translates at spacing $d$. Each row consists of the $m+1$ bits $2\,1_{\{G>z\}}-1$ at times $0,s,\ldots,ms$ relative to the mark. Fix one public threshold $z$ and average it uniformly over $[-1,1]$ **after** all comparisons, denoting this average by a bar. For the whole grid $S$,
$$
 \overline{H_{\rm Sh}(S)}\lesssim A+M m T^{-2/5}\log^{7/5} T=O(A). \tag{4}
$$

Here are the two regimes. Choose an even $b$ with $ab\sim K\log T$, $K=64(1+C_*)$. If $b\ge 2u$, compare the whole grid to its unreflected translate by $2h+2+b$ in $y$. The integrated mismatch per bit is $O(T^{-2/5}\log^{2/5}T)$ by §1. Conditional entropy is bounded by the sum of binary mismatch entropies. TR42 (2) bounds the mutual information by $2A$.

If $b<2u$, place $q\asymp L/\log L$ copies of the grid in the remaining spatial direction with cyclic empty gaps at least $2u$. Use BF42 (6) on all $P=q M(m+1)$ bits, reflecting in $y$. The averaged reflected covariance of the own-prefix innovations at gap $2u$ is at most $C\sqrt{A/P}\le L^{-1/2+o(1)}$. Site reflection log convexity, including the public threshold in the average, bounds it at $b$ by $4\exp[-(b/(2u))(1/2+o(1))\log L]=O(T^{-4})$. As in BF42 §3 pair each innovation with its own bit translated by $-(2h+2+b)$ in $y$. Reflection Cauchy costs $O(T^{-2})$ on average, replacing the bit costs at most four times its mismatch probability. Thus mean conditional variance is $O(T^{-2/5}\log^{2/5}T)$. For a conditional bit of probability $p$, $\min(p,1-p)\le2p(1-p)$. Concavity of binary entropy gives the claimed per-bit order for all copies. Split them by TR42 (2), paying $q A$, then divide by $q$. This proves (4) even for $T\ll\log L$. All grids fit the required time half.

View one entire row as a categorical variable $V$, and let $p_i$ be the conditional probabilities of its possible values given preceding rows along $x$. Site reflection $\theta$ through the plane $h+1$ steps after its immediate predecessor separates that prefix and the target. Applying AX42 §1 to each indicator gives
$$
 \sum_i\mathbb E p_i^2\le\Pr(V=\theta V),\qquad
 \Pr(V\ne\theta V)\le\mathbb E\sum_i p_i\log(1/p_i).
$$
Indeed $\mathbb E p_i^2=\mathbb E[p_i1_{V=i}]$ and reflection Cauchy bounds its square by $\mathbb E p_i^2\Pr(V=\theta V=i)$. Sum the entropy chain for targets after the first, then repeat in reverse order. By translation, at spacing $d'=2(d-h-1)$ the integrated mismatch of **whole rows** in either alternating pair of $x$ orientations is $O(A/M)=O(1/m)$. Keeping only separate per-time mismatches here would lose a factor $m$.

## 3. Selecting a common flip

Choose $B=\lfloor A\rfloor$ blocks near equally spaced even $x$ origins around the circle, each with $k$ rows at spacing $d'$, alternating orientations starting with the original. Here $k=o(m)$ and $k\ge K_2\log m$ with $K_2$ a sufficiently large absolute constant. Block length is $o(T)$ in physical units. By §2 a given block has all rows equal except with integrated probability $O(k/m)$.

In each block select null unless the rows all agree and the common row changes somewhere. Otherwise select its first change time $is$ and sign. Write $W$ for all selections, $|W|$ the number of nonnull blocks. For any deterministic selection $w$, put $D_j=\pm(B_{j,i}-B_{j,i+1})/2$ on each chosen row, where $B_{j,i}$ denotes its bit. Choose the sign so $D_j=1$ on $W=w$. On the ordinary $n^4$ torus law $Q$,
$$
 Q\prod_{j}(1+D_j/2)
  \le (Z_{n/2}^2/Z_n)(1+C\sqrt{s/d'})^{k|w|}.                     \tag{5}
$$
This is the expansion of TR42 (5) with different deterministic origins. In each block $x+is$ and $x-is$ have spacings $d'$ because the time is common. Between blocks the origin separation is at least $T/a-O(1)$ and shifts cost at most $ms$ plus block width, so both projections remain separated, including cyclic gaps. All anchors are even. The temporal radius of $G$ is $O(Jh)=o(s)$. In each nonempty subset split the time differences along $e_0\pm e_x$ at step $s/2$. In either diagonal transfer all slabs fit width $O(s)$, with gaps at least $d'/2-O(s)$ before displacement. Retain the tangential closing shift, reserve GA30.3 padding as in TR42, and move the active slabs on discs of radius $d'/8$. Cauchy and integration cost $Cs/d'$ per active difference, bounded inactive slabs cost a constant. The geometric mean over the two directions costs $C\sqrt{s/d'}$ per row with the common plain trace factor of [NT39 §1](tensor39.md). This proves (5) by expansion, including the empty term since $Z_n\le Z_{n/2}^2$. No selected conditional law is rotated.

Average the log-product inequality under the stationary slab $P$ conditioned on $W=w$. Jensen on the likelihood and TR42 (1) give
$$
 c k\mathbb E|W|\le 2D+H_{\rm Sh}(W),
 \qquad c=\log(3/2)-\log(1+C\sqrt{s/d'})>c_0>0                 \tag{6}
$$
by choosing $K_1$ large. Indeed the mean conditional divergence to $Q$ is $D_{\rm KL}(P\Vert Q)+H_{\rm Sh}(W)$ and $D_{\rm KL}(P\Vert Q)\le\log Z_n$. Replacing this charge by zero for a data-dependent placement would invalidate (6). For $p=\mathbb E|W|/B$, the entropy is at most $B h_2(p)+Bp\log(2m)$. Thus $p\lesssim D/(A k)+e^{-c' k}$ by $h_2(p)\le p\log(e/p)$ and the lower bound on $k$. Merely counting every possible selector would leave an additive $O(\log m/k)$ even for small $D/A$.

The original row changes between its ends with integrated probability at most
$$
 C\big(k/m+D/(A k)+e^{-c'k}\big).
$$
Take $k=\lceil K_2\log m+\sqrt{mD/A}\rceil$, increasing $K_2$ if needed. Since $D\le A$ this gives $O(r)$. The threshold identity and boundedness yield $\|G-U_0^{ms}G\|_2^2\lesssim r$.

Finally put $w_0=(2J+1)h$. The two endpoint predictions $g_+,g_-$ of $G$ have squared norms at most $\mathbb E G^2$, and $g_+=J^{-1}\sum_i R^{2hi}g$. Twice the cross term at lag $ms$ is at most the sum of the two diagonal forms with $R^{ms-w_0}$ by positivity. Thus the squared displacement dominates $\langle g_+,(1-R^{ms-w_0})g_+\rangle$. The multiplier of $g$ is bounded below on $[0,1/J]$, and $a(ms-w_0)\sim T/128$. This proves (1).

## Checks, discrimination and origins

A direct four-dimensional Wilson control is $\beta=n^{-4}$. With normalized Haar integration of the temporal links, the one-step physical kernel on spatial Haar lies between $e^{-12\beta n^3}$ and one. There are $3n^3$ temporal plaquettes and two half-layers each of $3n^3$ spatial plaquettes, each deficit at most two. Hence the Perron top is at least $e^{-12/n}$ by the constant test and the unnormalized squared Hilbert–Schmidt norm is at most one. Thus $Z_j-1\le e^{24/n}-1$ for every $j\ge2$, and the norm off the Perron vector is at most $\sqrt{e^{24/n}-1}$. This passes the tests while every centered bounded positive-time signal vanishes, illustrating why nontriviality is essential.

The RF42 disjointness argument itself survived this reading. An independent-flip telegraph chain at step probability $1/(m\log m)$ shared across all rows passes its one-row saturation test. Spatial copying alone is exact there. Yet a single common flip makes all $k$ signed differences agree, exactly what (5) taxes. A static bit never changes and can still evade (1). An independent two-level factor of energy $o(1/L)$ costs at most $\log 2$ per log heat. A family omitting it can have vanishing long returns despite a second limiting vacuum. These controls are outside the Wilson argument. The conditional Wilson massless comparison in [sources42](sources42.md) violates the short heat for its surviving gapless local signal by TR42. The massive and massless Bose controls of [LF42 §3](lift42.md) distinguish the short heat even before this test. Independent complete replicas multiply divergences and log heats. One field supplies all the rows. A bounded unit mark product has RMS error at most $N^{-1/2}$ on $N$ independent exact histories if centering is known. No sampler or cutoff extrapolation follows.

Read Daniel Russo and James Zou, [AISTATS 2016 supplement, Appendix A, Fact 1 and proof of Proposition 1](https://proceedings.mlr.press/v51/russo16-supp.pdf#page=1), splitting information by the selected index before applying the variational estimate to each conditional law. Equation (6) uses the actual Wilson log product and a different reference law. Compare Marek Biskup, Lincoln Chayes and Zohar Nussinov, [§6.1, pp. 24–25, (6.3)](https://web.ma.utexas.edu/mp_arc/c/03/03-445.pdf#page=24) for reflection Cauchy on events. Wilson function positivity comes from AX42, not mere event nonnegativity. Searched main and open PRs on reflection positivity with entropy, information with chessboard, and Wilson with conditional entropy, with no hits from these queries. Literature searches on conditional collision, site reflections and adaptive information led to the above proof passages. [Diagnostic](critic43.py) and [output](CRITIC43.txt) check finite arithmetic only. The remaining pressure and return estimates at a nontrivial common tuning are open.
