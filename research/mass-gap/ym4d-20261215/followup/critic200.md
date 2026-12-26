# CR200. A two-size Wilson comparison controls predictions after selection

26 December 2026 UTC. Working deduction on pure isotropic four-dimensional SU(2), action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$ with probability Haar. The comparison below replaces the three selected exterior estimates of [round 199 (3)](sources199.md) by one pressure hypothesis on the same sequence. It also tests static states. At the same admissible $D$ this vanishing condition costs an extra factor $H/m$ compared with the spatial pressure test for unselected differences in [TS196 (1)](stack196.md).

## 1. Two compact spatial sizes

Use even $H,s,D$, $8\le D\le H$, $s\ge 2H$. Write $Z$ for the **unnormalized** periodic integral and $p$ for its log per site. Define
$$
 \begin{split}
 X_D&=\log Z(H,D,D,D)-\tfrac18\log Z(H,2D,2D,2D),\\
 \Delta&=p(H,D,D,D)-p(H,s,s,s),\qquad A=HD^3\Delta,\quad R=Hs^3\Delta .
 \end{split}
$$
Then
$$
                        0\le X_D\le A\le8X_D.                       \tag{1}
$$
Indeed the positive transfers with both half weights and intervening links integrated give increasing convex pressure in each reciprocal length by trace Hölder. Express $1/(2D)$ between $1/D$ and $1/s$. The weight on $1/s$ is at least $1/2$. Interpolate three times, bounding every corner other than the all-long corner by the all-short pressure. The factor eight allows the comparison with the large spatial box without changing $H$.

Use $G_D$ for log heat at axial length $D$ with the transfer divided by its own Perron value at the actual transverse sizes. For the triples $(s,s,s)$ and $(H,D^k,s^{2-k})$, $k=0,1,2$, where superscripts denote repeated sides, we use $G_D\le 2D V_\perp\Delta$ as in [TS196 (4)](stack196.md), with $V_\perp$ the transverse volume. For the first triple impose $2D\le H$ when invoking this bound. For the others the long length $s$ is at least $2D$. The secant from the long length to $D$ bounds the drop from $D$ to infinity. All pressure differences here retain the same bare coupling.

## 2. Entropy of a whole selected list

On the ordinary $(H,s,s,s)$ law $P$, put one finite-valued invariant reading at each of $n=M^3$ spatial centers of pitch $2D$, $M=\lfloor s/(2D)\rfloor$. Each reading fits strictly inside a spatial box of side $D/2$. Time may wrap. Allow independent private coins and different readings. Write $S$ for the whole record and $\nu_i$ for each single reading's law on $(H,D,D,D)$. Let $Q$ have divergence at most $h$ against $P$, also allowing comparison of the record laws alone. Then
$$
 D_{\rm KL}(Q_S\Vert\textstyle\prod_i\nu_i)\le15h+17R.              \tag{2}
$$
If an additional row record $C$ and all readings fit two temporal groups with both intervening gaps at least $D$, and the ordinary joint law is used for comparison with entropy at most $h$, add $I_Q(C;S)$ on the left and use $16h+21R$ on the right. The rows of $C$ need no mutual separation. No translation symmetry of $Q$ is required.

**Derivation.** Group by the first $k$ spatial coordinates of the grid. For each group $u$ compare its record under $Q$ with its law under $P_k$ on $(H,D^k,s^{3-k})$, using local translated coordinates on the shortened axes. Let $L_k$ sum these divergences, $p_k$ the corresponding pressure. Then $L_0\le h$ and
$$
 L_{k+1}\le 2L_k+2Hs^3(p_{k+1}-p_k),\qquad 0\le k<3 .
$$
Here is the marginal step of [TV195 (2)](thermal195.md) on one axis, with arbitrary separated placements. For a parent take bounded log weights $b_c$ of its respective child records and insert $\exp(b_c/2)$ inside disjoint slabs of width $D/2$. A Hilbert–Schmidt square is the ordinary integral at shortened length $D$ with the slab and its reflected copy. Cauchy bounds that integral by $Z_{k+1}E_{P_{k+1}}e^{b_c}$, with $Z_{k+1}$ the corresponding partition integral. Private draws are integrated in the slab, separately on reflection. A blank of length $e>0$ uses Schatten exponent $\max(1,D/e)$ and costs at most $Z_{k+1}^{e/D}$ by eigenvalue monotonicity of the sequence norms. The reciprocal exponents sum to at least one, so trace Hölder gives
$$
 2\log E_{P_k}e^{\sum_c b_c/2}
 \le 2HD^k s^{3-k}(p_{k+1}-p_k)+\sum_c\log E_{P_{k+1}}e^{b_c}.
$$
Apply entropy duality for the parent and optimize each $b_c$ separately. Sum over $M^k$ parents and use $MD\le s$.

This marginal step alone misses dependencies. For each parent on $P_k$ the gaps on the next axis are at least $D$. As in [SG194 §2](sg194.md), each gap kernel in stationary coordinates is bounded by the product of square roots of the two diagonal $D$-step kernels. Each marked slab summed over all outcomes then has mass at most $e^{G_D}$ by contraction. The circle denominator is at least one. This bounds the parent law by a product of child laws times $e^{MG_D}$, using the normalized slab factors for that product. Thus the sum over parents of the divergences under $Q$ against the products of their **own** child marginals is at most
$$
 L_k+ M^{k+1}G_D(H,D^k,s^{2-k})\le L_k+R .
$$
The chain rule over the three levels adds these costs to $L_3$. Since $\sum_{k=0}^3 L_k\le15h+14R$, this proves (2). The same two-group domination in time gives $I_Q(C;S)\le h+2G_D(s,s,s)\le h+4R$. The gap assumption ensures $2D\le H$ here. Full-row pins are permitted by the positive integrated kernel.

## 3. What the bias costs

Take the arms, posterior draw, reference and common flag of [round 199 §§1–2](sources199.md), with $H=2j=2(r+t)$. Let $F=(J-E_P J)/2$ for any real bounded invariant word $|J|\le1$ ending at $r$. The centered word and the pair $T_i=F_iF'_i$ fit the spatial boxes above. Require both gaps between the word layer and the complementary group containing $X,V_0,W$ to be at least $D$ on the ordinary field with the row at $r+b$ used for $W$. For example $a\ge D+\operatorname{width}(J)$ and $b\ge D$ suffice. Use actual separate draws on the two arms, no shared sample.

Write $Q$ for conditioning the augmented law on both flags, $h=\log(1/q_l)\le2\log(1/p_G)$ with $p_G$ the single flag probability. Then for the private signs $S_i$ of means $F_i$ and the selected fair signs $A_i$ of round 199,
$$
 B_F(l)\le E_Q n^{-1}\sum_i A_i A_i'+60\sqrt{(h+R)/n}.              \tag{3}
$$
In fact $(C,S)$ has the ordinary joint law before selection by bridge disintegration. Its selected entropy against this law is at most $h$. Put $m_i=E_{\nu_i}S_i$. By (2) with pins and binary Pinsker in the chosen order, the $Q$ predictors from $(C,S_{<i})$ differ from $m_i$ in mean absolute value averaged over $i$ by at most $\sqrt{2(16h+21R)/n}$. Their change to the predictors computed under the first flag alone costs at most $\sqrt{2h/n}$ by the same chain rule comparing the two selections. By the $L_3$ estimate under $P$, the average $|m_i|$ is at most $4\sqrt{R/n}$ since the original means vanish. Use these bounds also on the reflected side. The second sign channel changes a conditional mean by at most twice its predictor magnitude. The coins remain fresh under selection. Finally apply just $L_3$ to auxiliary signs of means $T_i$ under $Q$ and under $P$. The change in the average expected product costs at most $4(\sqrt{(h+R)/n}+\sqrt{R/n})$. Summing gives (3). A separate filling for each shifted list, or treating the actual opposite row as a new draw, would not justify this argument.

On a common sequence $m,L=s/m\to\infty$, $j/m\sim C_*\log L$, $r/j\to\xi\in(0,1)$ require $D/m\to\infty$, the stated margins and $X_D=o(1)$. Then $n=L^{3+o(1)}$ and $R/n\le64 A=o(1)$. Either of the following suffices.

* Use [round 199 (4)](sources199.md), namely cost at order $d/(d-1)$ at most $B$ on the flag, $1+B+d\log(1/p_G)\le L^{\delta+o(1)}$, integer $d\ge2$, $0\le\delta<3$. Its interpolation (2) with (3) gives $\limsup B_F(\lfloor mv\rfloor)\le e^{-\gamma v}$ for each $v>0$, $\gamma=(3-\delta)/(2(1-\xi)C_*)$.
* Or use the mean $\mathcal R_{a,b}\le L^{\delta+o(1)}$ of [RD199 (4)](redraw199.md). Its single-layer squared prediction loss tends to zero by (2) with $Q=P$, the $L_3$ mean bound and boundedness. Thus RD199 (2) gives the same conclusion directly. In particular if $X_D\le L^{-\eta+o(1)}$ for $0<\eta\le3$, the latter heat hypothesis follows at $\delta=3-\eta$ since $\mathcal R_{a,b}\le G_{2t}-G_H\le G_D(s,s,s)\le 2Ds^3\Delta$ by [RR197 (1)](ratio197.md) and the margins.

Assume a nontrivial common reconstruction with a normalized constant vacuum, one-point and reflected positive-time Gram matching for the undifferenced words, and totality of their vectors or positive translates. The centered returns have a positive Laplace measure. Sending $v$ to infinity last excludes $[0,\gamma)$ **on the centered vectors**, since any nonzero mass below $\gamma$ gives a slower decay. Totality gives vacuum simplicity and the spectral exclusion on the full complement, hence contraction by $e^{-\gamma u}$ at every increment $u>0$ after any wait. A separate conserved bit would pass a difference test. In a direct sum of two identical thermal blocks its contribution to $X_D$ is $(7/8)\log2$, so it fails this test. No assumption about the size of individual nonzero overlaps enters.

## 4. Actual Wilson obstructions and decision

At every $\beta\ge1$,
$$
                       X_D\ge c H D^2 e^{-D_* D}                   \tag{4}
$$
given [HF147i (1)–(7)](half147i.md). Indeed the first spatial doubling alone costs $G_D-\tfrac12G_{2D}$ on transverse sides $(H,D,D)$. This dominates $G_D+G_{3D}-2G_{2D}$ by nonnegativity and monotonicity. Apply the half-step proof with $2a=D,n=2D$. The only cubic count there becomes $HD^2/4$ edge-disjoint plaquettes using even bases on both $D$ axes. The four-edge convolution estimate and one-link tilt of at most $6\beta$ are unchanged, translations still identify their returns and the paired spectral formula uses just this one rectangular transfer. Thus $D=o(\log H)$ cannot give the vanishing comparison even at logarithmic running. The power-rate version forces $D\ge (\eta-o(1))\log L/D_*$ in lattice units. This does not decide comparable physical pins.

On [CP197 §1](pressure197.md)'s Wilson control with $J_0=\log\beta$, $H\le mJ_0^b$, $D/m\to\infty$, $D\le H$, using its chart and determinant hypotheses,
$$
 X_D=\tfrac{45Z_{\rm lat}}{16\pi^2}\,H/D+
            \tfrac{21}{16}J_0+o(H/D+J_0),
 \qquad Z_{\rm lat}=\sum_{z\in\mathbb Z^3\setminus0}|z|^{-4}.
$$
Indeed at side $d=D,2D$ subtract the same bulk term per site before taking the difference. CP197 §§1–2 give the remainder $3Z_{\rm lat}H/(\pi^2 d)+3J_0/2+O(H/d^2+\log J_0)$ since $H/d\ge1/2$ still bounds the nonzero thermal sum and the aspect is at most a log power. In particular the weaker TS196 test can pass while this one fails.

**Source and choice.** Yannic Steenbeck, [Proposition 1.9 and its proof, pp. 8–9](https://arxiv.org/pdf/2603.25479#page=8), uses “MGF bounds imply distance in specific relative entropy” for stationary point processes. Here the separation argument is finite and uses different log weights at every placement, followed by a distinct joint comparison for adaptive prefixes. No point-process inequality is imported. Searches for Wilson rare entropy and Wilson tilted pressure returned no corresponding main code or open PR. [Finite diagnostics](critic200.py) test the two entropy steps and hidden-state failures.

Test the ratio first at the largest $D$ permitted by the pin margins. If its lower limit is positive for every admissible choice, retain the weaker unselected differences and a separate vacuum argument. Neither a vanishing ratio at an interacting scale, the needed information saving nor a total interacting match is supplied. No independent or formal verification.
