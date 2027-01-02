# Repo search

**CITED.** The target-specific prior note is absent at the lane pin `deb839168`. The lead's five-ref search found two close predecessors. I checked PR 10114's `ym4d-proof/ROUGH.md` 406–414 and `RD4.md` 448–460, 687–694. Their soft-kernel expansion assumes that the joint reference factors across separate components. PR 10141's `research/ym4d/library/in1.md` 171–195 requires a common envelope for a different history map. Main's copy at 373–387 bounds cumulative drift on a formed weak segment. I also searched the YM source paths on main and PRs 10114, 10133, 10134 and 10141 for the S2, SHEET and integrated-bad-plaquette labels. Their checked tips were respectively `8b11ae2bb9`, `f76f6c649c`, `89faef229f`, `1e70c7211a`, `a2f6a430e2`. That search found no additional supplier. Registry R10 concerns a posterior score covariance and R12 concerns the whole carry. Row 1808 owns the mixed face/bond sheet estimate under the joint law. Row 1810 concerns the relative sector weights at a fixed outgoing field and the product that would reconstruct the marginal. [Lead search, §§8–9](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md)

**CITED.** Fable's SHEET bounds the weighted sum of prescribed fine-face probabilities by $1/19$ at width $1/20$ for bare 4D $SU(2)$ Wilson on even tori. Check 1806 also allows $3/50$. Both sources leave the sup norm of local gas activities open. Neon's four tests give an interior chimney, a classical head mismatch, failure at stiffness $\alpha_0\le3/20$, and an unbounded real spike under a regular-tube bound alone. The new work starts with their four repairs. [SHEET, §6](gap-su2-sheets-fable.md) · [Check 1806](gap-su2-sheets-fable-check-astra62.md) · [Neon's kill tests and repairs](gap-o1step-neon.md) · [Check 1786](gap-o1step-neon-check-opus.md)

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, start their polymer theorem with a product of compatible activities. They specify what the field application must first supply. Their C3 requires the external supremum inside the mass estimate. C4 requires return of the whole presentation. CA-I's summation lemma assumes localization and its first-step bound. These are different from a one-step order-one estimate at a fixed real coarse field. [Outline 1159–1174](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L1159-L1174) · [Outline 1357–1373](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L1357-L1373) · [C3–C4](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L4063-L4084) · [CA-I 22393–22421](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L22393-L22421)

## Work plan

1. Check rung S2, the registry, the repo search and the indexed sources. Record which estimates already exist.
2. Define the repaired class and its exact marginal. Track the constants, the kernel and the bad set through the block.
3. Prove the bad-polymer estimate, or identify a precise obstruction with a test that detects it. Give its U(1) and five-dimensional readings.
4. Test a specified coupling readout against the bare coefficient and the flow Jacobian. Record what advances on the ladder.

## The repaired class and what closure must preserve

**ARGUED (choice of class).** Work on tori of side $4M'$ and $M'$, with product probability Haar at both levels. Use the straight four-link path product $W_c$ and $c(g)=\tfrac12\operatorname{Tr}g$ for $SU(2)$. On the circle use $c(e^{it})=\cos t$. Fix $\alpha_0=256,\ \kappa=\sigma=\kappa_{\rm bad}=1/10,\ \rho_{\rm cl}=\rho_{\rm q}=1,\ B=160,\ M'_0=4$. Take a kernel-bond width $\delta_b=1/6$. Test the published face width $\delta_p=1/20$ and the thinner $\delta_p=2^{-1200}$. All choices precede $M'$ and $K$. The large pin permits a broad bond mark even at a fixed real coarse field.

Use a sequence of classical heads. At entry $H_0(U)=\sum_p(1-c(U_p))$. Define $H_{j+1}(V)$ as the minimum over all fine fields of $H_j(U)+\alpha_0\sum_c[1-c(V_c^{-1}W_c(U))]$. Compactness gives a continuous real minimum. At the identity its value is zero. This definition specifies the full classical block, including its momentum dependence. Regularity of any branch used for an analytic return is a separate condition. A candidate $B_{\rm rep}(y)$ has regular log weight

$$
 A(U)=a-4yH_j(U)+y\sum_X C_X(U)+\sum_X R_X(U).
$$

Here $a$ keeps the field-independent mass. The real interactions on connected link sets have the gauge, centre and lattice symmetries of the total action (individual translates form symmetric families). For each family $D=C,R$ require

$$
 \sup_e\sum_{X\ni e}e^{\kappa |X|}
 \max\{\sup_{G^X}|D_X|,\ \sup_{\mathcal T^{\rm reg}_{\sigma/4}(X;\delta_p)}|D_X|\}\le1 .
$$

Each term depends only on its stated links and extends holomorphically on row 1781's regular tube. The real supremum covers every cap. For the full real log weight $\Phi$, require a positive density, $b(\Phi)\le B$ as defined in (1), and $Y_\Phi(0^+)=y$ for the family on growing tori, with $Y$ as in (6). The probability bounds below hold at each finite volume without this last condition. Bare Wilson belongs with $j=0,C=R=0$ and the empty gas. The analytic bounds on $C,R$ leave the full classical mismatch in the head. [Row 1781, §6.2](gap-purity-direction-neon.md) · [Four repairs and L4-TREE](gap-o1step-neon.md)

Assign each fine plaquette to the cell of its base point and each positive kernel bond to its initial coarse site. Mark the cell if some assigned $p$ has $c(U_p)\le-1+\delta_p$, or some assigned bond $c$ has $c(V_c^{-1}W_c)\le-1+\delta_b$. Let $D(U,V)$ be the set of marked cells. Corners count as contacts. A term may read the one-cell neighbourhood of its support.

**CITED.** The bond width catches the printed planar well, where $c(V_c^{-1}W_c)\le-0.843<-5/6$. The original chimney of row 1783 has a marked fine face. Row 1804's *different*, length-four chimney has all fine traces positive and $W_c=V_c=1$ on every coarse path. It is a second well inside the regular side for both width choices. Check 1807 bounds the barriers in its planar and chimney examples by $0.00019\beta$ and $0.097\beta$, respectively. A small barrier leaves the weight of the exterior to be estimated. The circle and 5D examples in that check give the corresponding warnings. Check 1785 restricts HOL-E's spike exclusion to a single plaquette variable. [Check 1807](gap-su2-necessity-astra62-check-opus.md) · [Row 1804](gap-su2-necessity-astra62.md) · [Check 1785, Part B](gap-purity-directions-check-opus.md)

For a test of the bad part, fix the outgoing real field $V$. Write $Z_S(V)$ for the integral of $e^\Phi k_s$ with $D(U,V)=S$. A presentation that carries the actual integrated sectors has the finite polynomial identity

$$
 \sum_S Z_S(V)t^S=e^{A'(V)}
       \sum_{\mathcal C\ {\rm compatible}}\prod_{\Gamma\in\mathcal C}
                  K'_\Gamma(V)t^\Gamma,\qquad
 t^S=\prod_{x\in S}t_x.                                             \tag{P}
$$

The clusters in (P) are nonempty connected sets of marked cells. Take disjoint supports for compatibility, as in (6.4). The argument also works if touching clusters are incompatible. Each $K'_\Gamma$ reads at most its one-cell neighbourhood. Require $\sup_x\sum_{\Gamma\ni x}e^{\kappa_{\rm bad}|\Gamma|}\sup_V|K'_\Gamma(V)|\le1/8$. Use this format for an incoming gas. The actual incoming log weight is $A+\log\sum_{\mathcal C}\prod_{\Gamma\in\mathcal C}K_\Gamma$, with a positive sum. An entry action uses just the empty family. At the output $e^{A'}=Z_\varnothing$ is fixed by the empty coefficient. Setting all $t_x=1$ gives the single density identity of (6.4). Keeping $t_x$ records which part came from each integrated sector. All definitions also apply to the circle and in five dimensions.

## One real estimate that returns

**PROVED.** Use $k_s(V\mid U)=\prod_c[e^{s c(V_c^{-1}W_c)}/z(s)]$, where $s=4\alpha_0 y$ and $z(s)=\int_G e^{s c(g)}dg$. For a real log density $F$, let $b(F)$ be the supremum of its absolute change when one link alone is varied. Write $T_s F=\log\int e^F k_s\,dU$. Then

$$
                  b(T_s F)\le \min\{b(F),\,2s\}.                 \tag{1}
$$

The second bound follows by comparison of integrands. For the first, change $V_c$ to $D V_c$. Left multiply the first fine link on its straight path by $D$. This change preserves Haar and every kernel factor. Distinct positive coarse paths share no fine link. Only $F$ changes, by at most $b(F)$. Integrate in both directions. This also proves (1) for an input that already contains integrated defects. Bare Wilson at $4y\le8$ has $b(F)\le 2(2d-2)8$, since only $2d-2$ faces touch a link. The bound is 96 in four dimensions and 128 in five. The circle uses $c(e^{it})=\cos t$ throughout. Thus the same real bound returns at every allowed step in both twins. It controls a conditional density at a single free link. It does not assert decay of correlations.

## Integrated weights relative to the empty sector

**CITED and applied.** Let $A_P$ mean that every face in a prescribed fine set $P$ is marked. Let $\mu'$ be the normalized outgoing law and put $a_P(V)=\Pr_\Phi(A_P\mid V)$. Integrating the nonnegative numerator against Haar and using $\int k_s\,dV=1$ gives $\|a_P\|_{L^1(\mu')}=\Pr_\Phi(A_P)$. For bare 4D $SU(2)$ this carries the SHEET sum, with its bound $1/19$ and width $1/20$, exactly into an outgoing $L^1$ estimate. The identity holds for the circle and in five dimensions with their own input bounds. Check 1806 shows why the numerical entropy tests have different widths in those models. A supremum over the fixed real field and division by the empty-sector weight are the additional operations in (2). [SHEET](gap-su2-sheets-fable.md) · [Check 1806, twins](gap-su2-sheets-fable-check-astra62.md)

**PROVED.** Take $\delta_p=2^{-1200}$. For every input with $b(\Phi)\le160$, every $y\in[1/2,2]$, and all real $V$, $Z_\varnothing(V)>0$. For a nonempty set $S$ put $w_S(V)=Z_S(V)/Z_\varnothing(V)$. Then in four dimensions

$$
 \sup_x\ \sum_{\substack{S\ni x\\S\ {\rm connected}}}
 e^{|S|/10}\sup_V w_S(V)\le 1/79<1/19<1/8.                         \tag{2}
$$

All fine links have been integrated. The same denominator for every $S$ pays for requiring every other cell to be good. The estimate bounds the size of $w_S(V)$ even if it depends on distant coarse links. Locality is a separate requirement. Equation (1) permits the same estimate at any subsequent step whose coupling lies in the window. SHEET supplies the larger bare fine-face width $1/20$ before conditioning. Here Fable’s one-link entropy argument extends to the conditioned marginal and to its empty-sector denominator. [SHEET, §§3–6](gap-su2-sheets-fable.md) · [Check 1806](gap-su2-sheets-fable-check-astra62.md)

**Free-link bound.** Put $p_*=2^{-256}$. Given $V$ and all other fine links, a fine link $u$ sees at most one kernel bond. Its conditional density is proportional to $e^{\Phi(u)}$ times a translate of $e^{s c(u)}$, or just $e^{\Phi(u)}$. Here $512\le s\le2048$. Multiplying a probability density by $e^\Phi$ and normalizing costs at most $e^{160}$ in an upper bound. Write $a_G(h)$ for the Haar mass of $c(g)\ge1-h$, also the mass at the opposite centre. For $h=2^{-12}$ both groups have $a_G(h)>2^{-20}$. For $SU(2)$ the integral is $(2/\pi)\int_0^h\sqrt{v(2-v)}\,dv\ge 4h^{3/2}/(3\pi)$. For the circle it is $\arccos(1-h)/\pi\ge\sqrt{2h}/\pi$. Hence

$$
 e^s/z(s)\le e^{sh}/a_G(h)<2^{21}.
$$

For $0<\delta<1$ the circle cap mass is at most $\sqrt{\delta/2}$ by $1-\cos t\ge2t^2/\pi^2$. The quaternion cap mass is at most the circle mass since $\sin t\cos t\ge0$ at $t=\arccos(1-\delta)$. A prescribed bad face at **any** pivot on that face therefore has probability at most $e^{160}2^{21}2^{-600}<p_*$, using $e<4$. For a kernel mark choose any link of its path. In its cap the pin weight is at most $e^{-5s/6}$. Its unperturbed normalizer is $z(s)\ge1$ by Jensen. Thus its conditional probability is at most $e^{160-5s/6}<p_*$, using $s\ge512$ and $e>2$. These bounds hold on every exterior.

**Excluding other marks.** Let $G_T$ mean all cells of $T$ are good. A pivot affects at most $L=2(d-1)+1\le9$ tests. Given the other links and $G_T$, factors for unaffected tests cancel wherever the conditioned law has mass. The allowed part of the pivot law has mass at least $1-Lp_*$ by the union bound. Thus any of the one-pivot bounds above becomes at most $v=p_* /(1-9p_*)\le2^{-255}$. This applies for any $T$ of positive probability. With $N=\binom d2 4^d+d\le10245$ possible witnesses per cell, the conditional probability of one more cell being bad is at most $Nv<1/2$. Starting with $T=\varnothing$ proves positivity of every $G_T$, including the all-good event.

Now fix one witness per cell of $S$. Each witness has four links. Select a pivot on the first witness and discard from the list every witness using that link. Repeat. At most $L$ witnesses are discarded per choice, so the list of choices has length at least $|S|/9$. A chosen pivot occurs in no later chosen witness. Under the law conditioned on $V,G_T$, integrate the first indicator conditional on the other links, then drop it, using the same law for the indicators that remain. The tower property gives $v^{|S|/9}$. Sum over the witness choices. With $T=S^c$, this gives

$$
 \frac{Z_S(V)}{Z_\varnothing(V)}
 =\frac{\Pr(\text{every cell of }S\text{ bad}\mid V,G_T)}
         {\Pr(G_S\mid V,G_T)}
 \le \left(\frac{N v^{1/9}}{1-Nv}\right)^{|S|}.                  \tag{3}
$$

The denominator uses successive exclusions, one cell at a time. Taking $T=\varnothing$ in the numerator bounds the joint event given $V$ alone. Since $N<2^{14}$, $v^{1/9}<2^{-28}$, $1-Nv>1/2$, and $e^{1/10}<2$, the weighted factor per cell is less than $2^{-12}$. A corner graph has degree at most $\Delta=3^d-1$. Fable's rooted tree count applies because $(\Delta-1)^{\Delta-1}/\Delta^\Delta>1/(e\Delta)>2^{-12}$. It gives $1/(\Delta-1)$. This proves (2), also for the 4D circle. In 5D $SU(2)$ it gives $1/241$. Geometry and Haar caps change the constants. Both twins pass the rarity test.

## Two separated defects test exact closure

**PROVED (counterexample for the class).** For any $0<\delta_p\le1/20$ and any positive stiffness, the exact sector gas (P) fails on the regular norm ball. It fails for at least one of two explicit inputs with no incoming bad activities, at each $1/2\le y\le2$ and each $M'\ge16$. This includes both width choices, the 4D circle and 5D $SU(2)$.

Take $V=\mathbf1$ and two cells $x,z=x+6e_3$. Their one-cell neighbourhoods are disjoint. Equating four coefficients of (P) forces

$$
              Z_{\{x,z\}} Z_\varnothing = Z_{\{x\}} Z_{\{z\}}.       \tag{4}
$$

The only way to cover the two marked cells is with both singleton activities. This test does not assume a sign for either activity. It even allows them to depend on the entire fixed field $V$.

Choose a smooth function $0\le f(c)\le1$, equal to one at $c=-1$, supported in $c<-1+\delta_p/2$. Such a bump is identically zero on the regular real set and extends there by the zero holomorphic function. Start with one fine 12-plaquette $p$, its translate $q=p+24e_3$, and the straight path between their bases. The two boundaries and the path form a connected set of at most 32 links. Let $P(U)$ be the sum of $f(c_p)f(c_q)$ over all translations and all signed coordinate permutations of this term, counting repetitions. The two entry actions are bare Wilson and bare Wilson plus $2^{-32}P$ in the quantum remainder. Each root belongs to at most $32\cdot2^d d!$ of the terms. Thus its weighted norm costs at most $2^{-32}32\cdot2^d d! e^{32/10}<1$ for $d\le5$. The perturbation has zero flat Hessian and changes the single-link bound by less than two. Both actions have all required symmetries.

On the empty sector and on either singleton sector, $P=0$ pointwise. A contributing pair would require fine marks 24 lattice spacings apart in one cell. On the exact sector $\{x,z\}$, $P\ge0$ everywhere and $P>0$ on a set of positive Haar measure. To see this, set a direction-1 fine link at offset $(1,\ldots,1)$ in each of the two cells to $-1$, and all other links to $1$. Each affected plaquette is based in its own cell, and the chosen 12-plaquettes have trace coordinate $-1$. No coarse path uses either link. Every kernel bond is good. These strict tests and positivity of $P$ persist in an open set. Erasing either or both flips gives open sets for the other three sectors. All weights there are strictly positive.

The perturbation therefore increases exactly the double-sector integral among the four entries of (4). The other three integrals stay fixed and $Z_\varnothing>0$. The two inputs cannot both satisfy (4). The same proof works with an arbitrarily small positive amplitude and with any fixed support collar by increasing the separation. The circle has the same central flip and open arcs. Five dimensions adds two incident faces to a link, still based in its cell. The obstruction reads the interaction between defects through a connected set containing good links. It gives no claim about which of the two inputs fails on the Wilson orbit alone.

**PROVED (entire variant).** Requiring real analyticity everywhere still permits this test. Put $u=1-c$. Approximate the continuous function $f(1-u)/u^2$, extended by zero near zero, uniformly on $[0,2]$ by polynomials. Multiply by $u^2$ and use the resulting face functions in $P_n$. On any fixed test torus $P_n\to P$ uniformly. The derivative at zero amplitude of the log of the left/right ratio in (4) is the sum of the double and empty conditional means, less the two singleton means, of $P_n$. For $P$ this is strictly positive. It remains positive for some finite $n$. A sufficiently small amplitude fits the rooted real and tube norms because the polynomial is bounded on the fixed link tube. The factor $u^2$ preserves the flat Hessian. Thus even an entire perturbation can break (4). The choices of the norm bounds in the class stay fixed.

Consequently (2) bounds relative integrated cluster weights, but using $w_\Gamma$ in a product fails the exact marginal test. A gas can give a connected **support** to two separated marks by including the good cells on a path between them. Theorem SHEET pays for the marks. The length and fields read on the path need another estimate. If one asks only for the source-free identity at $t_x=1$, some of the contribution could also enter the regular action. The four-sector test leaves that decomposition open.

**PROVED (a necessary estimate for a gas with connecting supports).** Suppose its terms $k_{A,T}$ have a connected cell support $A$ and a nonempty set of marks $T\subset A$. Give them a joint rooted norm at most $q_*=1/8$ with weight $e^{\kappa_{\rm bad}|A|}$, summing the absolute suprema over $A,T$ at the root. Suppose supports at distance greater than one are compatible. Write $r$ for graph distance between $x,z$. In $w_{\{x,z\}}-w_{\{x\}}w_{\{z\}}$ the compatible two-term contributions cancel. What remains is one term marking both sites, summed over its supports, less the sum over incompatible pairs marking one site each. In the first sum $|A|\ge r+1$. In the second $|A|+|A'|\ge r+1$. Root the first sum at $x$ and the two factors of the second at $x,z$. This gives the explicit test

$$
 \sup_V |w_{\{x,z\}}-w_{\{x\}}w_{\{z\}}|
       \le (q_*+q_*^2)e^{-\kappa_{\rm bad}(r+1)} .                  \tag{4a}
$$

For incompatibility at distance at most $b_0\ge1$, replace the exponent's $r+1$ for the second sum by $r+2-b_0$. Equation (3) bounds each term uniformly in $r$. Decay in $r$ on the full class remains open, even for two marks. This necessary test and its proof apply in both twins.

## The published face width on the outgoing field

**PROVED.** There is also a failure that uses bare Wilson alone and requires no sector factorization. Take $y=1/2$ and any $\alpha_0>0$. Make **one** length-four straight block. In the resulting field $V$, take a cell of $4^d$ outgoing sites, with plaquettes assigned by base point. Its probability of containing at least one plaquette with $c(V_P)\le-19/20$ is **greater than $1/8$**. This holds on arbitrarily large compatible tori in 4D $SU(2)$, 4D compact $U(1)$, and 5D $SU(2)$. It tests a renewed four-cell bound on the returned law. The fine connected-sheet sum of the original Wilson measure is a different quantity. This test neither requires a second block nor presumes that $y'$ is still in the step window.

**Private links.** Use orientations 12 and 34. In each plane choose the plaquettes whose two in-plane base coordinates have even sum. There are $N_0=4^d$ tests in the cell. They use disjoint outgoing links. Generate $V_c=W_c h_c$ with independent central noise $h_c$ of density $e^{s c(h)}/z(s)$, independent of all fine links. Hold all the noise fixed. One tested perimeter has sixteen fine links. Keep all eight on its horizontal sides and the middle two on each vertical side. No fine plaquette uses two of these twelve links. Given the other fine links, the twelve variables are independent translates of central Wilson one-link laws with tilts $0\le t_i\le B_d=2(2d-2)$. This follows by collecting the staples in the linear one-link Wilson action at $\beta=2$. Inverses and deterministic insertions only translate the convolution of the twelve central laws. Every other test is measurable without these pivots. Thus if that convolution has density at least $r_d$ against Haar everywhere, successive conditioning gives

$$
       \Pr(\text{no tested mark})\le(1-r_d a_G(1/20))^{N_0}.          \tag{5}
$$

In particular the pin strength drops out of this lower test. The conditional link method and its Bessel ratio bound are from row 1145. Here twelve pivots on a square and the lower bound at the antipode are needed. [Row 1145, (1)–(3)](gap-solve2-astra62.md)

**Quaternion convolution.** On the unit sphere write $c(g)=g\cdot1$. A convolution of central densities increasing in $c$ still increases in $c$. Indeed, to compare the integrals at $v,w$ with $c(v)\ge c(w)$, reflect the integration variable across the bisector of $v,w$. On the hemisphere toward $v$, both the change in the first radial factor about $1$ and the change in the second factor between $v,w$ are nonnegative. Pairing the reflected points gives the assertion. The minimum is therefore at $-1$. There the remaining convolution, as a function of one integrated link $u$, is increasing in $-c(u)$. Increasing its tilt decreases that expectation, since the new-to-old density ratio is increasing in $c(u)$. The covariance of oppositely ordered functions is nonpositive, by subtracting an independent copy. Thus setting every tilt to $B_d$ gives a lower bound at the minimum.

At a common tilt $b$, the multiplier in dimension $n$ is $I_n(b)/I_1(b)$ by GL3. The character at $-1$ is $(-1)^{n-1}n$. For $R_j=I_{j+1}/I_j$ use $R_j<u_j$, the positive root of $u^2+(2j+1)u/b=1$. Indeed $R'_j=1-(2j+1)R_j/b-R_j^2$ by the Bessel recurrence. At small $b>0$, $R_j\sim b/(2j+2)<u_j$. At a first contact the derivative of $R_j-u_j$ would be negative. The roots decrease with $j$. Choose $A,B,C$ bounding $R_1,R_2,R_{j\ge3}$ by the respective roots. The first three terms of the density give $1-4R_1^{12}+9(1-4R_1/b)^{12}$, since $I_3/I_1=1-4R_1/b$. The absolute tail from dimension four is at most $T=16(ABC)^{12}/[1-(25/16)C^{12}]$. The denominator comes from the largest ratio of successive squared dimensions in this tail. [Sussman–Alpoge with Claude and Codex, GL3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2197-L2231)

| $b$ | $(A,B,C)$ | upper $4A^{12}$ | lower $9(1-4A/b)^{12}$ | upper $T$ | permitted $r_d$ |
|---|---|---:|---:|---:|---:|
| 12 | $(53/60,49/60,3/4)$ | $91/100$ | $13/100$ | $12/1000$ | $1/5$ |
| 16 | $(51/56,6/7,129/160)$ | $1303/1000$ | $2/5$ | $72/1000$ | $1/40$ |

For hand checks, insert each of $A,B,C$ into the defining quadratic at $j=1,2,3$. The results are nonnegative. For the first tail $ABC<13/24$ and $(25/16)C^{12}<1/20$. For the second $ABC<63/100$ and $(25/16)C^{12}<3/25$. The two tail entries follow from $16(13/24)^{12}(20/19)<12/1000$ and $16(63/100)^{12}(25/22)<72/1000$. In the first row $A^3<69/100$ and $(1-A/3)^3>35/100$. In the second row $(51/56)^3<7554/10000$, $(7554/10000)^2<5707/10000$ and $4(5707/10000)^2<1303/1000$. Also $(173/224)^3>46/100$ and $9(46/100)^4>2/5$. The density in four dimensions exceeds $1-.91+.13-.012>1/5$. In five it strictly exceeds $1-1.303+.4-.072=1/40$. The Haar integral above gives $a_{SU(2)}(1/20)\ge\sqrt{39}/(300\pi)>13/2000$.

**Circle twin.** In the twelve-link convolution at total angle zero, shift each link angle by $+\theta/12$, then separately by $-\theta/12$. The two constrained integrals are equal by inversion. The arithmetic-geometric mean inside the integral bounds the density at $\theta$ below by its value at zero times $\exp[-(1-\cos(\theta/12))\sum_i t_i]$. Its value at zero is at least one since all the Fourier coefficients are nonnegative (expand the exponential of $t_i(e^{iu}+e^{-iu})/2$). Using $|\theta|\le\pi,\ t_i\le12$ gives $r_4\ge e^{-\pi^2/2}>1/160$, by $\pi^2<10$ and $e<11/4$. The cap is at least $\sqrt{1/10}/\pi>1/10$.

For the three laws $N_0 r_d a_G(1/20)>1/7$, using $N_0=256,256,1024$ for 4D quaternion, 4D circle, 5D quaternion. Since $e^{1/7}>8/7$, (5) proves the claim. In 4D $SU(2)$ the exponent even exceeds $8/25$, and $1+8/25+(8/25)^2/2>4/3$. The probability there exceeds $1/4$. Adding a bond mark can only increase it. A uniform posterior bound would survive averaging. Thus the returned width-$1/20$, one-cell joint-event budget fails. The single-plaquette root and the longer connecting-support estimates remain separate questions.

## Which coupling would decrease

**PROVED (finite volume).** I use row 1781's $Y$ for the numerical S2 claim. Let $H$ be the Hessian of $-T_s\Phi$ at $V=1$ in one unit Cartan direction $T$. For the unit wave $b_q$ on direction-2 links with transverse momentum $q e_1$, set $D(q)=b_q^*H b_q,\ w=4\sin^2(q/2)$. The readout is $Y(q)=[D(q)-D(0)]/(4w)$. An outgoing $y'$ requires its bulk limit followed by $q\to0$. On bare Wilson the input readout is $y$. If $\xi_c=\langle T,\operatorname{Im}W_c\rangle$, twice differentiating the finite integral gives

$$
 Y(q)=\frac{s^2}{4w}\sum_z(1-\cos(qz_1))
       \operatorname{Cov}_{\Phi,\,V=1}(\xi_{(0,2)},\xi_{(z,2)}).       \tag{6}
$$

Indeed the second derivative of the single-bond exponent contributes the same diagonal term to $D(q)$ and $D(0)$. The covariance of its first derivatives gives the rest. This exact formula uses translation symmetry. The circle uses $\xi=\sin\arg W$. The fifth direction enlarges the sum. Estimate (3) contains neither the signed second moment in (6) nor a uniform bound on its limit. [Row 1783, (5.3), and check](gap-o1step-neon-check-opus.md)

**ARGUED (consistent, unproved).** Row 1770 reports $J\in[-0.3545983,-0.3544679]$ at $a=y$. It enters as $y'=y+J+\text{error}$. Both endpoints lie strictly between $-1/2$ and $-3/32$. Its path has **two** fine links, its stiffness ratio is one, and $J$ is the ordered bare weak-coupling coefficient. Check 1791 leaves the integer grid certificate outside Lean. The order-one error in the present four-link block is unknown. Composing two dyadic steps integrates a new, non-Wilson input on the second step. Doubling $J$ has no justification. The actual length-four circle coefficient has $255/4096\le-J^{(4)}_{U(1)}\le1/16<3/32$ at bare one loop. The five-dimensional straight tree head reads $4y$. The 4D head reads $y$. These are weak-expansion comparisons. The Sussman–Alpoge outline asks for the lattice trace in RF10. RF23 bounds cumulative drift on an already formed weak prefix. The cited Bałaban step has a coupling ceiling chosen after its geometric constants. None gives this single increment at $1/2\le y\le2$. [Row 1770, bare result and kernel](gap-floor-fl2b-astra62.md) · [Check 1791, items 4 and 8](gap-floor-fl2b-astra62-check-opus.md) · [Check 1786, L4-TREE](gap-o1step-neon-check-opus.md) · [RF10](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20348-L20363) · [RF23](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20760-L20779) · [CA-I 4136–4162](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L4136-L4162)

**PROVED (Jacobian test on $Y$ itself).** Row 1799 copies a marked star and flows its central link. Its change $5/12$ is due to the Jacobian of that flow relative to Haar. The same construction gives $1/4$ on the circle and $5/16$ in five dimensions. A bulk Hessian can also move under a field redefinition. On the whole lattice take the time-$h$ negative gradient flow of $B_4=\sum_p(1-c(U_p))^2$ in the unit-sphere metric. It is a smooth gauge-covariant diffeomorphism, with all lattice symmetries. Let $m=\dim G,\ X$ be real normal coordinates at the flat field, and $dX$ the oriented link sum on each plaquette. Then $B_4=\tfrac14\sum_p |(dX)_p|^4+O(|X|^5)$. The inverse flow is $X+O(|X|^3)$. In $\log$ of the pushed density the original quadratic term survives and the inverse Jacobian adds

$$
                    4h(m+2)\sum_p |(dX)_p|^2+O(|X|^3).
$$

The log Jacobian integrates $\Delta B_4$ along the inverse flow. For a face put $c=c(U_p)$. As a function of any of its four links this is a unit-sphere coordinate after an isometry. Thus $\Delta_e c=-m c$ and $|\nabla_e c|^2=1-c^2$. The four links give exactly $\Delta(1-c)^2=8(1-c)[1+(m+1)c]$, with quadratic term $4(m+2)|(dX)_p|^2$. Since the Wilson quadratic log weight is $-2y\sum_p|(dX)_p|^2$, the flow changes $Y(q)$ by $-2h(m+2)$ at **every** nonzero axial momentum. With $h=1/32$, this is $-5/16$ in both quaternion dimensions and $-3/16$ on the circle, all inside the requested interval. Transporting the observables along the same diffeomorphism preserves every expectation. This example tests the interpretation of the readout. Formula (6) is for the original straight kernel. [Row 1799, (8)–(11)](gap-floor-fl3c-astra62.md) · [Check 1803, steps 4–5](gap-floor-fl3c-astra62-check-opus.md)

**PROVED (physical comparison that removes this ambiguity).** Product Haar on the fine links pushes to product Haar under the straight kernel, since the paths have disjoint links. One can thus read (6) relative to that transported reference. Under an additional change of coordinates, transport the reference and the background test curves as well. The common Jacobian cancels in the density ratio. For a test directly on the Wilson law, let $W_\mu(r,t)$ be the normalized real fundamental trace expectation on a simple rectangle. In this paragraph $\mu$ denotes the law. The independent conjugation-invariant noise has matrix mean $\lambda_s I$, $\lambda_s=z'(s)/z(s)>0$. Positivity follows by pairing $g,-g$. Each distinct edge contributes one factor, including reversed edges. Hence

$$
 W_{T_s\mu}(r,t)=\lambda_s^{2(r+t)}W_\mu(4r,4t),\qquad
 C_{T_s\mu}(r)=C_\mu(4r),\quad
 C_\mu(r)=-\log\frac{W_\mu(2r,2r)W_\mu(r,r)}{W_\mu(2r,r)W_\mu(r,2r)} . \tag{7}
$$

Use nonwrapping rectangles and positive loop means when taking the logs. The four perimeters cancel exactly. The formula also holds on $U(1)$ and in five dimensions. Define the physical comparison readout $Y_{\square,\mu}(r)=1/C_\mu(r)$ where $C_\mu(r)>0$. A decrease from $r$ to $4r$ would be physical because it compares these explicit loops in the **same** Wilson law. Its normalization here is fixed to one. Calibration to $y=\beta/4$, a signed scale bound, and a match to (6) all remain open. **GUESSED.** The length-four bulk Hessian tracks a physically calibrated coupling with the claimed margins on the reached 4D Wilson orbit. No physical decrement has been established. [Earlier force/Creutz proposal, Q8](gap-phys-seed.md)

## Ladder update

For S2, (1)–(3) prove a uniform return bound for thin-face, broad-bond **integrated sector weights**. Equation (4) refutes the bad-cells-only product form on the repaired norm ball. Equation (5) excludes a renewed four-cell probability budget of $1/8$ at the published face width even on a bare first step. A return with connected supports allowed to cross good cells remains open, as do analytic closure and the physical decrement. This row does not change SW-c's fine SHEET bound or row 1808's assignment. The normalized kernel preserves compatible twisted partition masses in both twins. On the release sizes $n=\ell L^K,\ u=n/512$ with odd $L$, $k$ four-block steps on $u$ require $v_2(\ell)\ge2k+9$. No neutral-purity gain follows from (2). All new proofs are hand arguments. Isolated Python fraction and geometry checks served as guides only. No Lean check or independent review was run for this note. This research note grants no status. [SU2 ladder](ladders/SU2.md) · [Check 1785, B6](gap-purity-directions-check-opus.md)

RESULT: PROVED one-block control of relative integrated weights at thin face width, and failure of their exact bad-only product on the repaired class. The outgoing four-cell budget fails at width 1/20. S2 with good connecting supports and a physical 3/32 decrement remains open.
