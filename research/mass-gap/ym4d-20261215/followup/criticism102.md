# EC102. An interior threshold for independent omissions

20 December 2026 UTC. Same-lineage working argument by the OpenAI GPT-6.3 Astra max criticism worker. Uses [AM101](all101.md), [the handoff](sources101.md), [ES100](entropy100.md) and [NL99](control99.md). No framework or empirical premises. Independent verification open.

## 1. A weaker sufficient test on the actual Wilson law

At fixed $\beta>0$ use the ordinary isotropic SU(2) circle, probability Haar, half trace, $V=s^3$, $B$ even and $0\le u\le\beta$. Let $K$ independently retain each of $3V$ opposite links with probability $q=1-p$ and $M_p=(K,Z_K)$. Set
$$
 f(p)=V^{-1}I(G;Z\mid U_u,M_p),\qquad
 A_D(q)=V^{-1}E_K\{h(Z_K\mid D)-|K|h(W)\},
$$
where $h$ here denotes differential entropy and $W$ is one link's observation noise. Each $A_D$ for $D=G,U_u$ is concave. Its derivative is the sum divided by $V$ of the one-link conditional entropies minus noise entropy over the other retained coordinates. Its second derivative sums **negative** pairwise conditional informations. These formulas follow by differentiating the independent selection probabilities, one at a time. Slopes are in $[0,6\beta]$ by conditioning on the history for the lower bound and comparing each Gaussian of mean length at most $2\sqrt\beta$ in noise units with centered noise for the upper. The bridge through $G$ gives
$$
 f(p)=f(1)-A_{U_u}(q)+A_G(q),\qquad
 0\le f'\le 6\beta,\qquad \operatorname{Var}_{[0,1]} f'\le12\beta.        \tag{1}
$$
Here Var is total variation. The first derivative of $f$ is the sum divided by $V$ of $I(G;Z_e\mid U_u,Z_{K\setminus\{e\}})$ averaged over the other choices. All conditioning at this step excludes already omitted data.

For each $p_0<1$, it suffices to have a nonnegative $a\in L^1[0,p_0]$, allowed to depend on $\beta,u,p_0$, with
$$
 \limsup_{B\to\infty}\limsup_{s\to\infty}
              [f'(p)-a(p) f(p)]\le0 \quad\text{for a.e. }p\in[0,p_0]. \tag{2}
$$
Indeed the positive part is at most $6\beta$. Two applications of reverse Fatou make its integral vanish. Multiply the differential inequality with this integral error by $\exp(-\int_0^p a)$ and use $f(0)=0$. Now $f(1)-f(p_0)\le6\beta(1-p_0)$, so take $p_0\uparrow1$ **after** the two limits. With (2) for arbitrarily small fixed $u>0$, use $I(U_u;Z)/V\le6u$ and ES100 (1) and only then take $u\downarrow0$. This gives zero residual density. No estimate (2) on the isotropic law is proved here.

## 2. A different spatial action with the same temporal Wilson law

Fix $\beta>0$. Keep every temporal Wilson interaction, gauge projection, probability Haar, all links and the Gaussian observations. There are smooth strictly positive gauge-invariant spatial weights, invariant under every spatial translation and cubic symmetry, with uniformly bounded one-link log derivatives. They depend on the side, are **nonlocal**, and replace the Wilson spatial action. For $s=4l$, $n=l^3=V/64$, these have, in the order space first then even $B\to\infty$,
$$
 \frac{h_B}{n}\longrightarrow r>0,\qquad
 \frac{F(p)}{n}\longrightarrow [r-J_u(1-p)]_+,
 \quad F(p)=Vf(p),\quad h_B=\log\operatorname{Tr}(T/\|T\|)^B.       \tag{3}
$$
Convergence means the iterated limsup of absolute differences is zero. It holds on one sequence of weights for both $u=0$ and one fixed $u>0$. The function $J_u$ is a polynomial, $J_u(0)<r<J_u(1)$ and $J'_u(q)>0$ for $0<q<1$. At every interior $p$ except the unique threshold $p_*$, $F'(p)/n$ also tends to the derivative of (3). Thus (2) fails even with locally integrable coefficients on an interval spanning $p_*$. The limiting ratio of derivative to loss as $p$ decreases to $p_*$ from above is asymptotic to $1/(p-p_*)$. All small-omission limiting losses vanish in this example.

### Symmetrizing the spatial weight

Use NL99's $n$ cells of side four, each with two disjoint unit plaquettes in the 12 plane at heights zero and two. With $h=1-\operatorname{Re} U_\square$, assign half weights $b_j=\exp(-j\beta h/2)$ with strengths $(1,2)$ or $(2,1)$ according to a sign in each cell. For each of $m=\lfloor e^{rn}\rfloor$ independently sampled fair sign strings include every spatial translate and signed permutation of axes. A label $i$ specifies string and symmetry, $b_i$ is its product of half weights, and the full row weight is $\sum_i b_i^2$. Each single-link log derivative is a weighted average of uniformly bounded derivatives. The label count $m'$ has $\log m'=rn+O(\log n)$.

For small $r$ one can fix these strings so all distinct labels with the same active plaquette set disagree on at least $n/4$ of the $2n$ strengths. For distinct strings the expected count is $n$. For two images of the same string consider the relative symmetry on the grid of plaquette centers of sizes $l,l,2l$. A nonidentity symmetry preserving that set fixes at most $O(l^2)$ centers. Indeed some coordinate is translated, reflected or exchanged, imposing at least one nontrivial equation with at most two solutions in one coordinate for fixed others. At any moved center the two strengths are independent or opposite members of one pair. The expected count is at least $n-O(l^2)$. This covers normal translations by two that re-pair adjacent cells. A sign change alters at most four indicators. Exposing at most $2n$ independent signs, the centered conditional expectation increments lie in $[-4,4]$, so their conditional exponential moments are at most $\cosh(4t)\le e^{8t^2}$ by convexity. This gives failure $e^{-cn}$ per pair and a union bound for small $r$.

Write $C$ for NL99's all-edge convolution before the projection, $\Lambda$ for the common diagonal top of $b_i C b_i$ and $D_i=C^{1/2}b_i^2 C^{1/2}/\Lambda$. Each $D_i$ is a tensor product of positive contractions of norm one, one per active plaquette and one per spectator edge. For $i\ne j$,
$$
  \|b_i C b_j\|/\Lambda=\|D_i^{1/2}D_j^{1/2}\|\le e^{-cn}.         \tag{4}
$$
The equality follows from polar decomposition. The norm on the right increases if either positive contraction increases in operator order, by squaring with the other one outside. Thus whole factors may be replaced by identities for upper bounds.

For common support retain just disagreeing plaquettes. On each, the top lines of $D$ at strengths 1 and 2 are distinct. They are spanned by $C_4^{1/2} b_j\psi_j$ for the corresponding single-plaquette Perron vectors of $b_j C_4 b_j$ and four-link convolution $C_4$. Coincidence would make $b_j\psi_j$ proportional by injectivity, forcing the squared half weights proportional by the two eigen-equations. For different supports every plaquette of $i$ has an edge that is a spectator of $j$. For different normals use an edge parallel to the second normal. For a different normal-coordinate parity all edges work. For different offsets modulo four in a tangential coordinate use the edge in that direction. Keep each such plaquette in $i$ and one matching spectator per plaquette in $j$. The spectator top is constant on its edge. The plaquette top cannot be constant in this edge. It is gauge invariant, so independence of that edge would make the remaining tree function constant. A constant top would give $C_4^{1/2} b_j^2$ applied to the constant function constant, impossible by injectivity and preservation of the constant line. Compactness of the active factor gives a strict norm loss for every retained pair since there is no common maximizing vector. Only finitely many types occur. Multiplication over disjoint pairs proves (4).

NL99 §§2–3 now apply with $m'$ labels. For clarity, expand the row weights around time, moving the sole gauge twist onto an unobserved step. A constant path has trace divided by $\Lambda^B$ within $\exp(\pm n\epsilon_B)$, $\epsilon_B=C_\beta e^{-c_\beta B}$, uniformly in twist. Powers of each normalized compact diagonal factor converge to its twist-invariant Perron projection exponentially in trace norm. For $k>0$ changes, use (4) on them and trace norm on the longest diagonal run if $k$ is bounded. If $k$ exceeds a sufficiently large fixed constant, use trace norm $\le C_\beta^n$ on one step and (4) on the other changes. For large $B$ this costs at most $e^{-cnk}$ after decreasing $c$. The count is at most $m'\binom Bk (m')^k$. Choosing $r$ smaller if needed, the probability of a change is $e^{-\Omega(n)}$ for fixed large $B$ and also $B=n^2$ rounded up to even. At this latter period the trace upper gives $0\le\log(\|T\|/\Lambda)=O(1/n)$, using the gauge-invariant positive product trial for the lower bound. This proves the first limit in (3).

Let $L$ be the constant label, or $\bot$ on a change. Conditional on no change its law is within $\exp(\pm n\epsilon_B)$ of uniform, increasing constants freely. Given a constant label the joint law of $G,Z$ is within the same factors of the product stationary experiment of NL99 (5). This uses the two long arcs, peeling off one bounded kernel at each end for uniform Perron convergence and integrating the common twist only after taking the bounds. The product has independent seams and cells given the label. Bridges and independent masks preserve these comparisons. In particular $I(G;Z\mid L)/n\to0$ since the comparison divergence is at most $n\epsilon_B$ and the changing paths cost at most $6\beta V$ conditionally by Gaussian capacity.

### The limiting information

In one stationary cell let $J_u(q)$ be the information of a fair sign in the starting $U_u$ and opposite $(K,Z_K)$ on the eight active links. The two seams are independent given the sign. The two sign laws on the full opposite seam differ by NL99 §3 and are exchanged by swapping plaquettes. Thus $J_u(1)\ge J_0(1)>0$. Choose $r<J_0(1)$ meeting all earlier restrictions and one fixed $0<u<\min(\beta,r/16)$, so $J_u(0)\le16u<r$. The subset formula gives a polynomial. All marginal information increments are nonnegative, some strictly positive between the empty and full sets, hence the derivative is strictly positive inside.

Write $Y=(U_u,M_p)$. We claim
$$
                    H(L\mid Y)/n\longrightarrow[r-J_u(q)]_+.       \tag{5}
$$
Reveal the symmetry at cost $O(\log n)$, and work conditional on no change. Undo the symmetry. Write $Q_i$ for the stationary product given the string and $Q_*$ for the product of fair mixtures in the active cells with the same spectator laws. For each fixed sign, the one-cell information density $\iota=\log(dQ_{\rm sign}/dQ_{\rm mix})$ has mean $J_u(q)$ by exchange symmetry. It is bounded above by $\log 2$ and $P(\iota<-t)\le e^{-t}$ by integration. Hence under $Q_i$ the log density against $Q_*$ has exponentially small upper and lower tails beyond any fixed error times $n$, by the exponential moment bound on independent summands. Under the actual conditional law $P_i$ the upper tail still vanishes for $B$ large at that error. Thus $D(P_i\Vert Q_*)\le n(\epsilon_B+J_u(q)+o(1))$ in the iterated limit, by adding $D(P_i\Vert Q_i)$ and using the upper bound on the log density. Averaging bounds the information of the string. Its prior entropy is at least $\log m-O(n\epsilon_B)$ even given the symmetry. This proves the lower bound.

For the reverse choose $0<t<\min(r,J_u(q))$. Give also the bin in a fixed partition of the $m$ indices into consecutive groups, all except possibly the last of size $\lfloor e^{nt}\rfloor$, costing at most $n(r-t)+o(n)$. Within a bin, decode the unique string with log density against $Q_*$ above $n(t+J_u(q))/2$. Averaged over random strings and a uniform index in the stationary experiment, failure is exponentially small. The true string uses the preceding lower-tail bound. Each competitor is independent of the output and its likelihood ratio has mean one over its random signs. Apply Markov and sum over competitors. By another Markov bound choose deterministic strings with exponentially small average failure, simultaneously with separation. One sequence works for both $u$ values, all rational $q,t$ in this test and endpoints by imposing the first finitely many conditions in an enumeration with that number increasing sufficiently slowly. The actual average error is at most the stationary one times $\exp(O(n\epsilon_B))$, still vanishing for each test at large fixed $B$. Exposing the error indicator costs at most $\log2$ plus the error probability times $\log m$ for residual entropy. Let $t$ increase to the minimum. Monotonicity in $q$ and continuity of $J_u$ extend (5) everywhere. The negligible event $L=\bot$ changes the normalized bounds by $o(1)$.

The same conclusion for $u=0,q=1$ gives $H(L\mid Z)/n\to0$ and likewise for $G$ by seam symmetry. By chain rule
$$
 H(L\mid Y)-H(L\mid Z)-H(L\mid G)
 \le F(p)\le H(L\mid Y)+I(G;Z\mid L).
$$
The upper uses the bridge and the independent mask, so $I(G;Z\mid Y,L)\le I(G;Z\mid L)$. This proves (3).

### Derivatives

Both concave functions in (1) have pointwise limits here. For $A_G$, insert $L$ into the conditioning at cost at most $H(L\mid G)/V$. Conditional on a constant label the average divergence of the law of $Z_K$ given $G,K$ from the corresponding stationary product given $K$ is at most $n\epsilon_B$ by the chain rule. Its cross entropy against that product, averaged over masks, differs from stationary entropy by $O(n\sqrt{\epsilon_B})$. Indeed the negative log product density is a sum of independent cell terms under the reference including the masks. Each has a uniform exponential moment near zero, since the Gaussian means are bounded and each cell contains a bounded number of links. For the centered sum $S$ this gives $\log E e^{\pm t S}\le Cnt^2$ for small $t$. The entropy inequality $t|E_P S|\le D(P\Vert Q)+Cnt^2$ with $t=\sqrt{\epsilon_B}$ proves the claim. Stationary averaged entropy per cell is a polynomial in $q$, the same for both signs and all symmetries. The change event is negligible by the noise-subtracted capacity bound. Thus $A_G$ has a polynomial limit, and (1),(3) give the other limit. At differentiability points of each limit, the two fixed secant slopes trapping its finite derivative converge in the stated order and then the secant widths may shrink. This proves the derivative assertion without differentiating a limiting error term.

## 3. Scope and controls

The threshold uses spatial weights coupling distant cells even after symmetrization. It rules out (2) from the listed temporal, symmetry and smoothness properties. The issue for the genuine spatial plaquettes remains open. A vanishing density would still allow the slow line of [CL101](critic101-local.md). At finite side $h_B$ controls a positive nonvacuum ratio $\rho$ only through $\rho^B\le e^{h_B}-1$. A probe supported on a single line gives its same energy $-a^{-1}\log\rho$ in every successive log ratio with nonzero overlap, after arbitrary waits. [GA30](activation30.md) instead tests matched local products at $aB\sim C_*\log L$ with $h_B\le L^{\delta+o(1)}$, $\delta<1$. A tensor two-level mode of physical energy $L^{-2}$ adds at most $\log2$ there. For a gapped free Bose control with energies $\sqrt{m^2+|2\pi j/L|^2}$, $m>0$, the bound $E_j\ge(m+|2\pi j/L|)/\sqrt2$ yields $h_B\le C e^{-maB/\sqrt2}(1+L/(aB))^3$ for large $aB$, enough at large $C_*$. The zero-mode-removed massless control contributes at least $c(L/(aB))^3$ by counting modes below $1/(aB)$. Both have vanishing long-period density. No physical edge, matching, or uniqueness follows here.

Searches for erasure threshold entropy on main and in open PRs gave no matching Wilson argument. For the decoding device compare [Shannon's achievability bound, MIT 6.441, Theorem 15.1](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/83c18c0b0ff3d650e8734b7bc678a2fd_MIT6_441S16_chapter_15.pdf#page=3) and for related threshold questions [Cyril Méasson, Andrea Montanari, Tom Richardson and Rüdiger Urbanke](https://arxiv.org/abs/cs/0511039). The estimates here use the direct arguments above. No novelty or formal verification claimed.

[Exact checks](criticism102.py) and [output](CRITICISM102.txt) exercise both signs of the omission curvature, all support classes modulo four and alignments of the side-16 plaquette grid. They do not verify the SU(2) estimates or the limits.
