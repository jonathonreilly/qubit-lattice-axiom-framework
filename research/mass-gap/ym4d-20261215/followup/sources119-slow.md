# Round 119. Physical windows, hidden signs and the choice of calibration

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working arguments on one model lineage, including hostile readings. No independent check, formal verification, empirical input or standing claim. The positive edge, interacting continuum identification and all thirteen open obligations in [the active part](../../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md) remain open. No conclusion about general Yang–Mills.

## 1. New priority and a neutral version of the window test

Use [WW119 §§1–4](window119.md) on the original four-dimensional pure isotropic Wilson SU(2) transfer with probability Haar, both magnetic halves, full time-link integrations and true Perron normalization. Its unconditional result for an ordinary circle of circumference $L$, $1\le b\le L/4$, is
$$
 G_L\le 2V+8H,\qquad D\le 64\beta H/b^2,\qquad H=G_{L-2b}-G_L .
$$
$V$ sums the squared forecasts of fair splits of one opposite auxiliary row. $D$ is the sum of the corresponding squared link gradients. Each uses the average of $b$ bond forecasts under the **actual prefix law**. The bond information costs fit within $2H$ by telescoping both arcs before summing. This avoids assuming a small heat slope at the first mesh point. No estimate yet excludes a nearly constant prediction on a low-probability component.

The same bounds hold with $G_L^0=\log\operatorname{Tr}(P_0R^L)$ of [NZ119](neutral119.md) and with **all** laws in $V,D$ changed as follows. Insert an independent uniform three-bit center flip in the reference of every temporal transport, and weight the resulting path by its Wilson action using those transports. Thus a mixed crossing compares $X_i$ to $c_i g_i X_{i+1}$, where $c_i$ multiplies the prescribed cut links by $-1$. Magnetic terms are unchanged. Keep the flip inside each noisy midpoint. This is an exact way of taking the neutral trace, not the ordinary path with unobserved extra noise added after normalization.

Indeed $A$ of [GD119 §1](singular119.md) intertwines these flips with orthogonal changes of the corresponding ambient coordinates. $B_0=A Q P_0$ satisfies $B_0^* B_0=R P_0$, has the same right top and gives the positive auxiliary transfer $B_0 B_0^*$. The adjacent transported pair now uses the actual $c_i g_i$. Changing variables at the transported endpoint absorbs this product because the remaining half-step is averaged over both groups. The reference factors $A(z,x)\psi(x)/(A\psi)(z)$ in WW119 §2 are unchanged. The quantities entering the two half-step differences are invariant under both actions at the physical endpoint. Thus every density cancellation and the two Jensen estimates there apply. Differentiating in actual links still has the same norm cost, since multiplication by a center element is an isometry and the discrete flips are fixed in differentiation. Conditional on the revealed prefix the gradient calculation is on these same laws. Equivalently move all flips to a single seam away from the block and the opposite row by changes of coordinates on complete rows. The auxiliary variables rotate with the changes. When transporting a prefix event also transport its coordinates or use the invariance of the conditional forecast in the revealed row. No bound on the gradient of an arbitrary function of a discrete seam is being inferred.

**An allowed defect and its cost.** At dyadic $m$, $s=m^{12}$, $S=s/m$, take $b=m$, $L=4m,6m,\ldots,B$, $B/m\sim C\log S$. It suffices for the early bound to establish
$$
 V_L\le A_L+\frac{m^2}{c\beta}D_L,\qquad c>0,\quad A_L\ge0.
$$
Writing $K=8+128/c$, $q=K/(1+K)$, substitution and iteration give
$$
 G_B^0\le q^{B/(2m)-1}G_{2m}^0+
   \frac{2}{1+K}\sum_{j=0}^{B/(2m)-2}q^j A_{B-2mj}.
$$
Only the discounted sum needs to be at most $S^{\delta+o(1)}$ with $\delta<1$ at sufficiently large fixed $C$, for polynomially bounded $\beta$. Together with $-m\log r_*\gtrsim S^{-a}$ for $a+\delta<1$ this gives the NZ119 conclusion. If the sum tends to zero and $C>72/(11|\log q|)$, no late test is needed, by monotonicity. The same recursion works for the ordinary path without a superscript. Under the full ordinary vanishing bound at the original crossing [LT118](late118.md) also applies to uniformly bounded raw second norms with its other inputs.

In the bounded version use [GM119 (4)–(5)](matching119.md) for a moving crossing independent of any inferred running. Take the stationary volume limits at each cutoff, compare fixed physical windows before refinement on one common limit, and take long waits only after that. NZ119 gives conditional simple vacuum and contraction by $\exp[-(3-\delta)t/C]$ over each further physical time $t>0$ on the entire centered completion of bounded buffered local families. It does not address extra sectors of a putative larger theory.

## 2. Adverse tests that change the priority

**A local gauge comparison.** The distinction between ordinary and neutral tests matters even for an isotropic compact gauge action. Change the group to $\mathbb Z/2$, use plaquette cost $\beta(1-U_p)$, $\beta=30\log m$ and the same periodic sizes. Write $x=e^{-2\beta}$, $v=s^3$. Up to a scalar the transfer on row gauge orbits is $T=M C M$ with $M^2=x^{\#\text{ negative spatial faces}}$ and $C$ the independent link flip convolution of flip probability $x/(1+x)$ on invariant functions. The time-link integral projects to these functions. The probability of any flip gives $\|C-I\|\le6vx$. Thus $T$ differs by at most $(6v+1)x$ in norm from the flat-row projection. The flat orbits are exactly the eight assignments of winding along the three axes, by gauging along paths on the universal cover and recording the three signs on translation. Every attainable curvature pattern is a translate of this fiber by any one solution. The flat projection therefore has one dimension per character and $\operatorname{Tr} T\le\operatorname{Tr}M^2\le8(1+x)^{3v}$. Each character has one level $1-O(vx)$ and the remaining trace is $O(vx)$, also after dividing by the actual top. Since $svx\to0$, ordinary heats tend to eight and neutral heats to one uniformly from one step to $s$. Flat contractible readings are trivial. The example makes no SU(2) prediction.

**Rare readings can still lose a factor after a buffer.** Outside the Wilson geometry let a two-state reset $P$ of stationary rare mass $p=S^{-2}$ have eigenvalue $r=e^{-h/m}$, $h>0$. Append a sign with transition
$$
 T((x,\sigma),(y,\tau))=\tfrac12(P_{xy}+\sigma\tau A_{xy}),\qquad
 A=\operatorname{diag}((1-p/s)P_{00},0).
$$
This is strictly positive, reversible for the product with a fair sign, positive semidefinite with blocks $P,A$ in the two charges. The neutral late heat tends to one but $A_{00}^s\to1$. Take the neutral raw stationary unit reading $f=(1_{\{x=1\}}-p)/\sqrt{p(1-p)}$. Its stationary return at $k=\lfloor tm\rfloor$, $t>0$, is $r^k$. On the ordinary circle the uncentered return is
$$
 \frac{r^k+r^{s-k}+r^s(1-2p)^2/[p(1-p)]+A_{00}^s p/(1-p)}
 {1+r^s+A_{00}^s}.
$$
Indeed multiplication by $f$ in the even orthonormal basis $1,f$ has entries $0,1,1,(1-2p)/\sqrt{p(1-p)}$. The odd block contributes only the common state. The periodic mean tends to zero, leaving half the stationary limit. Thus neutral mixing and bounded-density domination alone cannot extend §1 to arbitrary raw second norms. [Finite controls](handoff119.py) test the two block decompositions, defect recursion and a dropped sector.

## 3. Route decisions

* Prioritize the averaged lower in §1. [GD119 (7)](singular119.md) targets every survivor after any wait with a stationary interval and no prefix. [SC119](singular119star.md) removes strong links of one color at bounded cost. A uniform lower for arbitrary pins and readings fails on the seven-link example, while its symmetry removes the slow sign from the actual restricted sums. Next perturb both pinned spatial rows and the exterior time links together and integrate the surviving odd projection with the true conditional weights. Keep a cost for changing color. Reject an estimate that uses the identical-row symmetry at generic pins.
* Keep the genuinely different [TH119](theta119.md) test of two disjoint events, on the actual thermal pin law. The two normalizers prevent a stationary rare sign from escaping detection by its small mass alone. [MP119](openai119.md) removes the precision tail for the signed response and expresses the main cost by one-endpoint predictions. Two majority signs defeat diagonal-only summation. For the remaining forecast sum price ancestors at the descendant law. More independent replicas do not establish either bound. Their two source sections record the separate OpenAI primary texts, Alpöge outline, mirror dependencies and December modules. No arithmetic theorem is used as a physical premise.
* GM119 excludes the original gated signal even with arbitrary raw unit normalization below its threshold. On the optional perturbative benchmark even order $m^3$ exceptions do not repair it. Use the rectangle or the explicit domain choice there, testing the moving expectation and heat on **one** running. The moving reading alone permits massless limits. Neither the conventional step law nor an interacting identification was established here.

The ten earlier Python 3 checks in NZ119, MP119, TH119, GM119, GD119, SC119 and WW119 ran, including the supplementary scripts linked there. They are finite algebra, geometry or probability checks. Same-lineage criticism found no failure of the displayed window constants. The main lower bound and independent review are open.
