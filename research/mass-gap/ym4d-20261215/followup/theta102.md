# TG102. Distant pairs in the derivative of the omission loss

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, theta worker. Same-lineage working proof, independent review open. No framework or empirical input. The estimate below keeps every earlier omission out of the observed data. It gives a necessary logarithmic accumulation of **signed** distant correlations for a positive residual.

## 1. The test

Use [OC99 §1](opposite99.md) and [SD101](locality101.md) on the ordinary isotropic four-dimensional SU(2) Wilson circle, probability Haar, plaquette half trace, fixed $\beta>0$, even $s\ge8$, $V=s^3$, $N=3V$, even $B=2d\ge12$. Write $h_j=\log\operatorname{Tr}(T/\|T\|)^j$, $l=\lfloor d/2\rfloor$, $b_*=(h_l-h_B)/(d-l)$. Use the two opposite transported row sums $A,H$, the same Brownian path $U_w=wA+W_w$, $G=U_\beta$ and $Z=\beta H+\widetilde W_\beta$ with independent noises. Fix $0\le u\le\beta$. Independently omit each opposite link with probability $p$, writing $S$ for the omitted set, $M=(S,Z_{S^c})$ and $F(p)=I(G;Z\mid U_u,M)$.

For $e\in S$ set
$$
 g_e=E[A\mid U_w,M,Z_e]-E[A\mid U_w,M],
 \qquad [X]=\tfrac12\int_u^\beta E X\,dw .
$$
For distinct $e,j$ let $C_{ej}(p)=[g_e\cdot g_j]$ with **both** omitted by design and all other omissions still iid at $p$. Sum over ordered pairs, writing $C=C_{\rm near}+C_{\rm far}$ for any deterministic undirected graph of near pairs of maximum degree $k$ and its complement. Set
$$
 \alpha=2\Phi(-2\sqrt\beta),\quad \lambda=1-\alpha,\quad
 \nu=1-\lambda/2,\quad K=\lambda(1+\lambda)/(1-\lambda),
 \quad J=F+2b_*+V B^{-\nu}p^\lambda ,
$$
where $\Phi$ is the standard normal cdf. Put
$$
 \Lambda=K\log(1+\lambda/K)+\lambda\log(1+K/\lambda)
     \le\lambda(1+\log(2/\alpha))\le C(1+\beta).
$$
The last estimate follows by integrating the normal density on $[2\sqrt\beta,2\sqrt\beta+1]$. For $B^{-1/2}\le p_0\le1$,
$$
 \boxed{\displaystyle
 \frac{J(p_0)}{V}\le C_\beta B^{-\nu}p_0^\lambda
  \exp\left\{ \Lambda k+
    \int_{B^{-1/2}}^{p_0}
       \frac{C_{\rm far}(p)}
            {F'(p)+\lambda V B^{-\nu}p^{-\alpha}}\,dp
   \right\}.}                                                     \tag{1}
$$
In particular a positive lower bound on $F(p_0)/V$ along any sequence with $B\to\infty$ forces the signed integral to be at least $\nu\log B-\Lambda k-O(1)$. The derivative in the denominator is regularized even when the loss is tiny. One may discard **any** $k=o(\log B)$ neighbors per link in a symmetric choice, including a ball of radius $o((\log B)^{1/3})$. Conversely an upper strictly below $\nu\log B$ by a fixed fraction for the integral plus $\Lambda k$, for each fixed $p_0<1$ after space first, gives zero limiting loss density. Indeed $F(1)-F(p_0)\le 2\beta N(1-p_0)$ by Gaussian capacity. At $u=0$ use [ES100 (1)](entropy100.md) to obtain zero residual log heat density. For arbitrarily small fixed positive $u$ use also $I(U_u;Z)\le2Nu$ and the bridge through $G$.

## 2. Common conditioning and the gain on one coordinate

For nested side data $D\subset D'$ generated without the starting Brownian noise, the squared prediction increment integrated by $[\cdot]$ is $I(G;D'\mid U_u,D)$. Indeed subtract the Gaussian information derivatives for $U_w$ with the two side lists and use the Brownian bridge at $\beta$ as in [SD101 (3)](locality101.md). In particular $[|g_e|^2]=I(G;Z_e\mid U_u,M)$ under the experiment forcing $e$ absent. Differentiating the finite mask polynomial in each independent coin gives
$$
 D=pF'(p)=\left[\sum_{e\in S}|g_e|^2\right].
$$
Use $D$ from now on for this scalar. With $f=E[A\mid U_w,M,H]-E[A\mid U_w,M]$, the independent opposite noise gives $E[f\mid U_w,M,Z_e]=g_e$ for omitted $e$. Moreover
$$
 [|f|^2]=F+I(G;H\mid U_u,Z)\le F+2b_* .
$$
Here $Z$ adds nothing given $H,M$ about $G$ at fixed $U_u$. The bridge allows dropping $U_u$ from the last upper before applying [DE101 (3)](tensor101.md), which uses the normalized transfer on the original circle.

At each fixed $w,U_w,M$ put $a_e=E[g_e\mid H,U_w,M]$. This is a function of $H_e$ on that fiber because the noise at $e$ is fresh. Then
$$
 E|a_e|^2\le\lambda E|g_e|^2,\qquad
 E(a_e\cdot a_j)=E(g_e\cdot g_j)\quad(e\ne j\text{ omitted}).
$$
Expectations here are conditional. Indeed in noise units the Gaussian means have length at most $2\sqrt\beta$, so two components overlap by at least $\alpha$ by cutting at the perpendicular bisector. The Markov operator from mean to observation to posterior mean-parameter draw contracts oscillation by $\lambda$. It is positive self-adjoint and has centered $L^2$ norm at most $\lambda$ by iteration on bounded centered functions and spectral calculus, then density. Factoring it as the conditional expectation times its adjoint gives the stated square bound as in [ES100 (7)](entropy100.md). Distinct noises are conditionally independent. Thus $D=[f\cdot\sum_{e\in S}a_e]$ and Cauchy gives
$$
 D^2\le (F+2b_*)\{\lambda D+p^2 C\}.                              \tag{2}
$$
The $p^2$ counts the two prescribed holes. The diagonal uses two independent noises at one common raw input when squaring $a_e$.

Write $b=VB^{-\nu}p^\lambda$. Add $\lambda b$ to $D$ by Cauchy in a second component with squared norms $b,\lambda^2 b$. Then $(pJ')^2\le J(\lambda pJ'+p^2 C)$, hence
$$
                       (\log J)'\le\lambda/p+C/J'.                 \tag{3}
$$
This preserves the sign of the off-diagonal term.

## 3. Removing the nearby pairs

Hold out a pair $e,j$ and let $x_e,x_j$ be their separate integrated gains given the same other observations. Let $y_e,y_j$ be their gains with the partner additionally revealed, and $z$ the integrated joint gain. The chain rule gives $y_e+y_j=2z-x_e-x_j$. On each fiber the inner product of centered functions of $Z_e,Z_j$ is bounded in absolute value by $\lambda$ times their norms, by the fresh-noise calculation above. Consequently $x_e+x_j\le(1+\lambda)z$. Indeed apply Cauchy to the joint prediction increment against $g_e+g_j$, whose integrated square is at most $(1+\lambda)(x_e+x_j)$. This proves
$$
 2|C_{ej}|\le\lambda(x_e+x_j)
              \le K(y_e+y_j).
$$
Average the other mask choices throughout. Summing over undirected near pairs now gives
$$
 |C_{\rm near}|\le k F'\min\{\lambda/p,K/(1-p)\}.                 \tag{4}
$$
For the first bound, in the derivative summand for $e$, the partner is omitted with probability $p$. For the second it is retained with probability $1-p$. Neither comparison fills any other hole. The integral after division by $J'$ is at most $\Lambda k$ by splitting at $p=\lambda/(K+\lambda)=\alpha/2$. This argument also works for symmetric nonnegative pair weights with row sums bounded by $k$ in the corresponding weighted sum of absolute values.

By [HM101 (1)](locality101-extra.md) at $p=B^{-1/2}$, $F\le h_{B-1}-h_B+2b_*+N(e^{4\beta}-1)/B$. Convexity and $h_2\le C_\beta V$ bound both heat costs by $C_\beta V/B$ on all these sizes. The regularizer equals $V/B$ there. Integrate (3) using (4) to obtain (1).

### Changing the starting scale at large coupling

For $2\le\beta\le V$ and $B\ge24$ there is a second version with an absolute prefactor. Use the exponent $\gamma>0$ from [AM101 (1)](all101.md) and make both substitutions throughout (1) and the regularizer,
$$
 B^{-1/2}\longmapsto B^{-1/(1+\gamma)},\qquad
 \nu\longmapsto 1-\lambda/(1+\gamma)\ \ge\ \gamma/(1+\gamma).
$$
Indeed AM101 gives an absolute $CV/B$ omission term at this scale. Use $l=2\lfloor d/4\rfloor\ge6$, which lies in $[d/3,d/2]$. Then [CP100 (1)](period100.md) gives $h_l\le CV$ uniformly, so the two heat costs together are also at most $CV/B$ by convexity. The new regularizer still starts at $V/B$. The same integration now permits $k(1+\beta)=o(\log B)$ at varying coupling. A bound on the distant term is still needed even at $p_0=1$. For varying coupling the terminal capacity error at fixed $p_0<1$ is not uniform.

## 4. The exact Wilson interaction in the remaining term

At fixed $w,U_w,M$, put the two observed seams in temporal gauge by transforming their later rows, including the outgoing temporal links, preserving product Haar. For either pair of spatial links $X,Y$ across a crossing, the likelihood at precision $t$ and reading $z$ changes $\beta X\cdot Y$ to
$$
             (\beta-t)X\cdot Y+z\cdot(X+Y)-t .
$$
Here $t=w$ on the starting seam, $\beta$ on retained opposite links and zero on omissions. Treat the two opposite variables of each edge as one atom and each remaining unfixed link as its own atom. All observation fields are unary. Every nonunary interaction is a Wilson face term with absolute value at most $\beta$.

Draw **two independent full histories from this posterior**. For each nonunary face let $W$ be the product of its two Boltzmann weights and $m$ the minimum of this product over all local exchanges of the two copies at its atoms. Given the histories activate faces independently with probabilities $1-m/W$. Join atoms on each active face. Writing $\Delta a_e$ for the difference on the two draws,
$$
 C_{ej}=\tfrac12\big[\,\Delta a_e\cdot\Delta a_j\,
                              1_{\{e\leftrightarrow j\}}\,\big].      \tag{5}
$$
Indeed with flags fixed, each inactive product is replaced by $m$ and each active one by $W-m$. Exchanging a whole connected component preserves the joint weight and the two Haar references, including every unary factor in product. Off the connection event this reverses exactly one difference, giving zero. Without the indicator the two independent copies give twice the covariance. This adapts the two-copy idea in [SW101](wall101.md) to the observed Wilson field. In (5) each $a_e$ can itself use an independent fresh omitted noise, distinct for each endpoint and copy. Reusing one history for both draws gives zero. Unconditional histories would change the covariance.

For a check valid at strong coupling in the lattice convention, each flag probability is at most $r=1-e^{-4\beta}$. There are at most twelve incident faces per atom and at most three other atoms per face. Conditional on the two histories, connection is bounded by the sum $L_{ej}$ of $r^n$ over simple alternating atom-face paths of $n$ faces, without repeated faces. These deterministic symmetric bounds have row sum at most $36r/(1-36r)$ when $36r<1$. Using (5), Cauchy and the diagonal estimate gives $2|C_{ej}|\le\lambda L_{ej}(x_e+x_j)$. The weighted proof of (4) therefore controls the whole integral even through $p_0=1$, proving $F(1)/V\le C_\beta B^{-\nu}$ in this small-$\beta$ range. For larger coupling the path series estimate fails. Taking absolute values of every connected contribution is unnecessary in (1).

### A direct temporal check for the same conditional law

In fact let $\kappa=36r<1$. For a spatial edge $i$ on the first seam, write $Q_i$ for its two incident spatial link atoms at times $0,1$ and $A_i$ for their quaternion sum. Given $w,U_w,M$ with $e$ omitted, apply the same exchange identity to $A_i$ and a scalar test of the first copy's noisy $Z_e$. More explicitly, multiply $A_i^{(1)}-A_i^{(2)}$ by the test of $Z_e^{(1)}$, with fresh noise after sampling the histories. On the event that neither atom in $Q_i$ is connected to $e$, swapping the union of their components reverses the difference and preserves the test. Conditioning on $Z_e^{(1)}$ therefore gives
$$
 |g_{e,i}|\le4\sum_{v\in Q_i} L_{ev}.
$$
The flag bound remains uniform under this conditioning because the noise is independent of the flags given the histories. Paths must use at least $d-1$ faces. After leaving the last paired opposite atom, base time changes by at most one per face. Summing in $i$ counts the distinct target atoms once. Squaring the summed bound and integrating gives the conservative estimate
$$
 \frac{F'(p)}V\le 24\beta\frac{\kappa^{B-2}}{(1-\kappa)^2}
 \qquad(0\le p\le1).                                               \tag{6}
$$
For $u=0$, $F(0)=0$ and $h_B\le F(1)$, so at any fixed side, sending $B$ to infinity bounds every nonvacuum eigenvalue of $T/\|T\|$ by $\kappa$. This controls returns of all normalized centered states even after any prior wait in that restricted coupling range. It has no uniform implication for $\beta\to\infty$.

## 5. Multiplicity and checks

One can repeat the conditional mean calculation at arbitrary order without paying for repeated *global* histories. At fixed $w,U_w,M$ let $L$ be a list of omitted indices, with repetitions. For each occurrence draw the indicated noisy reading independently given one raw $H$ from that fiber and evaluate the same $g_e$ function. Then
$$
 E\left[\bigotimes_{e\in L}g_e^{\rm fresh}\mid U_w,M\right]
    =E\left[\bigotimes_{e\in L}a_e\mid U_w,M\right].
$$
This follows by integrating one noise at a time. In an expansion over masks with $j$ distinct specified holes the cost is $p^j$, even if the list is longer. Using the actual observation again at a repeated index inserts the conditional noise variance already at degree two. Using a different raw history for each occurrence makes the product of the centered expectations zero. No higher-order decay follows from this identity. For (5) using two posterior draws per independent repetition, one fresh reading per endpoint per draw and exact predictors, a single pair estimate of the half difference product including its flag is bounded in magnitude by $32N$ since $|A|\le2\sqrt N$. At fixed pins the variance of its average over $m$ independent repetitions is at most $(32N)^2/m$. This bound precedes integration over pins and $w$. It does not give a cheap relative estimate of the signed sum.

* For an exact sign check take a single two-spin edge of weight $e^{J_0 X_1 X_2}$, $J_0>0$, zero field, $c=\tanh J_0$. The two copies are the two different constant words with probability $(1+c)^2/8$. Only there can an active edge contribute to the product of the two spin differences. Half the connected difference product has expectation $(1+c)^2(1-e^{-4J_0})/4=c$. With independent readings $Z_i=\beta X_i+W_i$ of noise variance $\beta$ and target $A=X_1-X_2$ at $w=0$, the increments are $(1-c)\tanh Z_1$ and $-(1-c)\tanh Z_2$. Their inner product has expectation $-c(1-c)^2(E\tanh^2 Z_1)^2$ by conditioning on the spins. Replacing signed entries by connection probabilities discards this sign.
* For a rate check take a tensor product of $N$ independent two-state transfers with eigenvalues $1,e^{-m_i}$. With independent per-coordinate signal and noise data, off-diagonal increments are orthogonal and $F(p)=pF(1)$. For $m_i=m>0$ the heat is $N\log(1+e^{-mB})$ in logarithms. Changing just one mass to $1/s$ costs at most $\log2$ in that comparison, while the normalized return of that line at $t$ is $e^{-t/s}$ after every wait. Thus zero density and even [GA30 (5)](activation30.md) alone cannot exclude a collapsing isolated level. For the gapless gas in GA30 with the zero oscillator removed, order $(L/\log L)^3$ modes have bounded energy times period at physical period $C_*\log L$, violating GA30 (5). These tests change the model.

## 6. Exact source steps and scope

I used [the earlier reading](reading-alpoge.md), [DP101 §4](period101.md), [the round 101 handoff](sources101.md), and compared [AV90](variation90.md) and [PT90](pairs90.md). Their pair entropy differences and one-plane grouping use different observations. Searches for Wilson erasure and multiplicity on the default branch returned no code matches. Open PR searches included earlier mass-gap work. No novelty inference. The arithmetic sources below are separate from the OpenAI tensor route.

* [Levent Alpöge with Claude](https://alpo.ge/remark.pdf), p. 1, p. 3 n. 4 and p. 4 items 8–10, 12, 14–16. The outline links a chain of about $\sqrt X$ theta lifts to multiplicity, accounts for norm, level and divisibility, and describes a common Bessel period and averaging across Hecke characters. For the [November source mirror][nov], Formalism/SharpRestriction/GrowthBounds/MultisetValuation/YEPEComm.lean lines 131–185 assumes integral preservation and intertwining. The induction separates selected entries of a duplicate-free list from the complement, commutes the complement onto the preceding input and charges an inverse prime power for the selected part.
* In the Development/AbelianVarietyTheory/Proofs directory of that mirror, DecoratedLatticeProofs/IteratedThetaUnfoldingOfWeilDatumDescent.lean 15–16 uses a double step and a separate rank-zero formula. BesselPeriodDoubleStepUnfoldingOfDescent.lean 21–22 uses the two unfoldings and level link. SeesawTransportRelationsOfFamilyLaws.lean 25–37 constructs the two-lift law, then distinguishes the general step from the final two, under rapid decay, Harish-Chandra modules and family laws. TwistedOperators/BesselPeriodNonvanishingAscentOfDepthData.lean 21–25 uses a bottom rung and both nonvanishing transfers. Formalism/LocalToGlobal/IndefiniteForms/IndefUse.lean 217–245 invokes lattice gluing after finite deviation from the reference character. These steps alone do not establish character independence. In (2) the common object is one conditional law, and separating repeated indices costs a fresh-noise contraction. No arithmetic divisibility passes to Wilson links.
* Separately, Levent Alpöge, an anonymous collaborator and Claude, [December distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's check](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). In the [December mirror][dec], P/M29208.lean lines 27–39 distinguishes the displaced cutoff from arbitrary finite prime sets. M56340 18–35 calls five arithmetic inputs for an error $C\ell^{2c+8}/m$. M62381 21–49 uses a further scale input, $\lceil\sqrt x\rceil$ and positive exponent slack. M98999 46–107 splits off the omitted tail and then the displacement. Their two costs are at most $12\log(4)X/Z$ and $12\log(4)(X-x')/x'$. In (1) the lower endpoint instead balances a quadratic omission error and $1/B$. Its separate costs are (4) and a signed integral. Neither archive was compared bytewise to its mirror or replayed here.
* For a different local-to-global argument see [Xiaoyu Chen and Kuikui Liu, Lemma 3.1 and proof of Theorem 1.2, pp. 6–7](https://arxiv.org/pdf/2609.19514#page=6). They expand a squared sum of local projection differences, control cross terms on two-coordinate fibers, then average and use an influence matrix. Their two-variable proof first treats an arithmetic mean and rescales the two parts of a linear function. Here the gain lies in the one-coordinate projections themselves. The mask change in (4) avoids a global influence norm for the nearby terms.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src

The open estimate is an upper on the remaining signed integral of (5) in (1) at each fixed large coupling. No matched continuum construction, vacuum uniqueness or physical gap is inferred.
