# Repo search

Row 1808, research text at `7ab9c4600`. This note grants no status. I searched Markdown and TeX on `origin/main` (8b11ae2bb), `pr/10114` (f76f6c649), `pr/10133` (89faef229), `pr/10134` (1e70c7211) and `pr/10141` (c73ad7b17).

- The terms “kernel-frustrat”, “kernel-bond mark”, “Theorem SHEET”, “sheetk-astra62”, “SW-c” and “SW-e” gave no hits there. Method terms included “normalized kernel”, “chessboard estimate”, “one bad plaquette per cell”, “private link”, “private pivot”, “tilted Haar”, and “adv3.json”.
- **CITED.** Main and PR 10141, `research/ym4d/library/lg1.md`, Lemmas 3–4, give reflection positivity at site and bond cuts on even Wilson tori. For $n$ reflected slabs their bound is $\lvert\mu(\prod_j F_j^{[j]})\rvert\le\prod_j\mu(\prod_k F_j^{[k]})^{1/n}$. It supplies the reflection input to POS. Main's `.claude/science/physics-loops/su2-gauge-aligned-response-20261108/parts/marginal-normalized-regional-coercivity.md`, (1)–(3), gives the radial correction $[\log Z(tr)-\log Z(t)]/u$ for a mean of norm $r\le1$. It vanishes at $r=1$, the straight-path case here.
- **CITED.** PR 10114, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/PROOF.md` 5428–5451, selects one bad plaquette per disjoint cell. Its Proposition A2 gives $(4096e^{-\beta\eta^2/4})^{\lvert R\rvert}$ for a noncompact Gaussian curvature law by a determinant bound. Its snapshots repeat this argument. The compact Wilson law here needs a different estimate for the selected plaquettes.
- **CITED.** The source index identifies the Sussman–Alpoge outline, prepared with Claude and Codex, at `31a47c543775`. I used chunks 01 and 03 and the AM6 entry in `obligations.md`. `YM4_sketch_500.tex` 394–416 distinguishes mass preservation from identification of a random variable. Its lines 2898–2942 prove AM6 by reflection. `theorem_0_complete_account_raw_II.tex` 108696–108738 states the compact-group torus lemma. Row 1801 uses this input for arbitrary sign flips. The local Balaban digest treats weak-coupling large fields. The step used here is the Wilson reflection estimate. [Outline index](sa-index/README.md) · [Obligations](sa-index/obligations.md) · [Balaban quotations](lit-balaban.md)
- **CITED.** In this lane, row 1794 §5.4 gives the conditional product kernel. Row 1807 §8 already gives the fourth power of the one-bond tail for the planar family. Rows 1801 and 1806 give POS, T, TE, E, the rooted tree count, and the corrected face-cell threshold $9^6/10^7$. Section 6.1 of row 1801 gives 1,536 choices at side four. We use all these results. The November 8 search digest indexes earlier obligations. The registry's operator sheets are analytic sheets of a resolvent. The SU2 ladder assigns this extension to row 1808. [Ladder](ladders/SU2.md) · [Row 1801](gap-su2-sheets-fable.md) · [Check 1806](gap-su2-sheets-fable-check-astra62.md) · [Row 1804](gap-su2-necessity-astra62.md) · [Check 1807](gap-su2-necessity-astra62-check-opus.md) · [Prior search](prior/repo-search-2026-11-08.md)

The target-specific prior note was absent at intake. A further search for residue-sum ordering, the mixed-Hessian Rayleigh test, a small-circle path at a common angle, and a translated-path bound for capacity gave no matching argument on the five refs or in this checkout.

## Work plan

1. Read the SU2 ladder, the governing rules, the outline index and the named rows. Fix the measure, mark and activity in the notation of those sources.
2. Test a joint fine-plaquette and kernel-bond estimate with the exterior integrated. Track its dependence on the kernel strength, block size and volume.
3. Sum the resulting bounds on the coarse cell graph. Check the constants on the requested beta interval with rational arithmetic.
4. Match each filed well to a mark or a certified barrier. Give the U(1) and five-dimensional SU(2) controls. Record what follows for SW-c and SW-e.

## Joint law and mixed sets

**PROVED from the CITED kernel.** Work on a periodic fine torus of even side $L\ge4$, divisible by $s=L_c\in\{2,4\}$. Use one orientation per link. The Wilson density is proportional to $\exp(\beta\sum_p t(U_p))$. Integrate the entire joint probability law

$$
 \mu_\beta(dU)\prod_c z_G(a)^{-1}\exp\{a\,t(V_c^{-1}W_c(U))\}\,dV_c .
$$

Here $t=\tfrac12\operatorname{Tr}$ on SU(2), $t=\cos\theta$ on U(1), and $z_G(a)=\int e^{at(g)}dg$. Equation (6.3) of row 1781 uses $a=\alpha\beta$. At fixed $U$, Haar translation and inversion send $V_c$ to $H_c=V_c^{-1}W_c(U)$ with Jacobian one. The $H_c$ are mutually independent tilted Haar variables, independent also of the whole fine field. For a fine face set $P$ and coarse bond set $J$, use each object once. Then

$$
 {\mathbb P}(P,J\ \text{all marked})
 =\mu_\beta(P\ \text{all marked})\,q_G(a,\delta_k)^{|J|},
 \qquad q_G=\frac{\int_{t\le-1+\delta_k}e^{at}\,dg}{z_G(a)} .
$$

This identity includes overlapping paths, arbitrary witness sets and any input fine law. It requires integration over the coarse links. Write $h_G$ for Haar cap mass. For $a\ge0$ and $0<\delta_k<1$, $q_G\le h_G(\delta_k)e^{-a(1-\delta_k)}/z_G(a)$. Jensen gives $z_G(a)\ge1$. The derivative of $q_G$ is the covariance of a decreasing indicator and $t$, hence is nonpositive. Both groups and both dimensions obey these formulas.

## The mixed cluster at fine resolution

**PROVED.** A fine face has a mark when $t(U_p)\le-1+\delta_0$. A coarse bond has a mark when $t(H_c)\le-1+\delta_k$. Connect two fine faces through a common fine link. Connect a face to a coarse bond when the path uses a link of the face. Also connect coarse bonds with a common coarse endpoint. The last rule allows clusters made entirely of kernel bonds. Count each geometric object once.

For either block size in four dimensions, take

$$
 \kappa_{\rm bad}=1/10,\qquad \delta_0=1/20,\qquad
 \delta_k=\begin{cases}1/32&0\le a<2,\\4/25&a\ge2.\end{cases} \tag{1}
$$

For any object $o$, the sum of $e^{|\Gamma|/10}\mathbb P(\Gamma\text{ all marked})$ over connected $\Gamma\ni o$ is at most $1/19$ for a face root and $1/40$ for a bond root. The respective margins below $1/8$ are $11/152$ and $1/10$. All bounds in this section hold for $2\le\beta\le8$.

**Fine input, CITED.** Write $h_G(\delta)$ for the Haar cap and $D_G(x)=e^x/z_G(x)$. Row 1801, CBG and POS, give $Z(\beta^P)\le Z(\beta)$ for a change of sign on any set $P$. T supplies $e^{-2\beta(1-\delta)|P|}$. SWAP and TE multiply this by $\min(1,D_G(6\beta)h_G(\delta))^{3|P|/8}$. Row 1806 proves that at width $1/20$ the resulting one-face weight, including $e^{1/10}$, is less than $1/56$ throughout the interval. E gives a different bound when the relevant pivot links are free in a frozen exterior. Here POS applies to the integrated periodic fine marginal.

**Bond weight.** On $S^3$ the density of $u=1+t$ is $2\sqrt{2u-u^2}/\pi$. Since $\sqrt{1-u/2}\le1-u/4$,
$$
 h_2(\delta)\le (601/1000)\delta^{3/2}(1-3\delta/20).
 \tag{2}
$$
The coefficient bounds $4\sqrt2/(3\pi)$ by squaring with $\pi>314/100$. At $a=2$, $z_2(2)\ge1+1/2+1/12=19/12$ from the second and fourth moments $1/4,1/8$. They follow by integrating the displayed density, or by the second and fourth coordinate moments of the unit sphere. At width $4/25$, $e^{1/10}q_2$ is bounded by
$$
 \frac{601}{1000}\frac{8}{125}\frac{122}{125}
       \frac{21}{100}\frac{12}{19}<\frac1{200}.
$$
Indeed $\sum_{j=0}^5 (79/50)^j/j!>100/21$. Monotonicity of $q_2$ gives the same bound for $a\ge2$. At width $1/32$, use $e^{1/10}\le10/9$ and $\sqrt{1/32}<1/5$ in (2). This also gives $e^{1/10}q_2<1/200$, for every $a\ge0$.

**Count.** In dimension $d$ a face has at most $4(2d-3)$ face neighbours and two bond neighbours. In each of its two directions at most one parallel edge lies on a coarse line, since $s\ge2$. A coarse bond has at most $2(d-1)s$ face neighbours and $4d-2$ bond neighbours. Lattice identifications can reduce these counts. Use row 1801's ordered breadth-first tree from COUNT, with separate slots for faces and bonds. A rooted tree decodes from the actual root. The joint-set identity bounds its weight by the product of its one-object weights. For truncated trees an omitted child contributes 1. Thus $A=1/19$, $B=1/40$ bound the two tree sums by induction if
$$
 (1+A)^{20}(1+B)^2/56\le A,\qquad
 (1+A)^{24}(1+B)^{14}/200\le B. \tag{3}
$$
These are rational comparisons. Their respective left sides lie between $52334/10^6$ and $52335/10^6$, and between $24195/10^6$ and $24196/10^6$. Clearing denominators proves (3). Taking the limit in the truncation proves the claim.

## One selected fine face per coarse cell

**PROVED.** Assign the positively oriented face $(x,i,j)$ to the half-open coarse cell of its base $x$. Select at most one face in each cell, in arbitrary positions and orientations. On the *whole periodic torus*, both positive edges of a selected face starting at $x$ are free of later tests in the following order. Write $x=sz+r$, $0\le r_\nu<s$. Remove faces in decreasing order of $\sum_\nu r_\nu$ and break ties arbitrarily.

Indeed, a face using the forward edge $(x,i)$ has base $x$ or $x-e_\nu$ for $\nu\ne i$. Within the same coarse cell the only selected face is the present one. If $x-e_\nu$ belongs to another cell, $r_\nu=0$. Its residue in direction $\nu$ is $s-1$. Its residue sum is larger by $s-1$, including across the torus seam. Its test has already been removed. This proves the assertion for either lower edge and every selected subset.

Let $n$ be the number selected. In the signed Wilson law of SWAP a free link has conditional Haar density at most $D_G(2(d-1)\beta)$ by CAP′. Integrate one lower edge conditional on all other links. The later indicators are measurable against those links. After the bound the remaining expectation is still in the same signed law. Iteration and POS give
$$
 \mu_\beta(\text{all selected faces marked})\le v^n,\qquad
 v=e^{-2\beta(1-\delta_0)}
        \min\{1,D_G(2(d-1)\beta)h_G(\delta_0)\}. \tag{4}
$$
Here every selected face pays one cap factor. TE on an unrestricted 4D set pays at least $3n/8$ such factors. The order uses the assignment to half-open cells. It requires neither a cut of the torus nor independence of fine plaquettes.

### A sharper bound using several links of the same face

**PROVED.** The other two edges give additional room at the upper end of the low-coupling range. For a face in directions $i,j$ let
$$
 k=2+{\bf1}_{r_i<s-1}+{\bf1}_{r_j<s-1}.
$$
All $k$ edges are free of later tests. For example, consider the $i$-edge based at $x+e_j$ when $r_j<s-1$. The possible bases are $x+e_j$ and $x+e_j-e_\nu$ with $\nu\ne i$. A base outside the original cell requires $\nu\ne j$ and $r_\nu=0$. Its residue sum increases by $s$. Exchange $i$ and $j$ for the other edge.

Fix the other links under the signed law. Two distinct edges of this face cannot belong together to another elementary face, since $L\ge4$. Absorb constant links and inversions into Haar variables along the face. Its oriented product becomes $g=u_1\cdots u_k$. The remaining terms that involve these variables have the form $\sum_j m_j\cdot u_j$, with $|m_j|\le(2d-3)\beta$. Each of the $k$ links lost its tested face from its staple sum. The conditional density also has the factor $e^{b t(g)}$, with $|b|=\beta$.

Write $P_j=u_1\cdots u_j$, $P_0=1$, $P_k=g$. The intermediate $P_j$ have product Haar as reference measure on each fiber. Let $H(g)$ be the integral of the conditional weight on this fiber. To compare it to $H(e^{n\theta}g)$, replace $P_j$ by $e^{nj\theta/k}P_j$. Here $n$ is a unit imaginary quaternion. Intermediate Haar measure is preserved. The new $j$th factor is
$$
 \cos(\theta/k)u_j+\sin(\theta/k)P_{j-1}^{-1}nP_j .
$$
Average over axes $n$ at fixed $\theta$. All sine terms in the log weight have zero mean. Jensen's inequality inside the fiber integral gives
$$
 \mathbb E_n H(e^{n\theta}g)\ \ge\
 H(g)\exp[-\beta(1-\cos\theta)-k(2d-3)\beta(1-\cos(\theta/k))].
$$
This holds at every $g$, including the center of a cap. Integrate in the Haar angle. Put $\lambda=\beta(1+(2d-3)/k)$. Using $1-\cos t\le t^2/2$ gives the following cap-density bound for SU(2)
$$
 \frac{H(g)}{\int H}\le
 B_{k,d}(\beta):=\sqrt{\pi/2}\,
              \frac{\lambda^{3/2}}{1-1/\lambda}\qquad(\lambda>1).
 \tag{5}
$$
Indeed the lower integral is at least $(2/\pi)\int_0^\infty e^{-\lambda t^2/2}(t^2-t^4/3)\,dt$. Up to $\sqrt3$ use $\sin t\ge t-t^3/6$. Beyond $\sqrt3$ the lower polynomial is nonpositive. The two Gaussian moments give (5).

Thus (4) holds with a separate factor $\min(1,B_{k,d}h_2)$ for each selected face. The bound also permits $D_2(2(d-1)\beta)$ in place of $B_{k,d}$ whenever smaller. All products use conditional integration in the residue order. A five-dimensional face has the same four edges and two lower pivots. Only its external staple count changes, to seven. On the circle the two signs of the axis give the same Jensen step. The Haar angle is uniform on $[0,\pi]$. For $\lambda\ge1$ integration over $[0,1/\sqrt\lambda]$ gives the explicit circle bound $B^{(1)}_{k,d}=\pi e^{1/2}\sqrt\lambda$. The cap is $h_1(\delta)=\arccos(1-\delta)/\pi$. The powers of $\delta$ differ.

## Coarse-cell activity on the full interval

**PROVED.** Assign a coarse link to the cell at its positive base. A cell has a mark if any assigned face or bond has one. Use face neighbours first. For a prescribed set $X$ of $m$ cells choose one witness in each. Different cells supply distinct objects. Sum the product bound over the choices. There are $d$ bond choices and $N=\binom d2s^d$ face choices per cell. The fractions of faces with $k=2,3,4$ are $1,2(s-1),(s-1)^2$, divided by $s^2$. Write $\bar B$ for their weighted average in (5). The result is
$$
 e^{\kappa m}\mathbb P(X\text{ all marked})\le x^m,\qquad
 x=d e^\kappa q_G+N e^{\kappa-2\beta(1-\delta_0)}
                      \min(1,\bar B h_G(\delta_0)). \tag{6}
$$
One can clip each factor separately before averaging. This estimate keeps all 1,536 possible face locations at $s=4$. It reduces the cost assigned to each location.

**CITED counting step.** For a degree-eight graph, row 1806 improves the rooted count by reserving the parent edge below the root. Put $t=1/9$. If $x\le T=t/(1+t)^7=9^6/10^7$, the sum of each branch is at most $t$ by induction. The root sum is at most $t(1+t)=10/81$. This leaves $1/648$ below $1/8$. The estimates also bound the weighted probability of the root's actual marked component.

**PROVED widths in four dimensions.** Use $\kappa=1/10$ and the bond widths (1). Each row holds from the stated $\beta_*$ through 8. In particular the same mixed mark works at both resolutions with $\delta_0=1/500$ for side four, or $3/250$ for side two. At side four this raises the face width from about $10^{-6}$ to $1/500$ at $\beta=2$, while adding the kernel marks. The original width $1/20$ works from $53/10$ at every strength under (1), or from 5 for $a\ge5$.

| $s$ | $\beta_*$ | $\delta_0$ | $e^\kappa q_G$ at most | $\bar B$ at most | lower bound $E$ for $e^{2\beta_*(1-\delta_0)-\kappa}$ | upper bound for $x$ |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | $3/250$ | $1/200$ | $101/5$ | 47 | $527/10000$ |
| 4 | 2 | $1/500$ | $1/200$ | $35/2$ | 48 | $502/10000$ |
| 4 | 3 | $1/200$ | $1/200$ | $297/10$ | 353 | $475/10000$ |
| 4 | 4 | $3/200$ | $1/200$ | 44 | 2387 | $512/10000$ |
| 4 | $9/2$ | $1/40$ | $1/200$ | $259/5$ | 5846 | $523/10000$ |
| 4 | 5 | $1/25$ | $1/200$ | $601/10$ | 13347 | $531/10000$ |
| 4 | $53/10$ | $1/20$ | $1/200$ | $326/5$ | 21290 | $514/10000$ |
| 4 | 5 | $1/20$ | $1/10000$ ($a\ge5$) | $601/10$ | 12078 | $514/10000$ |

Here are rational certificates for the table. For $u=2\beta_*(1-\delta_0)-1/10$, $m=\lfloor u\rfloor$, $r=u-m$, each $E$ is at most $(1957/720)^m\sum_{j=0}^5 r^j/j!$. The first seven terms of $e$ give $1957/720$. For the $\bar B$ column use $\pi/2<11/7$ and bound $\sqrt{(11/7)\lambda^3}$ by rounding its square root up on the $10^{-9}$ grid. This is the integer test $(b-1)^2q<10^{18}p\le b^2q$ for radicand $p/q$, with equality handled by the exact square. In (2), upper bounds for $\sqrt{\delta_0}$ in table order are $0.1096,0.0448,0.0708,0.1225,0.1582,0.2,0.2237,0.2237$. All terminating decimals here are rationals. Substitution gives the last column by multiplication. Its largest entry leaves $441/10^7$ below $T$. For $a\ge5$ use $z_2(5)\ge1+25/8+625/192$, (2), and $e^{41/10}>58$ by the same exponential test. On increasing $\beta$, each $B_{k,d}$ grows by at most $(\beta/\beta_*)^{3/2}$. The log derivative of the unclipped fine bound is at most $3/(2\beta)-2(1-\delta_0)<0$. The energy-only bound also decreases. No monotonicity of physical plaquette probabilities is assumed.

**Corner neighbours.** If touching at any corner counts, the degree in four dimensions is at most 80. Take $\delta_0=1/2500$ and $\delta_k=1/256$ for $a<5$, $4/25$ for $a\ge5$. Now $e^\kappa q_2<1/6000$ by (2) and $e^\kappa\le10/9$, or by the last table row's bond estimate. For side four use $\bar B\le35/2$ at two and $E\ge48$. For side two use $\bar B\le101/5$ and $N=96$. In both cases (6) gives $x<7/2000<1/224<y_{80}$. Indeed $y_{80}^{-1}=80(1+1/79)^{79}<80e<224$. COUNT gives $1/79$.

**A constraint on the width, PROVED.** A fixed width $4/25$ cannot cover the whole range of *kernel strengths* in the face-cell estimate. At $a=0$, independent Haar bonds alone mark one 4D cell with probability $1-(1-h_2)^4$. In the cap integral, $\sqrt{1-u/2}\ge\sqrt{23/25}>19/20$ on this interval. Using $\sqrt2>7/5$ and $\pi<22/7$ gives $h_2>(4\cdot7/5)/(3\cdot22/7)\,(8/125)(19/20)>1/28$. Even the singleton probability exceeds $1-(27/28)^4>1/8$. Continuity extends failure to sufficiently small positive $a$. The same example works in 5D and on the circle, where $\arccos(1-\delta)/\pi\ge\sqrt{2\delta}/\pi$. This explains the strength dependence in (1).

## The two control theories

**PROVED.** The independence identity, the residue order, the shared rotation in (5), and the tree count all apply to the two controls. Here are explicit widths for both sums, to give the numerical scope. Use face-neighbour cells and $\kappa=1/10$.

- **Four-dimensional compact U(1).** Take $\delta_0=2^{-30}$ and $\delta_k=1/65536$ for $a<4$, or $4/25$ for $a\ge4$. Since $\sin(t/2)\ge t/\pi$ on $[0,\pi]$, $h_1(\delta)\le\sqrt{\delta/2}$. At $a=4$, $z_1(4)\ge1+4+4=9$ by the circle moments $1/2,3/8$. Hence $e^\kappa q_1<1/200$ in either case, using $e^{3.26}>10$ for the large width. For (6), $\lambda\le7$ at $\beta=2$, so $\pi e^{1/2}\sqrt\lambda<14$ using $\pi<22/7$, $e^{1/2}<5/3$ and $\sqrt7<8/3$. The product with the decreasing energy bound is largest at two. Thus $x<1/50+1536\cdot14/(48\cdot32768)<7/200<T$. For arbitrary fine sets use TE with $D_1(6\beta)<37$, obtained by the same angle integral with $\lambda=6\beta\le48$. The weighted face factor is at most $(1/48)(37/32768)^{3/8}<1/200$. The Fourier proof of POS and the cyclic pivot exponent are in row 1806.
- **Five-dimensional SU(2).** Take $\delta_0=1/6400$ and $\delta_k$ from (1). Row 1806 proves the dimension induction for POS. The cyclic TE exponent is at least $3/10$, and the density factor is $D_2(8\beta)$. Its bound $\sqrt{\pi/2}\,64^{3/2}/(1-3/256)<660$ follows from row 1806. With (2) the weighted fine factor is at most $(1/48)(660\cdot601/(1000\cdot80^3))^{3/10}<1/200$. For cells at $\beta=2$, $\lambda\le9$ and $B_{k,5}<39$. The fine part in (6) is less than $10240\cdot39\cdot601/(48\cdot1000\cdot80^3)$. Adding the bond part $1/40$ gives $x<7/200<9^9/10^{10}$. Degree ten gives a rooted sum at most $1/9$.

For the mixed fine graph in either control the degree is at most 50, and both weighted factors are below $1/200$. A common tree bound $1/32$ follows from $(33/32)^{50}/200<1/32$. Indeed $(33/32)^{50}<e^{25/16}<5$. All cap bounds here concern the same cosine or half-trace normalization. These calculations give no signed comparison of two periods on the calibrated trajectory of crux card §3.

## Which wells does the mark see?

The barrier used here is the infimum, over paths from the strict lower maximum to any point of greater action, of the largest action loss on the path. For disconnected components of global maxima we use paths ending in the other component. The field outside its twelve links stays fixed along such a path.

**CITED and PROVED, row 1783.** The hand construction and the printed CHIMNEY-WELL have a fully frozen bottom *fine* plaquette at $-I$. This face alone puts the exterior in every positive-width mark above, even at $V=W=I$. The sign of the bottom product has the same interpretation for the circle chimney. The construction embeds in 5D. The filed Lean theorem `ChimneyCert.CHIMNEY_WELL` certifies the specified strict lower maximum and a higher competitor.

**CITED and PROVED, row 1804 planar.** At the lower point $W_i=1$ and all four mismatches have $t=2v^2-1$. At $v=7/25$ the cap coordinate $1+t$ is $98/625<4/25$, with slack $2/625$. In the parameter family $t_{\rm par}<1/8$, $v=2t_{\rm par}/(1+t_{\rm par}^2)<1/4$, so $1+t<1/8$. The same formula covers the printed fixed-stiffness case. The 4D stiffness there is $5\beta/2$ or greater in the maximal-staple construction. Thus $a\ge5$ on this band. The face-cell, corner-cell and mixed fine tests at these stiffnesses all use width $4/25$. This includes the circle twin and the five-dimensional family ($m=7$), with the same mismatch. Row 1807 gives much smaller sample escape bounds. Coverage here needs no path computation.

**PROVED, a barrier bound for the entire planar family.** In the variables of row 1804 put $d=-2w/|w|^2$ for its higher witness. Set
$$
 X_i(\tau)=\frac{1+\tau Q_{i-1}d}{\rho},\qquad
 Y_i(\tau)=X_{i+1}(\tau),\qquad S_i=1,\qquad
 \rho^2=1-4\tau(1-\tau)v^4,\quad 0\le\tau\le1 .
$$
All four denominators agree because $|w|^2=v^{-4}$ and $\operatorname{Re}(Q_jw)=1$. Thus every fine-face square stays zero. The residual of the kernel square is exactly $(\rho^{-1}-1)(1-q_i)$ because the terms containing $d$ cancel. The tilt $-\epsilon\sum_i\operatorname{Re}(X_i+Y_i)$ can only improve on its initial value. The higher endpoint is the original rational competitor. In plaquette units this gives
$$
 \text{escape loss}/\beta\ \le\
 8(a/\beta)u^2\big[(1-v^4)^{-1/2}-1\big]^2 . \tag{7a}
$$
In particular the loss is $O(v^8)$ at bounded $a/\beta$. At the printed $v=7/25$, $(1-v^4)^{1/2}>9969/10000$ by squaring. The first factor is below $1921/100$ in 4D, using $v'/v<1+10^{-6}$ in the maximal-staple formula. Fixed stiffness gives a smaller factor. Hence the right side is less than $(1921/100)(31/9969)^2<19/100000$. In the $t_{\rm par}<1/8$ family use $v<1/4$, $\sqrt{1-v^4}>499/500$, and $8(a/\beta)u^2<21$. This gives $21/499^2<19/100000$ there as well. For the 5D examples with $m=7$ the bound scales by $7/5$. For the planar circle twin replace $v^4$ by $v^2$ in $\rho^2$ because $|w|^2=v^{-2}$. Its bound becomes $8(a/\beta)(1-u)^2$. Thus even its power in $v$ changes.

**PROVED, row 1804 positive-trace chimney.** This lower maximum is outside the two-part mark. Every fine trace is at least $\gamma^2>0$, and every mismatch equals $+1$. Here $\gamma=20000/100000001$ and $\sigma=99999999/100000001$. There is an escape path with loss less than $19\beta/200$. This replaces the 2,000-point interpolation in row 1807 with a scalar polynomial inequality.

Use row 1804's four imaginary sign vectors $v_i$ in $2A_i^{**}=1+v_i$, and its $b_i=(\mathrm i-\mathrm k,-\mathrm i+\mathrm j,\mathrm i+\mathrm k,-\mathrm i-\mathrm j)_i$. For $0\le t\le3/5$ set
$$
 B_i=1,\qquad A_i=c+p v_i,\qquad M_i=r+e b_i,\qquad
 (c,p)=\frac{(3-t^2,\,2t)}{3+t^2},\quad
 (r,e)=\frac{(18-t^2,\,6t)}{18+t^2}.
$$
All links are unit since $c^2+3p^2=r^2+2e^2=1$. In units $\beta=1$, put $J=2p+r(2p^2-2cp)+e(2cp+6p^2)$. The gain from the identity is
$$
 R(t)-2e^4+4(\sigma-1)J+
 4\gamma\big[c-1+r-1+(c^2-p^2)r-4cpe-1\big],\qquad
 R=4[(13/5)(c-1)+3(r-1)+J].
 \tag{7}
$$
For the bottom word at each corner the $q_i$ part is $r(-2cp+2p^2)+e(-c^2+2cp+3p^2)$. The scalar part is $r(c^2-p^2)-4cpe$. The imaginary outer pins add $2p+e$ per corner. These identities follow by multiplying the three sign vectors in the word with $q_i=(\mathrm i,\mathrm j,\mathrm i,-\mathrm j)_i$. The middle face loses $2e^4$ since $M_1M_2-\overline{M_3M_4}=2e^2\mathrm i$, as in row 1804.

Write $D=(3+t^2)^2(18+t^2)$. Expansion gives $5DR=t^2(-2376+6240t-3544t^2-224t^4)$. In particular $R(3/5)=274/12495>1/50$. For the lower bound, $P=D(9+100R)$ has the following coefficients in ascending powers of $t-1/3$.
$$
 (28208/729,\ 3472/81,\ 820684/27,\ 736276/27,\
       -234347/3,\ -8942,\ -4471).
$$
Set $w=t-1/3$. Then $|w|\le1/3$. The first two terms exceed $38-43/3>0$. The coefficient left after bounding all higher terms below by a multiple of $w^2$ exceeds
$$
 30000-28000/3-79000/9-9000/27-4500/81>0.
$$
Hence $R>-9/100$ on the entire path.

On this interval $1-c<1/4$, $1-r<1/20$, $p\le2/5$, $e\le1/5$ and $c^2-p^2\ge0$. Thus the bracket in (7) is greater than $-2$. Also $|J|<4$, $1-\sigma<1/10^7$ and $\gamma<1/5000$. The total correction is bounded below by $-2/625-8/5000-16/10^7>-1/200$. The endpoint gains more than $3/200$. The entire path stays above $F(0)-19/200$. Homogeneity restores $\beta$.

**Five-dimensional reading.** With cancelling fifth staples the path is identical. For the positive lift filed in check 1807, $t_5=1/20000$ and $\xi=2t_5/(1+t_5^2)<1/10000$. The extra loss is $8\xi[(1-c)+(1-r)]<24/100000$. The endpoint still gains, and the barrier is below $12\beta/125$. For the other positive lifts of this chimney in row 1804, the stated rational competitor gains at most $14/255+56/5000<1/15$ by its reference gain and perturbation bound. Its prescribed $\xi$ is smaller than one hundredth of any chosen lower bound on that gain, hence $\xi<1/1500$. The extra loss is less than $8(3/10)/1500$. The endpoint still improves and the loss is below $97\beta/1000$ for every such lift. **Circle reading.** Row 1804 has a different circle chimney with all traces positive and all mismatches $+1$. It also misses the mark. Its alternating imaginary axes have different dot products, so (7) is specific to the stated SU(2) data. At fixed $A_i=\exp(n_i\theta), M_i=\exp(n_i\phi), B_i=1$, its exact gain divided by four is
$$
 \gamma[\cos(2\theta+\phi)-1]-\sigma\sin(2\theta+\phi)
 +(2+2\gamma)(\cos\theta-1)+2\sigma\sin\theta
 +(3+\gamma)(\cos\phi-1)+\sigma\sin\phi .
$$
First increase $\theta$ to $\pi/2$ at $\phi=0$. At $\gamma=0$ the loss is $8(1-\cos\theta)(1-\sin\theta)$. Its maximum on this arc is $12-8\sqrt2<69/100$, by differentiation. The perturbation loses at most $16\gamma+8(1-\sigma)<1/250$. Next keep $\theta=\pi/2$ and increase $\phi$ to $\arctan(3/4)$. The varying part per corner is $3\cos\phi+2\sigma\sin\phi$, concave on the interval. The smaller endpoint is a lower bound throughout. The last point is the higher competitor of row 1804. This gives a circle escape below $7\beta/10$. The zero-staple twisted circle ring also has a barrier at least $2(\sqrt2-1)\min(a,\beta)$ by row 1753. No small SU(2) number transfers from a quaternion path to that ring.

### The original planar well in row 1753

**CITED.** Row 1763, `WellCert.WELL`, certifies the printed $a=\beta$ data. The lower point is a strict nonglobal local maximum. The receipts for this theorem and `ChimneyCert.CHIMNEY_WELL` use the Lean kernel, core and release Mathlib, with `propext`, `Classical.choice` and `Quot.sound`. They report no `native_decide`. Those checks concern existence and the higher competitors.

The coarse *plaquette* product of the four $V_i$ equals $-1$. The four mismatch observables each refer to one coarse link and one fine path. On the printed lower point the four mismatch traces, in cyclic order, lie within $10^{-6}$ above $0.918220,0.867193,0.856644,0.862316$, respectively. The four internal fine traces lie within $10^{-6}$ above $0.946196,0.939498,0.954605,0.953035$. These are exact rational diagnostics from the printed seeds. Other fine faces depend on the realization of the outer staple sums. The block certificate alone identifies no face or bond of (1). The realization lemma gives a choice of far links for a prescribed sum.

**PROVED, an unmarked realization of the printed planar well.** In fact its outer pins admit a physical collar for which *every* fine face and every kernel bond passes the regular test (1). Here is one choice. Use the lattice-positive orientation for in-plane links. Conjugate $f_l,U_l^*$ when the row's edge is oriented backwards. The certified `unitTable` and `fieldTable` at lines 368–412 of `WellCert.lean` give these bounds by cross multiplication.
$$
 |\langle U_l^*,\mathrm k\rangle|<3/5,\quad
 t(U_l^*)>-1/6,\quad |(f_l)_{\mathrm k}|<3/100,\quad
 |(f_l)_{\mathrm k}|<1/50,\ (f_l)_0>2/25\ \text{on spokes}.
$$
For example the largest absolute $\mathrm k$ component of the unit table is $200/339$. The kernel theorem `staple_cap` gives norms below $33/100$ on the boundary and $12/100$ on spokes. In the original lower field, each boundary slot has total field $\mathrm{strength}_l U_l^*$. Dotting it with $U_l^*$ gives the sum of a fine trace, a mismatch trace and the outer pin term. Since $\mathrm{strength}_l\ge1843/1000$ and each trace is at most 1, both traces are at least $513/1000$. This accounts for all four internal faces and all four block mismatches.

Keep the original twelve links in the central $2\times2$ square. Set its exterior planar links and all transverse links to $1$. In the four adjacent transverse slices place a copy of the twelve in-plane edges. For each edge let $b_l=1$ on the boundary and $0$ on a spoke. Set $w=(f_l-b_l)/4$, subtracting the scalar quaternion. Let $n_l$ be the normalized projection of $\mathrm k$ onto $w^\perp$. Take $\mathrm k$ if $w=0$. On both positive translates prescribe $T_l^+=w+\sqrt{1-|w|^2}\,n_l$. On both negative translates use $T_l^-=w-\sqrt{1-|w|^2}\,n_l$. Every other link is 1. These four unit far links add to $4w$. The outward planar staple on a boundary edge supplies the extra 1. Thus this collar realizes the *same* pins and fixed-exterior action.

Here $|w|<1/3$, $|w_{\mathrm k}|<1/100$, and $|w_{\mathrm k}|/|w|\le1/4$ for $w\ne0$. Use $|1-f_l|\ge67/100$ on boundary edges and the displayed component bounds on spokes. Hence $\langle T_l^\pm,\pm\mathrm k\rangle\ge\sqrt{5/6}-1/100>7/8$. Each translated internal face therefore differs from the flat field with all positive links equal to $\pm\mathrm k$ by an angle at most $4\arccos(7/8)<2\pi/3$. Use the bi-invariant angular distance and multiply the four factors. Exterior planar faces at the edge of a square contain at most one assigned link. Its real part is greater than $-1/2$ in a translate, or than $-1/6$ in the central slice.

A transverse face compares parallel links in adjacent slices. The only remaining case compares $U_l^*$ and $T_l^\pm$. By the spherical triangle inequality their dot product is at least $-(21+4\sqrt{15})/40>-37/40$. This is the cosine bound from axis components of magnitudes at most $3/5$ and at least $7/8$, respectively, when the two components oppose. No two displaced slices are nearest neighbours. The bound $-37/40$ leaves $1/40$ above the fine threshold $-19/20$. Set $V_c=W_c$ on the remaining coarse bonds. The four block boundary paths exhaust the coarse paths that use its free links. This proves that even the full physical realization of `WellCert.WELL` can miss both types of mark.

In 5D add two translates in the fifth direction with all twelve positive links equal to $\pm\mathrm k$, respectively. The pins gain zero and the same face bounds hold. For a circle comparison take zero pins, $a=\beta$, all cyclic $V_i=e^{i\pi/4}$, $A_i=B_i=e^{i\pi/16}$ and $S_i=1$. Every internal or mismatch trace is $\cos(\pi/8)$. The eight-spin ring attains $8\cos(\pi/8)$ in one of its two global components (row 1753 and check 1757). The same collar with $w=-b_l/4$ and $n_l=\mathrm i$ gives zero pins and passes the fine test. Choose the other $V_c=W_c$. This unmarked circle well has a barrier of at least $2(\sqrt2-1)\beta$ to the other component. The circle therefore supplies a concrete failure of transferring a small SU(2) escape price to every twin well.

### A hand escape bound for the printed point

**PROVED.** The printed row 1753 well has a path to its certified higher point with loss below $7\beta/80$. This proof uses one common angle for twelve small circles in $S^3$. Only the endpoints and four bilinear energy bounds enter the estimate.

Work in reduced variables $z=(Y_1,\ldots,Y_4,X_1,\ldots,X_4,S_1,\ldots,S_4)$, where $Y_i=S_i\bar A_i$ and $X_i=S_i B_i$. The physical lift is $A_i=\bar Y_iS_i$, $B_i=\bar S_iX_i$. In units $\beta=1$ the action is $Q(z)+\sum_i\langle S_i,f_{S_i}\rangle$, where
$$
 Q(z)=\sum_i \left[
 \langle X_i,Y_{i+1}\rangle+\epsilon_i\langle X_i,Y_i\rangle+
 \langle S_i,Y_i f_{A_i}+X_i\bar f_{B_i}\rangle\right],
 \quad \epsilon=(1,1,1,-1).
$$
Let $u,v$ be the reduced lower and higher points. Put $m=(u+v)/2$ and $d=(u-v)/2$ in every slot. Then $m_j\perp d_j$ and $|m_j|^2+|d_j|^2=1$. Choose $b_j$ orthogonal to both, with $|b_j|=|d_j|$. The path $z_j=m_j+d_j\cos\theta+b_j\sin\theta$, $0\le\theta\le\pi$, is unit and joins the printed points. Put $\Delta=F(v)-F(u)>1/50$ by `WellCert.WELL`. The action is quadratic plus linear in $z$. Its derivative at $\theta=0$ vanishes by the local maximum. Expansion therefore gives
$$
 F(\theta)-F(0)=\tfrac{\Delta}{2}(1-\cos\theta)
 -[Q(d)-Q(b)]\sin^2\theta
 +L\sin\theta(1-\cos\theta).
$$
Reversing every $b_j$ changes the sign of $L$ and preserves $Q(b)$. Choose the sign with $L\ge0$. It suffices to prove $Q(d)-Q(b)<97/1000$.

The following integer vectors specify $b$ and give a short arithmetic certificate. All entries in the three vector columns are in units of $10^{-5}$. $M,D$ are $m,d$ rounded to the nearest such unit. In each row project the vector $w$ onto $\{m,d\}^{\perp}$ and rescale the result to length $|d|$. This defines $b$. Each endpoint coordinate before reduction comes from the seed $(r,\mathbf s)$ by $(r^2-|\mathbf s|^2,2r\mathbf s)/(r^2+|\mathbf s|^2)$. Apply the displayed formulas for $Y,X$ before taking the mean and half-difference. For example, the first scalar coordinates of the reduced endpoints are $6391795/8571849$ and $975517/1115707$. Their mean and half-difference give the first entries $81001$ and $-6434$ in the scaled table. Every entry of $M,D$ has coordinate error at most $1/200000$. [Printed seeds and pins](../lean/well/WellCert.lean#L62)

~~~text
slot        100000 M                        100000 D                        100000 w
Y1      81001  30062  45539  -6025       -6434  18247    339   7112        9554   1744 -17484   5002
Y2      62101  14386  60046  13066       -4924 -13422  17176 -40753      -31749  19799  26267   8386
Y3      15689 -37003  40483  27569       -2670 -27339  22792 -68642      -54635  30280  45361   5126
Y4     -39715 -50985 -15562  26155        1409 -36372  22523 -55361      -41440  19966  52258   7089
X1      67565  33519  59401   2486       -8922  -1026  11717 -23642      -17685  11170  13278  12770
X2      28984 -17508  59865  24368       -4849 -19665  21674 -61609      -51921  30592  31837   5522
X3     -23795 -49641   5926  31030       -2399 -34772  28339 -62878      -47549  32931  50831   6513
X4      71398  38202  35804 -19888       -5083  31686  -9578  25375       22883  -9291 -33820   3420
S1      78288 -30991 -13259  19087        1167  28049  -1451  39751        -190  12614 -45821 -10567
S2      87816  37351  -9007   2014        7797 -18721   2797  19721        6069  -7993  23055 -13258
S3      81457  -8533  43906  -2229       14302  11641 -25262 -19521       -6266 -24419   5543 -26325
S4      81933 -22349  -4585  -8400       -4941  -1250  10485 -50597        2308  -5799  50490  10381
~~~

Here are the projection checks. Dot the four integers in each column pair. In units of $10^{-10}$ the largest absolute entries of $M\cdot w$, $D\cdot w$ and $|D|^2-|w|^2$ are $53116,59550,91575$. For example, their signed values in the first row are $-29244,-520,14118$. Both $|D|^2$ and $|w|^2$ lie between $425/10000$ and $5986/10000$. Rounding gives $1/5<|d|,|w|<4/5$, $|m|>3/5$, $|m\cdot w|,|d\cdot w|<1/70000$ and $\big||w|^2-|d|^2\big|<27/10^6$. The discarded projection $r$ has length below $(5+5/3)/70000=1/10500$. The length change when rescaling is at most
$$
 \frac{27/10^6+(1/10500)^2}{39/100}.
$$
The denominator bounds $|w-r|+|d|$ below. Adding $1/10500$ gives $|b-w|<1/6000$ in every slot.

For the energy check, use the following rounded boundary pins in $A$ order, then $B$ order. Their scale is again $10^{-5}$ and their vector errors are at most $10^{-5}$ by the rational `fieldTable`. The spoke pins occur only in the linear part.

~~~text
 A1  31786   3108  -2380    388        B1 -26897  12589  -1628   1133
 A2  29635   -730   1021   1889        B2 -25953    614  13489   1142
 A3  28252    419   1404   2751        B3 -27312 -11197  -1275    661
 A4  28462   1839  -2336   -965        B4  25551   -467  14722  -1230
~~~

Let $\widetilde Q$ use these pins. For corners 1 through 4, the corresponding terms in $\widetilde Q(D)-\widetilde Q(w)$ are in $(27880,27881),(11854,11855),(14070,14071),(39032,39033)$ times $10^{-6}$. To check the four bounds directly, the ring terms alone lie in $(1762,1763),(721,722),(350,351),(-1195,-1194)$ times $10^{-5}$. For each pin term use $\langle S,Y f_A\rangle=\langle\bar Y S,f_A\rangle$ and $\langle S,X\bar f_B\rangle=\langle\bar S X,f_B\rangle$. These are four-component dot products of the printed integers. At the first corner the ring difference is $176210084/10^{10}$ and the pin difference is $10259868989496/10^{15}$.

The sum of the norms of the bilinear couplings is less than $8+8(33/100)<11$. All vector lengths used in $Q$ here are below $4/5$. Moving each spin by at most $\eta$ costs at most $11(8/5)\eta$, by subtracting one factor at a time. Replacing eight pins in each of two states costs at most $16(4/5)^2/10^5$. Hence
$$
 Q(d)-Q(b)<
 \frac{92840}{10^6}+\frac{88}{5}\left(\frac1{10^5}+\frac1{6000}\right)
      +\frac{16(4/5)^2}{10^5}<\frac{97}{1000}.
$$
Put $c=\cos\theta$. The loss is at most $(97/1000)(1-c^2)-(1-c)/100$. Completing the square bounds it by $87/1000+1/3880<7/80$. This bound holds along the whole path. The data and estimates use rational cross multiplication and the displayed projection argument. No sampled path value enters this proof.

The same argument works for the 5D realization with these pins. On the circle, two linearly independent endpoints span the ambient real plane. There is then no nonzero $b_j$ perpendicular to both. The separate zero-pin circle example above gives a quantitative lower barrier.

### A tighter finite path test

**ARGUED with an exact computation gap.** A path optimized over the four spokes gives a candidate escape bound $3\beta/40$ for the printed point. Its arithmetic has a reproducible exact test below. This tighter bound is a computation gap under the November 20 rule. The Lean executable was unavailable here. The row 1753 string-method value is GUESSED. In the separate hand family of check 1757 the eight boundary pins have size $r\beta$. Taking $r<1/160$ in its existence range makes the hand bound of row 1794, Theorem B, less than $\beta/10$. The reported second endpoint `adv3.json` at $a=61\beta/100$ has a hash and a coarse center value in row 1753 §5.3. Its quaternion inputs are absent from the pinned report and the file inventory. Its reported barrier $0.046\beta$ remains GUESSED.

Here is the path and its check for the printed point. Use row 1753's $Y_i=S_i\overline{A_i}$ and $X_i=S_i B_i$. At fixed $(Y,X)$ the four spoke fields and the energy after maximizing the spoke terms are
$$
 H_i=f_{S_i}+Y_i f_{A_i}+X_i\bar f_{B_i},\qquad
 G=\sum_i\big[\langle X_i,Y_{i+1}\rangle+
         \epsilon_i\langle X_i,Y_i\rangle+|H_i|\big],
 \quad\epsilon=(1,1,1,-1).
$$
Set $S_i=H_i/|H_i|$ along the path. This equals the starting spoke at a strict maximum. At the other end the optimization gives at least the height of the certified higher point. Join each of the eight reduced spins $u$ to its corresponding $v$ by the rational unit path
$$
 z=\frac{\operatorname{Im}(\bar u v)}{1+t(\bar u v)},\qquad
 Q(s)=u\,\frac{1-s^2|z|^2+2s z}{1+s^2|z|^2},\qquad 0\le s\le1.
$$
Here $t(g)$ is the half-trace. Along this arc $|Q'|\le2|z|$ and $|Q''|\le4|z|^2$, by differentiating its angle $2\arctan(s|z|)$. The following are rational enclosures from `python3 -I` with `Fraction`. Input is exactly `criticalSeed`, `higherSeed`, `strength`, `interaction` and `staple` in `lean/well/WellCert.lean`. Use the scalar-first quaternion convention in that file.

| Finite quantity | Interval |
|---|---|
| $\max \lvert z\rvert^2$, eight spins | $(1491134,1491135)/10^6$ |
| Maximum boundary pin length | $(3202813,3202814)/10^7$ |
| $\min_{i,j}\lvert H_i(j/256)\rvert$ | $(219790914,219790917)/10^9$ |
| $\min_j [G(j/256)-F(U^*)]$ | $(-74012286,-74012283)/10^9$ |

For a squared norm $p/q$ compute $b=\lfloor\sqrt{\lfloor10^{20}p/q\rfloor}\rfloor$ by integer square root. Use $[b,b+1]/10^{10}$. Evaluate the eight signed inner products exactly at $j=0,\ldots,256$. Sum the four lower norm endpoints and subtract the exact original action. The least lower endpoint occurs at $j=97$. Four upper endpoints add at most $4/10^{10}$. The least individual norm lower endpoint occurs at $j=81$. This specifies 1,028 nonnegative norm tests and the 257 energy comparisons. Seeds map to the unit quaternion $w^2/(w\cdot w)$. To rebuild each pin, polarize the eight-word interaction in its link slot and subtract the result from $\mathrm{strength}_l U_l^*$.

**PROVED implication from these finite comparisons.** The spin speeds are below $5/2$ and their accelerations below $25/4$. Each $|H_i'|\le5/3$, so its norm stays above $1/5$ between grid points. The ring part has second derivative bounded in absolute value by 200. Each norm has second derivative at most $25/6+(5/3)^2/(1/5)$. Hence $G''<273$. The linear interpolant on a mesh interval can lie at most $273/(8\cdot256^2)$ above $G$. This follows by subtracting a quadratic of second derivative 273 and using concavity. The loss on this particular path is between $74012/10^6$ and $74534/10^6$, below $3/40$. The physical lift is $A_i=\bar Y_i S_i,\ B_i=\bar S_i X_i$. A direct interpolation of the twelve original links loses more than $\beta/4$ at its midpoint. Spoke optimization matters here.

The same path works for a 5D realization with the identical twelve-link action. The spoke formula works over complex numbers for U(1), with circle-valued inputs. The printed quaternions use noncommuting axes. The circle comparison uses its own initial data. The two distinct zero-pin circle maxima in the cited twin have the lower barrier stated above.

### If the coarse center itself must be caught

**PROVED for a third, explicitly distinct mark.** There is a way to cover *both* reported row 1753 backgrounds without a barrier computation. Add the event $t(V_P)\le-1+\delta_V(a)$ for a coarse plaquette based in the cell, with $\delta_V(a)=10^{-60}e^{-2a}$. This choice is deliberately small. It catches the exact center and a positive neighbourhood for each finite $a$. It tests the product of four coarse links.

To prove the coarse-cell estimate, take coarse sides at least four and select one witness per marked cell as in (6). Condition on $U$ and on the selected bond-cap events. Distinct coarse links remain independent. At the base of a chosen coarse face there was no bond witness, so either positive lower edge there still has its original conditional Haar density at most $D_G(a)\le e^a$. Greedily choose one such edge and discard all remaining coarse faces that use it. At most $d$ faces are discarded at this choice. Their bases must be the one chosen base or one of $d-1$ backward neighbours, and there is at most one chosen face per base. The chosen edge occurs in no later retained test. With $m_V$ coarse-face witnesses, at least $m_V/d$ cap factors survive. This works for arbitrary $U$ and preserves the separate factor $q_G^{|J|}$ from the kernel witnesses.

For all groups here $h_G(\delta_V)\le\sqrt{\delta_V}$, by (2) or the circle bound. Hence $D_G(a)h_G(\delta_V)\le10^{-30}$. The extra term in $x$ is at most $\binom d2 e^{1/10}10^{-30/d}$. It is less than $10^{-6}$ in 4D and $1/80000$ in 5D. Both fit the stated face and, where given, corner margins. Thus every certified exact center in rows 1753 and 1783 and every planar example of row 1804 is covered by this three-observable test. For the positive-trace chimney all coarse links also equal 1, and the escape path is (7). The probabilistic argument also applies to the circle and 5D. It assigns no radius to the persistence of a second well under perturbation.

## What the barrier can pay

**PROVED, a local gap comparison that spends the barrier.** Consider either unmarked, fully specified 4D SU(2) well above. Let $A,B$ be the translates, at the two ends of its escape path, of the same open product of twelve angular balls of radius $\rho=10^{-5}$. For its fixed exterior let $\mu=Z^{-1}e^{\beta F}dg$, with product Haar $dg$. Use the product unit-sphere Dirichlet form $\mathcal E(f)=\int|\nabla f|^2d\mu$. Define $\operatorname{cap}(A,B)$ as the infimum of $\mathcal E(f)$ for smooth $f=1$ on $A$, $f=0$ on $B$. Then
$$
 \frac{\operatorname{cap}(A,B)}{\mu(A)}
 \ \ge\ \frac{e^{-\beta/10}}{256}\ >\ \frac1{576},
 \qquad 2\le\beta\le8. \tag{8}
$$

Here is the transport estimate behind (8). Suppose a path from the lower point to the higher has length $\ell$, and $F\ge F_0-h$ along it. Suppose moving each link by angle at most $\rho$ changes $F$ by at most $K\rho$. Write $\gamma(s)$ for the unit-speed path and $D$ for the product ball at the identity. For each $g\in D$ translate the whole path on the left, slot by slot. This preserves its speed and puts its ends in $A,B$. For arbitrary smooth $f$, Cauchy–Schwarz gives
$$
 [f(g\gamma(\ell))-f(g\gamma(0))]^2
 \le\ell\int_0^\ell |\nabla f(g\gamma(s))|^2\,ds .
$$
Integrate in $g$. Haar invariance bounds the integral in $g$ on the right by $Z e^{-\beta(F_0-h-K\rho)}\mathcal E(f)$ at each $s$. Use Jensen on the left and use $\mu(A)\le |D|e^{\beta(F_0+K\rho)}/Z$, where $|D|$ is Haar volume. For the uniform Haar averages on the two endpoint balls this proves
$$
 \mu(A)(\bar f_B-\bar f_A)^2\le
       \ell^2 e^{\beta(h+2K\rho)}\mathcal E(f).
$$
Thus the cost of the small ball cancels in the comparison with its mass. Taking endpoint values 1 and 0 gives (8).

For row 1753 each reduced spin in the small-circle path has angular speed $|d_j|<4/5$. Each physical boundary link has speed at most $8/5$, by the lift. The product path therefore has length at most $24\pi/5<16$. Moving every link by angle $\rho$ changes the four internal and four kernel words by at most $(16+8)\rho$ in total. Adding the twelve pins costs less than $4\rho$. For the positive-trace chimney, the varying angles are $2\arctan(t/\sqrt3)$ and $2\arctan(t/\sqrt{18})$, four of each. Its speed is at most $\sqrt{56}/3<5/2$, so its length is below $3/2$. The internal words have 28 variable occurrences and each of twelve pins has norm at most 4. The two extra staples in a 5D lift increase this last norm by at most 2. Hence $K=100$ and $\ell=16$ bound all these cases. Use $h=19/200$ in 4D and $h=97/1000$ for the stated 5D lifts. In both cases $h+2K\rho<1/10$. The endpoint gains exceed $2K\rho$, so the two balls are disjoint. The exponential bound in (8) uses $e^{4/5}<9/4$, from the first five terms and a geometric bound on the remaining tail.

For the positive-trace U(1) chimney the two angle segments above give length less than $3\pi/2<5$ and $h<7/10$. The same proof gives $\operatorname{cap}(A,B)/\mu(A)>e^{-71\beta/100}/25$. The two zero-pin circle components have the earlier lower barrier. The comparison concerns the starting ball and the specified destination. Extending it to the conditional variance of a whole basin or to the fluctuation law of all blocks requires additional estimates.

**Nearby certified exteriors.** The same local comparison holds in a sufficiently small open neighbourhood of each printed unmarked example. To see the margin, allow a perturbation $\widetilde F$ of size less than $1/5000$ in sup norm, after subtracting a constant. By the nondegenerate Hessian the continued lower point lies in the old strict-maximum neighbourhood, at distance less than $10^{-4}$ per link after shrinking the neighbourhood. Join it to the old lower point by shortest arcs. The old action on this connector is at least $F_0-100/10000$. The perturbed starting action is at most $F_0+1/5000$. Along the joined path the new loss is therefore at most $\max(h,1/100)+2/5000$. The old higher endpoint still wins. The connector adds at most $\sqrt{12}/10000$ to the length. The explicit length bounds above leave it below 16. The pin strengths vary continuously and have slack in $K=100$, also in the positive 5D lifts. The exponent in (8) stays below $\beta/10$. This proves persistence on a neighbourhood of each specified input. The same continuity argument preserves each strict fine or kernel mark in the other two constructions. On the circle it preserves the stated two-ball comparison with the circle price.

**PROVED for the named gap test.** The chimney path (7) gives $e^{-(19/200)\beta}>9/20$ for $2\le\beta\le8$, since $e^{19/25}<20/9$ (bound the exponential series tail after degree four by a geometric series). Equation (8) controls transport between two balls of positive measure. The couplings to other blocks still enter (G-k).

Use the product metric of unit group spheres and the unscaled mixed Hessian in row 1751 §3.3. Suppose the cover uses the row 1753 planar block or the row 1783 chimney as a block $B$ and covers the fine links outside it. On a sufficiently large torus one can realize zero exterior staple sums on $B$. Use W1 in row 1753 or CHIM-DISJOINT with $d\ge4$ in row 1783. All fine laws in the test include the bare Wilson action.

- At that exterior a midpoint gauge rotation in the planar block preserves every internal face and every path product. In the chimney a gauge rotation at a middle vertex preserves the internal action and no coarse path meets a varied link. The outer linear terms vanish. An incident link therefore has Haar marginal. Use its scalar coordinate as a Rayleigh test. On $S^3$ its variance is $1/4$ and its mean squared gradient is $3/4$. Any lower gap $p_B$ uniform over exteriors is at most 3.
- Fix one free in-plane link $e$ in the planar block. Its four parallel translates by $\pm e_3,\pm e_4$ are outside the block. In the chimney choose the bottom vertical at corner $(1,1)$. Use its two translates in $\pm e_4$ and its two outward translates in $-e_1,-e_2$. In 5D use the additional pair $\pm e_5$ in both constructions. All $m=2(d-2)$ translated links are distinct on a sufficiently large torus.
- Assign each such exterior link to one covering block $B'\ne B$. At the flat field exactly one Wilson plaquette reads $e$ and any one of its parallel translates. Their mixed entry in a common unit imaginary tangent has absolute value $\beta$, from $\cos(s-t)$. A straight kernel path cannot contain both. If $j$ translates are assigned to one $B'$, the mixed-Hessian row for $e$ on these $j$ orthonormal columns has norm $\sqrt j\,\beta$. The operator norm is at least the row norm. Summing over the chosen blocks gives $\sum q_{BB'}\ge\sqrt m\,\beta$. This proof permits overlapping covers. The Rayleigh test and the derivative test may use different exteriors because (G-k) takes uniform constants.
- In 4D, $p_B-\sum_{B'\ne B}q_{BB'}e^{\kappa_f d(B,B')}\le3-2\beta\le-1$ throughout $[2,8]$. On the circle the Rayleigh quotient is 1, giving $1-2\beta$. In 5D SU(2) the bound is $3-\sqrt6\,\beta$. A different cover, an integrated gap estimate, or a criterion that keeps the dependence on the exterior could give a different result.

The suprema of the functions $K_\Gamma(V)$ in (6.4) and the signed period response require estimates beyond these joint probabilities.

**Arithmetic checks.** Isolated Python with exact fractions reproduced all eight coarse-cell bounds. A direct product of the original chimney quaternions checked (7). A separate implementation used the certified pin table and the two seed tables to check the twelve small circles and all four energy inequalities. These checks support the written arguments. Only the optional $3\beta/40$ estimate depends on the outstanding finite Lean check.

## Ladder update

- **SW-c, PROVED for one bare Wilson step.** At $L_c=2,4$, the mixed fine activity is at most $1/19$ for every volume and $2\le\beta\le8$. Use $\kappa_{\rm bad}=1/10$, $\delta_0=1/20$, and $\delta_k=1/32$ below $a=2$ or $4/25$ from $a=2$. The face-neighbour coarse sum is at most $10/81$. Its full-window fine widths are $3/250$ for side two and $1/500$ for side four. The table following (6) reaches a width of $1/20$ from $\beta=53/10$ at side four, or from $\beta=5$ for $a\ge5$. The fixed width $1/20$ at side four and $\beta=2$ remains undecided. A fixed bond width $4/25$ at every $a$ fails even the singleton test.
- **SW-e, PROVED for the fully specified SU(2) wells.** Row 1783 has a marked fine face. Row 1804's planar wells have marked kernel bonds. The printed row 1753 well can miss both marks, and the positive-trace row 1804 chimney does miss both. Their respective escape losses are below $7\beta/80$ and $19\beta/200$. Equation (8) absorbs both losses in a local Dirichlet comparison with a constant greater than $1/576$. The raw mixed-Hessian criterion (G-k) still fails for covers using either of those twelve-link blocks throughout $[2,8]$, with margin at most $3-2\beta$. The separate hash-only row 1753 endpoint has a reported coarse center and an unverified escape price. The optional third mark covers its reported geometry at the coarse-cell level.
- **Twins and scope.** The probability sums also converge for 4D compact U(1) and 5D SU(2) at the displayed widths. An unmarked zero-pin circle well has a transfer barrier of at least $2(\sqrt2-1)\beta$. In 5D the listed SU(2) escape paths and local comparison survive. The calibrated signed response in crux card §3, absolute activities in the supremum norm, subsequent blocked actions and a global fluctuation gap remain open. This row is research text. No audit status changes.

RESULT: PROVED mixed fine and coarse probability bounds below 1/8 on [2,8], with explicit strength-dependent widths. Every fully specified SU(2) well listed is marked or has the local capacity bound (8). Global gap absorption and the hash-only endpoint remain open.
