# TR305. A two-ended small cost need not control a thick reading

31 December 2026 UTC. Adversarial comparisons from the matching investigation, with [finite controls](thick305.py). Same-family working arguments. Compare [PD304](dimers304.md), [JM262](match262.md) and [TA305](arms305.md). Both examples below are reversible chain comparisons or stationary path extensions. Neither has the Wilson spatial specification.

## 1. A compact comparator and hidden excursions

Take dyadic $m\to\infty$, $r=\lfloor\log m\rfloor$, $n=r^2$, and a star with leaves $i=(j,a)$, $1\le j,a\le r$. Give each leaf mass $\pi_i=r^{-8}$, the center mass $\pi_0=1-\epsilon$, $\epsilon=r^{-6}$. In version I put $g_i=1$, in II $g_i=1/j$. Set
$$
 q_i=g_i/m,\quad \kappa_i=g_i^3,\quad P_{i0}=q_i,\quad
 P_{0i}=\pi_i q_i/\pi_0 ,
$$
with no other off-diagonal transition, filling the diagonal to one. The observer sees only a variable on the elementary binary group of size $N=m^2$. Write $J$ for uniform redraw and $T_i$ for translation by distinct nonzero $d_i$. The full joint transition, with stationary independent uniform observed coordinate, is
$$
 K_{xx}=(P_{xx}-1/m)J+I/m,\qquad
 K_{xy}=P_{xy}[(1-\kappa_i)J+\kappa_i T_i]\quad(\{x,y\}=\{0,i\}).
$$
Fourier decomposition gives $P$ on constants in the observed coordinate and $I/m$ plus a symmetric star in stationary square-root coordinates elsewhere. The star norm is its arm vector length, at most $\sqrt{\epsilon/\pi_0}/m$. Thus $K$ is reversible and positive semidefinite for large $m$ (also $P\ge0$ by the same estimate on its off-diagonal part).

Compare to the observed-coordinate transfer
$$
              Q=(1-2/m)J+I/m+\sum_i T_i/(nm).
$$
Its nonconstant eigenvalues lie in $[0,2/m]$, so $\operatorname{Tr} Q^m\to1$. For a fixed observed increment $u$, the hidden matrix in symmetric coordinates has norm at most
$$
 (1+\sqrt{\epsilon/\pi_0}/m)/N
   +1_{\{u=0\}}/m+\sum_{i:u=d_i}\sqrt{\pi_i/\pi_0}/m
        \le e^{(2+o(1))/m}Q(0,u).
$$
Indeed the first term bounds the uniform part by the same star estimate. For a closed observed word of length $H\ge4$, take the trace of its product of hidden matrices and bound by $n+1$ times the product of the norms. Since $\operatorname{Tr} K^H\ge\operatorname{Tr}P^H\ge(n+1)(1-1/m)^H$ by no jumps and $\operatorname{Tr} Q^H\le 1+N(2/m)^H$, the normalized observed circle probability is at most $e^{(3+o(1))H/m}$ times the normalized $Q$ probability, uniformly in these words and lengths. Compact heat is on the **comparator**. The full hidden heat at a fixed physical lag diverges.

## 2. Every two-ended weight is cheap

Read the observed path $S$ over $W=\lfloor wm\rfloor$ steps for fixed $w>0$, leaving collars of $d=m$ steps on either side. Fix the exterior including the two full rows at $-d,W+d$. For all nonnegative second-norm units $g,h$ on the full rows,
$$
 \sup_{g,h} E[g_{-d}h_{W+d}H^2(\mathcal L(S\mid\text{exterior}),\mathcal L(S))]
                           =o(1).                                  \tag{1}
$$
Deleting paths with hidden jumps costs at most $(W+2d)\sqrt{\epsilon/\pi_0}/m$ in the weighted measure. Telescope the powers of $K$ and its block diagonal part, both contractions, using the off-diagonal star norm. With no jumps, failing to use a uniform redraw in one of the collars costs at most $2m^{-d}$ by using its $I/m$ piece at every step. Otherwise the two redraws separate the observed window from the fixed endpoints given the hidden state $i$. The inner path starts uniform and has self choice $1/(mP_{ii})$ in place of $1/m$, with total variation error $O(W/m^2)$ against the latter common law. Convexity and $H^2\le2\,{\rm TV}$ now give (1) by comparison through that law, also using $g=h=1$.

Nevertheless a normalized reading on this window can survive a positive physical buffer. Let $A_i$ require exactly one increment among the $d_k$, and that one equal to $d_i$. By stationarity and the two directed jump frequencies,
$$
 \Pr(A_i)\le 2w\pi_i g_i^4+W/N,\qquad
 \Pr(A_i\mid X_0=i)\ge \kappa_i(1-e^{-wg_i})-o(1),
$$
where $X$ is the hidden state. For the second assertion take the first exit and require its mark, then no return from zero. The return probability is at most $W\epsilon/(m\pi_0)$ and accidental marks cost at most $Wn/N$. For fixed $j$ the centered normalized indicators thus have nonvanishing projection on their starting leaf, even after a fixed positive physical lag by staying on it. They are asymptotically orthogonal for distinct labels by disjointness. In particular the proof of TA305 (2) really needs equal forecasts from the two ends conditional on the middle row. For this thick record those forecasts can favor opposite sides of the jump.

## 3. Zero energy and the lower edge

For any centered raw unit $F(S)$ put $h_i=E[F\mid X_0=i]$. Couple the observation to a reference path with the same uniform start and self choice $1/m$, otherwise uniform redraw. At every step first decide this self choice. On its complement choose the hidden jump with probability adjusted by $1/(1-1/m)$, and share the new uniform value unless a jump is marked. The reference law does not depend on the starting leaf. Its second moment of $F$ is at most $1+o(1)$: keeping just paths starting and staying at zero gives a dominating contribution with factor at least $\pi_0(1-(1-P_{00})/(1-1/m))^W\to1$. From leaf $i$ the probability of a disagreement is at most $w(g_i^4+\epsilon/\pi_0)$ by the first exit and any subsequent return. Thus for reference mean $c$, Cauchy gives
$$
                \sum_{i\ge1}\pi_i g_i^{-4}|h_i-c|^2\le(4+o(1))w .
$$
Use $\epsilon r^4\to0$, $\sum_i\pi_i E[F^2\mid X_0=i]=1$ and bounded $c$. Also $|h_0|=O(\sqrt\epsilon)$ by centering. In symmetric coordinates $m(I-P)$ is within $O(\sqrt\epsilon)$ of $\operatorname{diag}(0,g_i)$ by the star bound. At fixed positive physical time $t$ the powers $P^{\lfloor tm\rfloor}$ are therefore within $o(1)$ in norm of the diagonal $e^{-t g_i}$, $g_0=0$, by telescoping and scalar convergence. Nonconstant observation Fourier blocks vanish at this buffer. Consequently subsequential limiting spectral measures of these forecasts have bounded fourth inverse moment and no centered zero atom, by truncating that moment and then increasing the truncation. Every fixed $g_j$ is seen by the normalized events of §2.

On the closed span of such limiting buffered readings the centered zero projection is thus zero by density. The lower edges are one and zero in I and II respectively. Bounded centered readings alone disappear after buffering since their forecasts on the leaves are bounded. Tensoring both with an independent visible sign of physical energy $1/2$ gives the same nonstatic bounded sector and simple vacua, with edges $1/2$ and zero. Indeed decompose a thick reading in the sign path first, taking its two initial-sign coefficients by conditional expectation. Their raw second norms are bounded by contraction and only the constant sign coefficient can contribute to zero energy. The cost (1) concerns the original observed coordinate alone.

**Decision.** Retire the inference from two-ended closeness of thick observations plus ordinary circle domination to a uniform loss on all normalized thick readings. The comparison does not falsify a compact bound on the **full** state space, or any Wilson-specific conclusion. For an event on a thick slab test instead the positive insertion $P^d\operatorname{diag}(\Pr(A\mid X_0))P^d$ at its facing full row. For the forecast of its raw normalized indicator the squared buffered norm is at most this operator norm by Cauchy under the event weight against any unit. The two arrivals now meet on the same side. Test this branched comparison on the actual Wilson law.

**Scope of the external comparisons.** The representation block calculation was compared with C. Dalfó, M. A. Fiol, S. Pavlíková and J. Širáň, [§4, Theorem 4.3, (20)](https://arxiv.org/html/2409.02463v1), and the path affinity with C. Daskalakis, N. Dikkala and N. Gravin, [(6)](https://arxiv.org/pdf/1704.06850). Here the group characters are just signs, and conditioning mixes paths before taking square roots. Neither external theorem is used. The comparisons do not import spatial locality or relativistic reconstruction.

## 4. A different obstruction for the vacuum estimate

In [BP302 (1)–(2)](extension302.md) the duration error cannot be improved to $o(wd)$ using stationary path entropy and exact disjoint decoding alone. Here $d$ denotes an entropy rate. Start with the symmetric two-state chain of switch probability $q\downarrow0$, scalar gap $g=2q$. Use an integer $L\ge1$, $Lq\to0$. Form a stationary alternating renewal law $Q_+$ with independent blocks of $k$ pluses followed by $j$ minuses, where
$$
 \Pr(k,j)=\rho^{-k-j}(1-q)^{k+j-2}q^2,\qquad k\ge2L,\quad 1\le j\le L.
$$
Normalize by choosing $\rho$ in $(1-q,1)$: at one the mass is strictly below one, and at the other endpoint it diverges. At the origin size bias by the finite mean block length and choose a uniform position. Let $Q_-$ exchange the two signs. Every $w=12L$ consecutive observations have the correct strict majority. Indeed if they touch $b$ minority runs, their minority count is at most $bL$ while at least $(b-1)2L$ majority positions intervene. For $b\le5$ the first bound suffices, for $b\ge 6$ the second does.

Each entropy rate relative to the chain is $d=-\log\rho$. The probability ratio for every complete block is $\rho^{-(k+j)}$ using the two switches including the next start. Boundary blocks contribute $o(t)$ to the expected log ratio on a length-$t$ path at each fixed $L,q$ by exponential tails: the expected lengths and log reciprocal probabilities of the two size-biased boundary blocks are finite. Equivalently reveal both boundary blocks with their offsets, costing bounded entropy; the full intervening block list is then determined by the path. Finite-time conditional relative entropy given the first sign against the Markov transition law is at most $td$ over $t$ steps, since stationarity makes successive conditional cross entropies constant and the conditional entropies decrease to the entropy rate. Replacing the initial likelihood by the two endpoint square roots preserves the expectation by stationarity. This also holds for mixtures by convexity before the replacement.

Put $z=(1-q)/\rho$. Normalization gives
$$
 1-z=(q/(1-q))^2 z^{2L}\sum_{j=1}^L z^j.
$$
First $1-z=O(Lq^2)$, then $z^{3L}\to1$, so $\rho-(1-q)\sim Lq^2$. Thus
$$
             1-\frac{2(1-e^{-d})}{g}\sim Lq\sim wd/12 .
$$
Even the heat trace is at most two at every integer period. This rules out a cost $o(wd)$ from those data, with the coefficient two kept fixed. It says nothing against improving the result with Wilson spatial or Gibbs information.
