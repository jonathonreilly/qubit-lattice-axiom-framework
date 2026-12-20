# RP113. A bounded test on one Wilson circle

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, working proof on 86505186a7. Same-family calculations only. Independent and formal checks open. Continue [round 112](sources112-slow.md), [CR112](critic112.md), [TS112](tensor112.md) and [RP112](period112.md). No empirical input or framework assumption.

## 1. A two-sided threshold with bounded weights

Use [FT112 §1](fourier112.md)'s isotropic four-dimensional Wilson SU(2) transfer $T$, probability Haar, both spatial half weights, all temporal links, $R=T/\|T\|$, spatial side $s$, $V=s^3$, even $B\ge4$. Set
$$
 H=T^{B/2}/\sqrt{\operatorname{Tr}T^B},\qquad
 p(x)=H^2(x,x),\qquad g_x(z)=H(x,z)^2/p(x),\qquad
 \lambda=\|H^2\|=1/\operatorname{Tr}R^B=e^{-G_B}.
$$
The square in $g$ is pointwise. All other kernel powers are operator powers. The law of two opposite rows on the ordinary $B$ circle is $p(x)g_x(z)$. Take **independent** anchors $x,y\sim p$. Their overlap
$$
 h(x,y)=\int\sqrt{g_x(z)g_y(z)}\,dz
        =H^2(x,y)/\sqrt{p(x)p(y)}
$$
uses positivity of the transfer kernel. For $\mathcal F=\{0\le f\le\sqrt 2,\ E_p f^2\le1\}$ put
$$
 Q(f)=E[f(x)f(y)h(x,y)],\quad Q_*=\sup_{f\in\mathcal F}Q(f),\quad
 \Phi=Q(1).
$$
Then
$$
 \boxed{\quad\lambda\min(1,2\lambda)\le Q_*\le\lambda,\qquad
              \lambda^2\le\Phi\le\lambda .\quad}                     \tag{1}
$$
Indeed $Q(f)=\langle f\sqrt p,H^2 f\sqrt p\rangle$. For the normalized positive top vector $\psi$, Cauchy in $H\psi=\sqrt\lambda\,\psi$ gives $p\ge\lambda\psi^2$. Hence $\min(1,\sqrt{2\lambda})\psi/\sqrt p$ is feasible. Also $\Phi\ge E h^2=\operatorname{Tr}H^4\ge\lambda^2$.

At $s=m^{12}$, $S=s/m$, $B/m\sim C\log S$, $CL=13/4$, $L=\log(2/\delta)/4$ and the actual first crossing in [round 112](sources112-slow.md), write $a=S^{-1/16}$. On any given subsequence,
$$
 G_B\le\log2+O(a)\quad\Longleftrightarrow\quad Q_*\ge1/2-O(a).
                                                                    \tag{2}
$$
Thus a deficit from $1/2$ of diverging ratio to $a$ for **every** feasible weight, uniformly, would disprove that upper on the subsequence. A deficit for $f=1$ alone is insufficient. The cap in (1) need not grow as $a$ decreases. In particular on the same moving-mark inputs as [FL112 (1)](loss112.md), $1-\Phi\ge 1-\lambda\ge t_2\gg a$ by the forced residual [CR112 (6)](critic112.md). Seeking $1-\Phi=O(a)$ already fails on these Wilson laws. This leaves (2) open.

## 2. Keeping one history through every comparison

For fixed $x,y$ choose a fair sign once and draw the opposite row $Z$ from $g_x$ on plus, $g_y$ on minus. This is one ordinary circle after averaging the chosen anchor. Reveal $Z$ in the [CP110 §2](period110.md) order. At the complete earlier list $v$ write $q,r$ for the two next-link densities given $v$ and respectively $x,y$, **including the same earlier values on both sides**. Use
$$
 M(v)=\frac{g_x(v)-g_y(v)}{g_x(v)+g_y(v)},\quad
 b(v)=\sqrt{1-M(v)^2},\quad
 m_v=(q+r)/2,\quad \theta=(q-r)/(q+r),\quad y_v=\sqrt{1-\theta^2}.
$$
Here $g_x(v)$ integrates all unread links, $M$ is the posterior mean of the sign, and $b(\varnothing)=1$. At the positive finite geometry these are density disintegrations. The current link under the one-sign experiment has density $m_v(1+M\theta)$. The expected next $b$ given this prefix is $b(v)\int m_v y_v$ because the new mean is $(M+\theta)/(1+M\theta)$. Consequently
$$
 \begin{aligned}
 (E_p f)^2-Q(f)
 &=E\left[f(x)f(y)\sum_i b(Z_{<i})
             \int m_{Z_{<i}}(1-y_{Z_{<i}})\right],\\
 Q(f)&=E_{\rm mix}\left[f(x)f(y)\prod_i y_{Z_{<i}}(Z_i)\right].
 \end{aligned}                                                       \tag{3}
$$
The second law draws from $m_v$ at each step, using a new fair sign every time. It is an auxiliary proposal. Its density through any prefix times the product through that prefix equals $\sqrt{g_x(v)g_y(v)}$, precisely the one-sign prefix density times $b(v)$. This proves both identities. In particular one can compute the first expectation with the true pair $(x,Z)$ and an independent unused $y$ since its integrand is symmetric. Replacing the posterior by a new fair prior without changing the weights would be wrong.

**Two uniform truncations.** Stop the sum in (3) before the first term with $b(v)\le u$. The omitted expectation is at most $u$ because all remaining conditional losses telescope to at most $b(v)$, and $(E_p f)^2\le1$. For triangular links let $H_i$ be the CP110 closing plaquette cost $\beta(1-\operatorname{ReTr}U_{p(i)}/2)$. Omit from the sum the parts of each current integral with $H_i>\ell$. With $s\ge4$, $\beta\ge2$, $\log\beta\le BV$, the additional cost is at most $CV e^{-\ell/4}$. Indeed pointwise in the earlier list,
$$
 \sqrt{g_x(v)g_y(v)}\,m_v(1-y_v)
 \le \sqrt{g_x(v)g_y(v)}\,(q+r)/2.
$$
For the $q$ term use Cauchy on the tail with measures $g_x(v)q$ and $g_y(v)q$. Only the first needs a tail bound. Averaged over $x$, [CP110 (2)](period110.md) gives $Ce^{-\ell/2}$ on that genuine circle. The second is a probability. Use $f(x)f(y)\le2$ and interchange $x,y$ for $r$. For the **product** in (3), killing the entire run at the first such cost has smaller bias $CV e^{-\ell/2}$ because the final geometric density is bounded by $(g_x+g_y)/2$. Neither claim requires a uniform tail at an arbitrary pin.

Thus at $u=a$ and $\ell=C_1\log V$ sufficiently large, optimizing the stopped, restricted sum subtracted from $(E_p f)^2$ is equivalent to (2) at its stated precision. A sum with all weights replaced by one can be much larger.

**Even adaptive ordering can fail without the posterior.** On $\{-1,1\}^n$ take product probabilities $r_+,r_-$ of noisy copies of a constant sign with independent error $1/5$. The sign itself is never an observed coordinate. Write $e_\pm=\sqrt{r_\pm}$ on counting measure, $U=[e_+,e_-]$, $T=UU^t$. This entrywise strictly positive transfer has two nonzero eigenvalues $1\pm d$ for $d=(4/5)^n$. For any polynomially bounded even $B\ge4$,
$$
 \lambda=\frac{1}{1+[(1-d)/(1+d)]^B}\longrightarrow1/2,\qquad
 1/2\le\lambda^2+(1-\lambda)^2\le\Phi\le\lambda .
$$
In particular $G_B<\log2$. Yet the first sum in (3) for $f=1$ with $b$ replaced by one is $\Omega(n)$ for **every** ordering of the coordinates, even if each next distinct index is selected using both anchors, previous values and independent randomization.

In fact $T^j=U(U^tU)^{j-1}U^t$, with the central matrix having equal diagonals and off-diagonal to diagonal ratio $\tanh((j-1)\operatorname{arctanh} d)=O(Bd)$ for $1\le j\le B$. Thus $p$ differs in variation by $o(1)$ from $(r_++r_-)/2$ by taking $j=B$ and normalizing its diagonal. With probability bounded below, $x$ has at least $3n/4$ plus entries and $y$ at least $3n/4$ minus entries, by independence and Chebyshev. Then $e_-(x)/e_+(x)\le4^{-n/4}$. At $j=B/2$, the amplitude for the opposite row at $x$ is proportional to $e_++\xi e_-$ with $0\le\xi\le4^{-n/4}+O(Bd)\le4^{-n/8}$ eventually. On fixing any $i\le n/8$ coordinates the relative coefficient of the two normalized remaining product vectors is at most $\xi 2^i\le4^{-n/16}$. This remains true after an adaptive list since at any fixed random seed the list only tests those coordinates. Normalization changes the leading unit vector by $O(4^{-n/16})$ in second norm, so the squared densities differ by that order in variation by Cauchy. At $y$ interchange signs. The next two marginal laws therefore approach opposite $4/5,1/5$ laws uniformly. Their local loss tends to $1/5$, proving the assertion. This control lacks the Wilson moving mark.

## 3. A one-circle lower read at square-root replication depth

The product version permits a cost estimate using **only** unmodified $B$ circles with specified row pins. It requires independent exact draws of those conditional laws. Let $N=2V+1$ be the off-tree count. For $\ell\ge1$, integers $J\ge1,\ k\ge2$, there is a nonnegative read $D$ at a fixed pair of anchors with
$$
 \begin{aligned}
 0\le h-E[D\mid x,y]&\le (g_x+g_y)(\exists i:H_i>\ell)/2
                                +2J^{-1/2}(1-h),\\
 E[D^2\mid x,y]&\le e^{N/k^2} E[D\mid x,y],\\
 E[\#\text{ pinned circles}\mid x,y]&\le
 C(k+\sqrt J)\{V(1+\ell)^{3/2}+\beta^{3/2}\}.
 \end{aligned}                                                      \tag{4}
$$
The event in (4) runs only over triangles. At $k=\lceil\sqrt N\rceil$, $J=\lceil a^{-2}\rceil$, $\ell=C_1\log V$, the cost at the crossing is $O(V^{3/2}\log^{3/2}V)$, using $\beta\le m^{25/4}$. The mean of $f(x)f(y)D$ is within $O(a)$ below $Q(f)$ uniformly. This uses a different class of draws from the interpolating ensembles in TS112. For a fixed weight, $O(a^{-2}/\eta)$ independent complete runs, including fresh anchors, suffice for an additive sampling tolerance $a$ at failure probability $\eta$ by Chebyshev. These counts give no efficient microscopic generator. Haar rejection can require a budget up to $e^{12\beta BV}$ expected proposals per specified circle.

**Signs.** Tree links have common product Haar by row gauge invariance. At a remaining link propose $z$ by sampling a fresh restricted circle with the anchor selected fairly and the full prefix held. Stop with zero outside the cap. At fixed $v,z$, race two streams. At each trial select a fair sign, draw a fresh restricted $B$ circle with this anchor and the same prefix, and accept with probability $k_A(z)/b_*$, where $k_A$ is that free link's density given its six incident faces' other links and $b_*=C_0\beta^{3/2}$ as in CP110 §3. The accepted signs are independent with mean $\theta$, and independent of the geometric waiting counts of mean $b_*/m_v(z)$. The tested link itself is never fixed in this race.

**One factor.** Define
$$
 c_j=\binom{2j}{j}/[4^j(2j-1)],\quad
 R_J=4^{-J}\binom{2J}{J}\le J^{-1/2}.
$$
The power series $1-\sqrt{1-t}=\sum_{j\ge1}c_j t^j$ has tail mass $R_J$ at one by telescoping, and $c_1=1/2$. Use an independent Bernoulli $W$ of mean
$$
 w=\sum_{j=1}^J c_j\theta^{2j-2}+R_J .
$$
To do this, draw $j\ge2$ with masses $2c_j$ through $J$, assigning $2R_J$ to overflow. On overflow set $W=1$. Otherwise set $W$ to the indicator that the product of $2j-2$ new signs is plus. This gives the displayed mean at expected cost $O(\sqrt J)$ signs since $c_j=O(j^{-3/2})$.

Independently form averages $A,B'$ of two disjoint batches of $k$ signs each. Return $Y=1-WAB'$, in $[0,2]$. With $t=\theta^2$ and $\mu=EY$ at this pin,
$$
 0\le y_v-\mu\le R_J t\le2R_J(1-y_v),\qquad
 E Y^2=1-2wt+w[t+(1-t)/k]^2\le(1+k^{-2})\mu .
$$
Indeed the omitted powers were rounded up to one and
$[t+(1-t)/k]^2-t\le (1-t)/k^2$ for $k\ge2$, while $\mu\ge1-t$. A **single** batch squared would add $(1-t)/k$ to the mean of the product. For independent experiments given the proposal path, multiply the factors. In the error telescope use $\sum_i(1-y_i)\prod_{j<i}y_j=1-\prod y_i$, which avoids a factor $V$. This proves the first two bounds of (4). For the cost, integrate the mean waiting time against $m_v$ on the cap. The result is $b_*$ times its Haar volume, at most $C(1+\ell)^{3/2}$ on triangles by translated Haar and $b_*$ on three seeds. This holds for every earlier list. Summing proves (4).

## 4. Optimizing without knowing a Perron vector

At $n=\lceil a^{-2}\rceil$ draw independent anchors. Give a symmetric matrix $K$ diagonal one and entries $\min(D_{ij},\sqrt n)$ above it, using (4) independently conditional on the anchors. Compute
$$
 L_n=\max_{0\le u_i\le\sqrt 2,\ \sum u_i^2\le n}
                   n^{-2}\sum_{ij} K_{ij}u_i u_j .
$$
This is a concave maximization in the variables $u_i^2$, since $K$ is nonnegative and the geometric mean is concave. With probability at least $3/4$,
$$
 \lambda\min(1,2\lambda)-O(a)\le L_n\le\lambda+O(a).                \tag{5}
$$
This costs $O(a^{-4}V^{3/2}\log^{3/2}V)$ expected restricted draws. Confidence at finitely many sizes does not settle (2).

For the noiseless matrix $h_{ij}$ the upper follows from [TS112 §5](tensor112.md). Its divided top eigenvalue is the norm of the mean of the projectors on $\sqrt{g_{x_i}}$, whose expected squared Hilbert–Schmidt deviation from $H^2$ is at most $1/n$. For the lower use the particular feasible function in (1). Its empirical squared norm has variance at most $4/n$. Rescale down if necessary. Its unscaled empirical quadratic form has bias at most $2/n$ and variance $O(1/n)$ since only pairs of summands sharing an index contribute. This gives (5) without noise by Chebyshev.

For the conditional mean matrix the error in the objective is at most twice the mean absolute entry bias. Its expectation is $O(a)$ by (4), the integrated cap estimate and clipping bias $\le e/\sqrt n$. Apply Markov. For the centered matrix $D'$ after clipping, the supremum of $|u^tD'u|$ is at most twice the maximum of $|v^tD'w|$ over sign vectors $v,w$ by convexity in each variable. For each such pair the sum has independent upper triangular terms bounded by $2\sqrt n$ and summed variance at most $2e n^2$. Bernstein at $K_0 n^{3/2}$ gives failure probability at most
$2\exp[-K_0^2 n/(4e+4K_0/3)]$. Union over $4^n$ pairs and increase all constants to obtain (5). Reusing a single restricted draw for multiple entries need not give this noise bound.

## 5. Controls, sources and decision

* The free massless Bose spectrum without the zero oscillator of [GA30](activation30.md) has $G_B\gtrsim(S/\log S)^3$. Any positive kernel realization under (1) fails the bounded test. At mass $\mu>3/C$, [MC107 §4](match107x.md) gives $G_B\to0$, passing it. For a two-state sign at physical energy $S^{-2}$, $\Phi=\lambda=1/(1+e^{-B/(mS^2)})$. It passes while the centered physical norm tends to one. For $b$ independent identical sign factors $\Phi,\lambda$ take their $b$th powers and the second eigenvalue ratio is unchanged. Products of $b$ independent reads of relative second moment $1+c$ cost $b$ times as many draws and have relative second moment $(1+c)^b$. Averaging $l$ independent copies per factor changes these to $bl$ times and $(1+c/l)^b$.
* [Python 3 finite controls](period113.py) and [output](PERIOD113.txt) compare the full diagonal, posterior telescope and sequential proposal in a dense transfer, a smaller $1+1$ dimensional center model with all temporal signs integrated, and noisy copies with two noise levels. Dropping the posterior lifts the four-copy loss at error $1/101$ from about $0.497$ to $1.207$. The 500 rational moment checks include the boundary biases. No sampling or asymptotic inference.
* For replacement of selected conditionals compare [Yihong Wu, notes by Max Lovig following T. S. Jayram](https://www.stat.yale.edu/~yw562/teaching/SDS677/chainrule-H2.pdf), Theorem 1, Lemma 1 and (9)–(12). They use hybrid laws, equality of cross affinities by matching replacement counts, then complete-graph matchings for a factor-four upper. Applied with the true $g_x,g_y$, their one-sided costs still see the noisy-copy obstruction. In (3) the posterior gives the exact coefficient. For the stream race see Luis Mendo as recorded in [RP111 §6](period111.md). Targeted main and open-PR searches for Wilson Hellinger overlap, conditional affinity and common period returned no applicable result. The common-period query also returned #10124 on readable histories.
* Revisited [the saved reading](reading-alpoge.md) and [RP112 §6](period112.md). [Levent Alpöge with Claude](https://alpo.ge/remark.pdf#page=4), p. 1, p. 3 n. 4 and p. 4 items 8–10, 12, 14–16, distinguishes multiplicity at depth of order $\sqrt X$, lift costs, the common Bessel period and subsequent character averaging. In the [November mirror][nov], DecoratedLatticeProofs/IteratedThetaUnfoldingOfWeilDatumDescent.lean 15–16 uses the double step and rank-zero last two steps. UnfoldingsOfChain.lean 23–28 supplies the descent and bundles the laws. TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 alternates the two rungs using tower and initial data before the even top. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 82–149 retains both input scalars, spanning and decay hypotheses, and the translate expansion with two kernel factors and another scalar. Vanishing is needed for each translate.
* The [December distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) separately identify the Alpöge–Anonymous–Claude source received 12 December. In the [December mirror][dec], M40988.lean 12–16 and M29208 18–39 define the integrated fourth-power kernel and weighted full and displaced comparisons. M71675 81–109 includes a joint auxiliary construction and the hypotheses of the scale step. M56340 291–350 bounds one prime, multiplies by nonnegative shares and uses the unit upper on separate errors. M62381 21–49 uses the ceiling square root and strict exponent slack. M17011 12–86 and M98999 12–109 pay separately for displacement and cutoff. M13249 24–37 assembles further inputs. Selected mirror readings only, no archive comparison or Lean replay. In (4) the depth follows from the $k^{-2}$ error and the $N$ factors. The common-period source motivates retaining a single history and costing the average separately. No number-theoretic implication is assumed.

**Decision.** Keep (2) with the posterior in (3). Reject a test requiring uniformly negligible full-row loss or replacing every earlier posterior by a fair prior. The open Wilson inequality is to find a bounded weight making the stopped loss at most $(E_p f)^2-1/2+O(a)$ on the stated crossing, or to show a uniform larger deficit. The replication bounds do not give that estimate, a mass gap or an interacting continuum identification.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P

