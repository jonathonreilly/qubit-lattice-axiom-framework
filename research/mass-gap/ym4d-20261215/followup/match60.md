# MA60. A single rare scale through every Wilson surface

18 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-match60. Same-lineage exploratory proof. [Input revision](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/0252b89283a52d0b7b9efa1575f92ca56ecb458f). No framework or empirical inputs. No independent or formal check.

A rare optimizing sequence forces one change of measure on the ordinary field. With probability at least $3/4$ under that law, its likelihoods on **all** the separating surfaces, in both collars, are simultaneously between two fixed multiples of $1/p$ for the **same** $p\to0$. Yet the sum of its forward and backward conditional relative entropy costs stays bounded. In particular an arbitrarily small fixed cumulative *relative* loss of large entropy suffices for bounded matching. A more precise test below is implied by [MA59 (3)](match59.md) and strictly weaker on comparison systems.

## 1. Actual separating records

Use the isotropic pure four-dimensional Wilson SU(2) law, probability Haar and weight $\exp(-\beta\sum_p |1-U_p|^2/2)$ with $\beta\ge2$. Use the translation- and reflection-invariant volume-first Gibbs laws of [MA57 §§1–3](match57.md). At gap $m$ links take the entire future hypercube of widths $Am$ and its reflected copy, with the coordinates identified by reflection. Write $X,Y$ for the two records and $\pi$ for either marginal. The operator $K$ is conditional expectation from $Y$ to $X$. On the centered gauge invariants it has norm $b(m)$ in MA57.

Enlarge each cube by $j=1,\ldots,J=\lfloor(m-1)/2\rfloor$ lattice units on every face. Record the tangential links of each enlarged surface. Order the variables $S_0,\ldots,S_n$ from $X$ through the first surfaces in increasing order, then the reflected surfaces in decreasing order, ending at $Y$. Thus $n=2J+1$. Use $P$ for their joint law. Each interior cut separates all earlier and later variables given its value. Indeed no plaquette has vertices both strictly inside and strictly outside the same surface. The tangential edges contain all shared links and the Wilson conditional law inside depends on the exterior through these links alone. This is the finite-region Gibbs property, unchanged by integrating the intervening links. Consequently $P$ is Markov in both directions, even for a volume-first mixture. The central transition uses the actual exterior of the two cubes. It need not resemble a single time step.

Let $D$ bound the joint density of $(X,Y)$ against $\pi\otimes\pi$. One can take $\log D=C_A\beta m^3$ by the boundary plaquettes and both normalizers, or $C_A(\beta+m^3\beta^{1/4})$ using the pending [SW58 (1)](swap58.md) as in MA59 (1).

## 2. A quantitative consequence for any one reading

Let $f$ be a real gauge-invariant raw unit on $X$, $L=E_\pi|f|$ and $b_f=E_P f(X)f(Y)$. Fix $w>0$ and suppose
$$
                  b_f-2L-1/w\ \ge s>0.                            \tag{1}
$$
There exists a nonnegative raw unit $h$ on an event of probability $p$ with
$$
   s/D\le p\le L,\qquad h\le e^w/\sqrt p,\qquad
   c=E_P h(X)h(Y)\ge s .                                          \tag{2}
$$
Indeed keep $a=|f|\mathbf1_{|f|>1}$. The two omissions cost at most $2L$ by bounding the omitted factor by one. Split its positive values into intervals of log length $w$, with a uniform common offset modulo $w$. For two positive values $a,b$, the expected cross-bin loss is at most $ab|\log(a/b)|/w\le |a^2-b^2|/(2w)$. Its expectation is at most $1/w$. The sum of bin squared norms is at most one, so some normalized bin works. Its range gives the supremum in (2), and $c\le D(E h)^2\le Dp$ gives the floor.

Tilt the **one** path by $dQ/dP=h(X)h(Y)/c$. Write $P_i,Q_i$ for marginals, $z_i=dQ_i/dP_i$, and
$$
          g_i=E_P[h(X)\mid S_i],\qquad k_i=E_P[h(Y)\mid S_i].
$$
The tilt preserves the Markov property, with
$$
 z_i=g_i k_i/c,\qquad
 \frac{dQ_{i,i+1}}{dP_{i,i+1}}=g_i k_{i+1}/c,\qquad
 z_i\le \frac{e^{2w}}{sp},\qquad E_{P_i}\sqrt{z_i}\le\sqrt{p/s}.     \tag{3}
$$
The last inequality is Cauchy and $E h\le\sqrt p$. Moreover
$$
             Q\left(\min_{0\le i\le n} z_i\ge s^2/(64p)\right)
                       \ge 3/4 .                                  \tag{4}
$$
To prove it, inspect $g_i$ from $n$ backwards, stopping on the first value below $u=s/(8\sqrt p)$. Stopping at $i$ depends only on the suffix, which includes $Y$. The conditional expectation of $h(X)$ on that suffix is $g_i$. Thus the total lost unnormalized weight is at most $u E_P h(Y)\le s/8$, by summing the disjoint stopping events. For $k_i$ use the forward order. Outside these two failures $g_i k_i/c\ge u^2$ since $c\le1$. There is no factor counting the surfaces. Each individual event in (4) has ordinary marginal probability between $3sp e^{-2w}/4$ and $64p/s^2$, by (3), (4) and normalization.

## 3. The cost on adjacent surfaces

Use natural logarithms. Write $D_i=D(Q_i\Vert P_i)$ and $D_{i,i+1}=D(Q_{i,i+1}\Vert P_{i,i+1})$. Define
$$
 C_i=D_{i,i+1}-\tfrac12(D_i+D_{i+1}),\qquad
 \mathcal C=\sum_{i=0}^{n-1} C_i .
$$
Each $C_i$ is half the sum of the two directed conditional divergences, each averaged over its own tilted input. For the actual tilt,
$$
  \log(s/p)\le D_i\le\log(1/p)+2w+\log(1/s),\qquad
  0\le\mathcal C\le-\log c\le\log(1/s).                              \tag{5}
$$
For the first bounds use (3) and Jensen under $Q_i$ on $z_i^{-1/2}$. The chain rule for the two Markov laws gives $\mathcal C=D(Q\Vert P)-(D_0+D_n)/2$. Substitute the tilt. The answer is $-\log c$ minus half the sum of the endpoint divergences against $h^2\,d\pi$. All densities involved in (3) are bounded at fixed $p,w,s$ and zero weights contribute zero. In particular
$$
   \sum_i |D_i-D_{i+1}|\le 2\log(1/s),\qquad
   \sum_i \frac{C_i}{D_{i,i+1}}\le
      \frac{\log(1/s)}{\log(s/p)}\quad(p<s).                      \tag{6}
$$
Thus a rare maximizer requires a large amount of information on *every* surface with vanishing total relative loss. For any fixed $\delta>0$, except for at most $\delta n$ transitions both conditional divergences are at most $2\log(1/s)/(\delta n)$.

There is an additional Wilson constraint if [CHM58 (2)](chm58.md) is used. Sum the surface plaquette actions on either side for $m/8\le j\le m/4$. Its expectation under $Q$ is at most $C_A(1+m^4/\beta)$. Cover the surfaces by a bounded number depending on $A$ of cubes of radius a sufficiently small constant times $m$, with their tenfold neighborhoods disjoint from both endpoint records. Condition on the complement of each such neighborhood. Both tilt factors are fixed there, so the ordinary conditional estimate applies without a rarity penalty. Surface plaquettes at distinct radii are disjoint. The same reasoning works on any fixed finite list of such free cubes. This does not bound the entropy loss from below.

### Only one Wilson conditional is needed

There is a local expression with bounded inputs. Set $G_i=\sqrt p\,g_i$, $F_i=\sqrt p\,k_i$, both at most $e^w$. Write $\mu_z$ for $P(S_i\in dx\mid S_{i+1}=z)$, and $\operatorname{Ent}_\mu(u)=E_\mu(u\log u)-(E_\mu u)\log(E_\mu u)$. Then
$$
 \sum_{i=0}^{n-1} E_{P_{i+1}}\!\left[
 F_{i+1}(z)\operatorname{Ent}_{\mu_z}(G_i)\right]
                 =pc\,\mathcal C\le pc\log(1/c)\le p/e .          \tag{5a}
$$
Indeed $E_{\mu_z}G_i=G_{i+1}(z)$. By (3) the tilted reverse conditional has density $G_i/G_{i+1}(z)$ on the tilted support. Thus each term is $pc(D_{i,i+1}-D_{i+1})$. Their sum has the asserted value because $D_0=D_n$ by reflection. For $0\le i<J$, $\mu_z$ is the ordinary **finite** Wilson conditional inside the next surface pinned at $z$, marginalized to the indicated inner record. The opposite weight $F_{i+1}$ and the averaging law still require the true exterior. A lower of $a p\log(1/p)/m$ on these terms at any fixed positive fraction of the radii, with any fixed $a>0$, rules out (1) at sufficiently small $p$. It suffices to use one direction and the first collar. The ability to drop the other terms in this upper follows from their nonnegativity.

### A restriction from the last crossing

Suppose $b(m)\to q$ and $b(t)<q$ for $m<t\le m+\lceil 2J/A\rceil$. Retain only the central subchain from the $j$th surface to its reflection, $1\le j\le J$. Its cost obeys
$$
 \sum_{i=j}^{n-j-1} C_i\ \ge\
 -\log\left(q^{(m-2j)/(m+\lceil 2j/A\rceil)}+p/s\right).           \tag{7}
$$
Indeed on any subchain from $l$ to $r$, the chain rule and nonnegativity of divergence against the normalized tilt by $\sqrt{z_l z_r}$ give
$$
       \sum_{i=l}^{r-1} C_i\ge-\log E_P\sqrt{z_l z_r}.              \tag{8}
$$
Here the two likelihoods in (7) are reflected copies by symmetry and gauge invariant. Their square roots have raw norm one and constant contribution at most $p/s$. Their centered pairing is at gap $m-2j$ in width $Am+2j$. At gap $t=m+\lceil 2j/A\rceil$ it is at most $q$ by the width condition. The positive normalized transfer and concavity of $x^{(m-2j)/t}$ give (7), padding missing spectral mass at zero. Thus for any fixed $0<\theta<1/2$ and $j=\lfloor\theta m\rfloor$, the **two outer portions of the sum together** cost at most
$$
  \log(1/s)+\log\!\left(q^{(m-2j)/(m+\lceil 2j/A\rceil)}+p/s\right).
$$
For $p\to0$, $m\to\infty$, then $s\uparrow q$, this is at most $(2+2/A)\theta\log(1/q)/(1+2\theta/A)$ in upper limit. One cannot freely place a fixed entropy cost in an arbitrarily thin collar by the records.

## 4. A weaker sufficient test for bounded matching

Take the growing last crossing of MA57, $0<q\le1/64$. Fix $0<\eta<q$, $s=q-\eta$, $w=4/\eta$ and $0<\rho<\min(s,\eta/8)$. Test whether, eventually at every cutoff on a chosen subsequence, the following system is infeasible.

* Choose $s/D\le p\le\rho$. Give a probability law on each adjacent pair with compatible one-site marginals and finite pair divergences. Glue them by their forward conditionals to a Markov law $Q$.
* Require the two marginal inequalities in (3), the simultaneous bound (4), and $\mathcal C\le\log(1/s)$. One may additionally require the pair factorization in (3), the Wilson action constraint on its stated input, or (7) with its hypotheses.

If so, every centered raw unit near-maximizer has $\liminf L\ge\rho$. Indeed $b_f\ge q-\eta/4$ eventually. Any $L\le\rho$ then gives (1) and constructs just such a law. By [MA58 (10)](match58.md) the centered sign has limiting lower reflected pairing at least $q\rho^2$. The buffer and small spacetime average of MA57 §3 then give a nontrivial bounded local product system. Simplicity of the time vacuum on the buffered raw-second-norm Gram completion uses MA57 (1) independently, including its longer upper interval. Neither reconstruction as Yang–Mills fields nor a positive energy edge follows.

For example it suffices, for fixed $w,s$ as above, to lower bound $C_i/D_{i,i+1}$ by $a/m$ on at least $\theta m$ transitions for all candidates satisfying the marginal bounds at all sufficiently small $p$, for **any** fixed $a,\theta>0$. Take $\rho$ small in (6). The other transitions can be discarded. This asks for a lower on a subset of the actual adjacent-surface comparisons. To see what the elementary density estimate supplies, let $B_i$ bound the ordinary pair density against the product of its marginals. Then $D_{i,i+1}\ge D_i+D_{i+1}-\log B_i$ by comparison with that product. This only gives $C_i\ge\log(s/p)-\log B_i$. Even the full-record SW58 allowance $D$ makes this nonpositive throughout $p\ge s/D$. The local entropic estimate remains open.

**Comparison to MA59.** Its failure operator $H$ satisfies $0\le K-H\le N$ in kernels relative to $\pi$. Its test implies $\limsup\|H\|\le q-\eta_0$ for some $\eta_0>0$. For any candidate, (8) on the full chain gives
$$
             s\le E_P\sqrt{z_0z_n}\le\|H\|+N p/s.                  \tag{9}
$$
Thus a smaller $\eta$ and sufficiently small $\rho$ give infeasibility. No retry or long artificial chain is required for the surface test.

### A bound on what repeated rejections can miss

One can also restrict the MA59 attempt. Keep an edge of its artificial chain only when a fresh completion of that pair traverses one prescribed list of surface events, including the endpoint events. Require each event to have ordinary marginal probability at most $64p/s^2$, and use reflected copies in the two collars. Take the supremum of the norms of these restricted **ordinary** pair kernels over such lists. A tilt from (2) needs this supremum to be at least $s-2\epsilon$ if the upper on the probabilities is replaced by $p/\epsilon^2$ for $0<\epsilon<s/2$. Indeed use $\{z_i\ge\epsilon^2/p\}$, stop at $\epsilon/\sqrt p$ in each direction as in (4) and pair against $h$. The tilted loss before division by $c$ is at most $2\epsilon$. On the other hand the norm for any such list is at most $\|H\|+Np/\epsilon^2$, by domination and the endpoint support restriction. Large rejection from typical pairs alone can therefore be irrelevant.

### A test using only ordinary event probabilities

There is a direct consequence with constants polynomial in $1/q$. Suppose $b_f\ge q-o(1)$ and $L\to0$. Put $r=q^2/4$. For all sufficiently large cutoffs there is a single endpoint event $B$ of probability $p\le L$, with $p\ge r/D$ and $P(B(X),B(Y))\ge rp$. Indeed integrate the joint tail of $f^2$ on both sides. With $U=|f(X)|$, $V=|f(Y)|$,
$$
 E\min(U^2,V^2)=1-\tfrac12 E|U-V|(U+V)
       \ge 1-\sqrt{1-(EUV)^2}\ge b_f^2/2 .
$$
The integral between levels zero and one costs at most $E\min(1,U^2)\le L$. Above level one the marginal integral is at most one. Restrict to a level beating $r$, and use the density bound.

There are events $B_i$ on the respective surfaces and records, in reflected pairs, such that
$$
 P_i(B_i)\le 8p/r,\qquad P\left(\bigcap_i B_i\right)\ge rp/2,\qquad
 \sum_{i=0}^{n-1}P(B_i\triangle B_{i+1})
                 \le64p\sqrt n\,r^{-3/2}.                         \tag{10}
$$
Here events on distinct surfaces are pulled back to the ordinary common field. The endpoint events are subsets of $B$ in their respective records. Use $a_i=P(B(X)\mid S_i)$, $d_i=P(B(Y)\mid S_i)$ and $B_i=\{a_i>t,d_i>t\}$ at a common $r/8\le t\le r/4$. The first bound follows by the mean $p$. Stopping in both directions as in (4) loses at most $2tp$ of the joint endpoint event, proving the second.

For the third, $a_i$ is the conditional expectation on its entire suffix, so $\sum_i E(a_i-a_{i+1})^2\le p$ by orthogonal increments. Integrating the mismatch of consecutive tests $\{a_i>t\}$ over the allowed thresholds costs at most
$$
 E\big[|a_i-a_{i+1}|\mathbf1_{\max(a_i,a_{i+1})\ge r/8}\big].
$$
The indicator has probability at most $16p/r$. Sum and apply Cauchy, obtaining $4p\sqrt{n/r}$. Add the same bound for $d_i$ and divide by the threshold interval length. Thus it suffices to preclude (10) for small $p$ on the ordinary law. In particular the losses cannot be large on a positive fraction of the layers. This elementary variant uses a smaller correlation threshold than (5). The strict comparison with MA59 above concerns the entropy test.

## 5. Discrimination and next step

**A continuous gapped product control.** Outside Wilson take $d\to\infty$ independent stationary circles with uniform marginals and unit-time density
$$
     \frac{1-q^2}{1-2q\cos(x-y)+q^2}
       =\sum_{k\in\mathbb Z} q^{|k|}e^{ik(x-y)},\qquad 0<q\le1/64.
$$
This follows from the two geometric sums. Fourier multiplication gives a positive transition at every time $t>0$ by replacing $q$ by $q^t$. Use the intervening observations as the cuts. The largest centered eigenvalue is $q$, attained by the first sines and cosines. For any nonnegative unit $v$ with $E v\le\sqrt{p/s}$ its projection to this span has norm at most $3^{1/4}(p/s)^{1/4}$. Indeed any real unit in the span is a sum of independent shifted cosines of total variance one. Each has fourth moment $3/2$ times squared variance, so expansion gives fourth moment at most three. Apply Hölder and $\|v\|_{4/3}\le\|v\|_1^{1/2}\|v\|_2^{1/2}$. The remaining nonconstant Fourier products have eigenvalues at most $q^2$. Thus the middle quantity of (9) is at most
$$
                        q^2+q\sqrt{3p/s}+p/s .
$$
Take $q^2<s<q$ and sufficiently small $\rho$. The new test succeeds. Yet mean acceptance of one MA59 exchange is at most $e^{-dq^2/8}$. Bound the smaller of the two assignment densities by their geometric mean and multiply the single-coordinate affinities. For one coordinate the expected $\cos(X-Y)$ changes from $q$ to zero on crossing, so total variation is at least $q/2$. It is at most $\sqrt{1-F^2}$ for affinity $F$, by factoring the density difference into the sum and difference of square roots and using Cauchy. Thus $F\le e^{-q^2/8}$. For fixed $N$ retries, $\langle1,H1\rangle\ge1-Ne^{-dq^2/8}$. Spectral Jensen for even powers forces the MA59 failure root to one. This proves strictness in the comparison class. The physical centered edge here is $-\log q$.

**Why the common predictions in (5a) matter.** One cannot demand the proposed lower on *independently selected* inputs at each step even in a gapped product. Use $k=4\lceil\log m\rceil$ independent fair signs of unit-time correlation $q$, hence flip probability $(1-q^{1/m})/2=O_q(1/m)$ per step. For the number $H$ of negative signs use $G=\mathbf1_{H\le k/4}$ on the inner state and $F=\mathbf1_{H\le k/4-1}$ on the next state. Then $p=EG\le(2\cdot 3^{-3/4})^k$ by Markov on $3^{-H}$. Successive binomial masses going down from $k/4$ have ratio at most $1/3$, with the first ratio at least $1/4$, so $p/6\le EF\le p$. Given $F=1$ at least two flips are necessary to lose $G$ backwards. Thus $E(GF)\ge p/7$ eventually, but $E[F\operatorname{Ent}_{\mu_z}(G)]\le O_q(pk^2/m^2)$ since $-x\log x\le1-x$ for $0\le x\le1$. This is $o(p\log(1/p)/m)$. Such unrelated choices need not be the two predictions along one path. For the local test with both directions in (6), the reverse cost may be large.

**Rare control.** For a stationary bit of mass $p\downarrow0$ and correlation $q$ across $m$ steps, take the normalized rare indicator $h$. Then $c=q+(1-q)p$ and $Q$ is the true chain conditioned on both endpoints rare. Both endpoint laws equal $h^2\pi$, so $\mathcal C=-\log c$. Its centered normalized coordinate attains $q$ with $L=2\sqrt{p(1-p)}$. Thus (5) is tight in the limit and the test rightly fails. This is compatible with a positive physical rate for that coordinate. With the unit-time correlation replaced by $e^{-1/m}$ the physical rate collapses, and a fixed upper $q$ at this choice of units fails.

**No edge from visibility.** A single rate $g>0$ has late ratio $e^{-g\tau}$ for any increment $\tau>0$. For spectral masses $2^{-k}$ at rates $1/k$, $k\ge1$, the tilted mass above any fixed $a>0$ tends to zero by comparison with one rate below $a/2$. The same ratio tends to one. A bounded generator can see all these rates, for instance in the product sign system with generator $\sum_{k\ge1}2^{-k/2}X_k$ and respective rates $1/k$. This latter example tests the late-time inference only. [MA57 §5](match57.md) supplies a separate spatial gapless control meeting its crossing hypotheses. Take volume first, match at spacing $1/m$ and pass fixed waits before late waits. No estimate here provides the physical spectral exclusion in [GA30.5](activation30.md) or its required heat bound.

**Next step.** Test (5a) at a positive fraction of radii in the first collar with the opposite prediction still present. A lower of order $p\log(1/p)/m$ there would contradict (5a) at small $p$. One may impose the stated typical action constraint. A bound only on a freshly averaged label, or a separate choice of tilted marginal on either side, misses the obstruction in (3)–(6). Keep this local route for its strictly weaker test and the exact loss budget. Retire a comparison that only prices the likelihood by the SW58 worst-case allowance.

**Search and verification.** Default-branch code and open PR searches for “Wilson rare maximizer” and “Wilson small set expansion” returned only [#10131](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10131) among the PRs, on chirality and doublers. Compared Chandra Nair's [Theorem 1, first proof step pp. 2–3](https://chandra.ie.cuhk.edu.hk/pub/papers/manuscripts/IZS14.pdf#page=2) using a product tilt and marginal divergences, and Ryan O'Donnell and David Witmer's [§1.1, pp. 3–4](https://arxiv.org/pdf/1204.4688#page=3) on sparsity and survival in a fixed set. The derivations here use moving cuts with overlapping marginal constraints, proved above. The parallel [CR60 §2](critic60.md) uses a different test on stationary rare returns and its §3 uses fair signs. The continuous example here separates the two matching hypotheses without atoms. No external estimate is imported. Read MA57 §§1–5, MA58 §§3–5, SW58, CHM58, MA59, CR58 §§1–3, CR59 and GA30 in the branch material at the revision above. Their Wilson inputs are pending verification. Run [match60.py](match60.py) for finite checks. These do not evaluate Wilson integrals.
