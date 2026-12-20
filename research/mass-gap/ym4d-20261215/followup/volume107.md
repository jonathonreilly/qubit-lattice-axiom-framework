# VC107. Whole Wilson columns with no spatial volume loss

20 December 2026 UTC. OpenAI Codex. Working proof using the good-bond and plaquette-witness arguments in [IC106 §§2–3](tensor106.md). Independent verification open.

## 1. Statement

In the setting and notation of [CT107 §1](clock107.md) there are absolute $C,\beta_0$ such that for **all** $\beta\ge\beta_0$, $n\ge8$, $s,M\ge1$, admissible colors $D$, schedules there and real square-integrable row tests $f$,
$$
 \begin{split}
 E\operatorname{Var}(f_0\mid\mathcal F_D)&\le C\log(2+\beta)\,d(f),\\
 E\operatorname{Var}(A_M f\mid\mathcal F_D)&\le
              C M^{-1}\log^2(2+\beta)\,d(f),\\
 D_s(f)&\le C\sqrt{s}\log(2+\beta)\,d(f).
 \end{split}                                                        \tag{1}
$$
Here $A_M$ averages $M$ consecutive time translates on the stationary path, $\mathcal F_D$ retains the whole exterior of the columns, and the last loss compares the first and last values of the original row test after fresh, possibly overlapping full-column redraws. The first line improves IC106 (1) to a purely relative cost. The third rules out the proposed uniform positive margin after IC106 (6) on **any** sizes carrying centered $r^j$ bounded below with $j/\log(2+\beta)\to\infty$ and $s=o((j/\log(2+\beta))^2)$. The argument applies before a spatial limit. It does not presume a finite susceptibility, a bound on the number of modes or a relation between $n$ and $\beta$.

A union over the positions of exceptional columns would lose this uniformity. We first smooth at a **single time** and bound the sum of all simultaneous sensitivities of a given order. The exponential price per column can then be paid by a fixed number of disjoint failed blocks in that same column.

## 2. A sweep controls mixed differences of every order

On the actual infinite path write $P_v$ for conditional expectation off one link $v$, $D_v=I-P_v$. These are orthogonal projections. Projections for two links not on a common plaquette commute, by conditional product structure. In any fixed order apply the $P_v$ once each for **all spatial links at time zero**, to $f_0$. Write $g_0$ for the result, $g_t$ for its time translates. It is a function only of the three spatial rows $-1,0,1$ and their two joining rail layers, since each resampling uses exactly the incident plaquettes. The sweep is auxiliary, not part of the schedule. We have
$$
 \|g_0-f_0\|^2\le8d(f),\qquad
 E[g_0-f_0\mid\text{all links off the middle spatial row}]=0 .         \tag{2}
$$
Indeed the sweep fixes $f_1$ and is a contraction, and each averaging preserves the indicated conditional mean.

Fix a nonempty subset $S\subseteq D$ of size $a$. Choose one test link in each of its columns at any of the three times. Write $I$ for this choice of $a$ links and $D_I=\prod_{i\in I}D_i$. They commute. We claim
$$
                   \sum_{S:|S|=a}\ \sum_{I\text{ over } S}
                   \|D_I g_0\|^2 \le C_0^a d(f).                    \tag{3}
$$
To prove it, for a subset $A$ of the sweep indices let $G_A$ denote the same ordered product, replacing $P_v$ by $D_v$ precisely on $A$. The sum of squared norms over all these histories is the initial squared norm by successive orthogonal splitting. Every nonempty history kills $f_1$, so
$$
                   \sum_{A\ne\varnothing}\|G_A f_0\|^2\le2d(f).
$$
For a test $i$ let $N_i$ consist of the sweep links **distinct from** $i$ sharing a face with it. Put $U=\bigcup_{i\in I}N_i$. Both the degree and reverse degree of this incidence are at most $b_0=18$. No test at time zero belongs to $U$ by the color rule.

Expand each $P_v$ on $U$ as $I_{\rm op}-D_v$, using $I_{\rm op}$ for identity. A term with $D_v$ chosen on $J\subseteq U$ vanishes after applying $D_I$ unless $J$ meets every $N_i$. Indeed for a missed test, commute that test projection back to its own untouched $P_i$ at time zero, or all the way to $f_0$ for an outside time. Next re-expand the identity operators on $U\setminus J$ as $P_v+D_v$. Thus
$$
 D_I g_0=\sum_{A\subseteq U} c_{I,A}D_I G_A f_0,\qquad
 c_{I,A}=\sum_{\substack{J\subseteq A\\J\cap N_i\ne\varnothing\ \forall i\in I}}
                  (-1)^{|J|}.                                       \tag{4}
$$
Every surviving $A$ meets all the neighborhoods and is nonempty. The coefficient is at most $2^{|U|}$ in modulus. Squaring costs at most $2^{3b_0a}$ times the sum of the corresponding squared history norms by Cauchy and projection contraction. Conversely $|A|\le b_0a$, and $I$ lies in its reverse neighborhood of size at most $b_0^2 a$. There are at most $2^{b_0^2a}$ choices, each determining $S$. This proves (3). The second expansion is important. Leaving identity operators at arbitrary deleted positions gives no single square-summable family.

## 3. Remove the selected coordinates from both endpoint weights

Let $L_i$ be independent probability Haar averaging of one link in its raw coordinates. Write $L_e^{[3]}$ for the product for a column's three links at times $-1,0,1$, and $L_S$ for the product of these triple averages. Set
$$
 R_S=\prod_{e\in S}(I_{\rm op}-L_e^{[3]}),\qquad
 W_S^2=L_S|R_S g_0|^2 .
$$
The nonnegative $W_S$ uses no spatial link of the selected columns and only the same short slab as $g_0$. At any time translate use the translated definition. We have
$$
                     \sum_{S:|S|=a}\|W_S\|^2
                         \le (C_0 e^{36\beta})^a d(f).              \tag{5}
$$
Indeed conditional on everything else the $3a$ raw links have density between $e^{-36\beta a}$ and $e^{36\beta a}$ relative to independent Haar, by oscillation of at most $18a$ face scores of range $2\beta$. The same bounds hold for their marginal given just the exterior of their full columns, by averaging the conditional densities. In the product Haar norm, the squared projection onto a nonconstant dependence in every triple is at most the sum of the squared projections $\prod_{i\in I}(I_{\rm op}-L_i)$ over the choices in (3). This follows by decomposing each coordinate into constants and its orthogonal complement. Before each such projection we can insert $D_I$ on $g_0$. In fact every other term of the expansion of $D_I$ contains some $P_i$ and is independent of that $i$, since the selected $P_i$ commute. Now contract in Haar and compare the remaining integral of $|D_I g_0|^2$ to the true one by the lower density bound. This last comparison conditions on **all** links outside the triples, even if $D_I g_0$ uses further rows. This proves (5), also justifying the Haar operations on $L^2$ classes.

## 4. Exponential summation of the failed columns

Use the constants $b,\xi$ and exterior goodness test of IC106. Take a fixed large integer $k$ to be specified below. For lag $u\ge3$, place $l=\lfloor(u-3)/(kb)\rfloor$ groups of $k$ blocks on sites $2,\ldots,u-2$. For $l\ge1$ let $B\subseteq D$ be the columns failing all blocks of at least $\lceil l/2\rceil$ groups each. For $|S|=a$ and nonnegative weights $W,W'$ on the two slabs centered at $0,u$,
$$
 E[W W'\mathbf1_{\{S\subseteq B\}}]\le
    [2^l\xi^{k\lceil l/2\rceil}]^a\|W\|\,\|W'\|.                    \tag{6}
$$
Choose the failing groups separately per column. Their witness faces are distinct by the color rule and disjoint time blocks. For each selection use the weighted transfer proof of [CT107 (3)](clock107.md) with all $ak\lceil l/2\rceil$ witnesses. The boundary weights enter via conditional expectation on rows $1,u-1$ by the stationary Markov law with independent rail layers given the rows. The witnesses are strictly between the cuts. This is a pairing on the original path.

Condition on $\mathcal F_D$. Use $Q_e$ for averaging the **entire** column $e$ in this conditional product space. Define $Q_B=\prod_{e\in B}Q_e$ and $J_S=\prod_{e\in S}(I_{\rm op}-Q_e)$. Let $V=E\operatorname{Var}(g_0\mid\mathcal F_D)$. In the conditional covariance of $g_0,g_u$ the part from $Q_B g_0,Q_B g_u$ has integrated absolute value at most $\rho^l V$, $\rho=\sqrt{2/5}$. The remaining columns each have at least $l/2$ good bonds separating the two **slabs**. Use IC106 §2, the chain property through the separating bonds, tensorization, then the arithmetic mean of endpoint variances. The conditional product and chain property follow at fixed cutoff as in TC105 §1. The two conditional means are unchanged by $Q_B$.

The difference of the conditional covariances is exactly
$$
      \sum_{\varnothing\ne S\subseteq B} (-1)^{|S|+1}
               E[(J_S g_0)(J_S g_u)\mid\mathcal F_D] .                \tag{7}
$$
This expands $I_{\rm op}-Q_B$ in commuting projections and uses $J_S^2=J_S$. For each term condition also on all columns outside $S$. This gives $\mathcal F_S$. The projections on $S$ are unchanged by conditional independence. We may replace $g_0$ by $R_S g_0$ inside $J_S$, since all removed terms omit a whole selected column. By conditional Cauchy, projection contraction and the marginal upper bound of §3, the absolute conditional product expectation given $\mathcal F_S$ is bounded by
$$
                   e^{36\beta a} W_S\, (W_S\circ\tau_u).
$$
Here $\tau_u$ translates time by $u$ in a reading. Both weights are $\mathcal F_S$-measurable. The event $S\subseteq B$ is already $\mathcal F_D$-measurable. Thus we can use (6) with these **two local weights**, followed by (5). The integrated absolute error in (7) is at most
$$
             d(f)\sum_{a\ge1}
                  [C_0 e^{72\beta}2^l\xi^{k\lceil l/2\rceil}]^a
               \le 2^{1-l}d(f).                                    \tag{8}
$$
For example take $k=6000000$. Eventually $\xi\le e^{-\beta/30000}$, so the bracket is at most $2^{-l}$ simultaneously for $l\ge1$. This constant is only for existence. The exponential overhead is paid per selected column before any sum over subsets. The proof does not assert small probability of even one failure somewhere in a large volume.

## 5. Recover the original reading

Write $C_u=E\operatorname{Cov}(g_0,g_u\mid\mathcal F_D)$. At $u=kb+3$ the preceding bound gives $|C_u|\le\rho V+d(f)$. On the other hand
$$
 V-C_u\le\tfrac12 E(g_0-g_u)^2\le C(u+1)d(f)
$$
by stationarity, (2) and the spectral increment bound for $f$. Hence $V\le C kb\,d(f)$, giving the first assertion of (1) by (2). At all lags with $l\ge1$ use $|C_u|\le \rho^l V+2^{1-l}d(f)$ and at earlier lags use $V$. Summing the geometric series proves the second assertion for the average of $g_t$ since $kb=O(\log(2+\beta))$. The residuals $g_t-f_t$ at distances at least two are orthogonal by (2) and the three-row support. Thus their average has squared norm at most $24d(f)/M$. This transfers the estimate to $A_M f$, which is independent of the temporal **coordinates as a function**. Consequently any interspersed temporal posterior redraws cost zero in the [CT107 §3](clock107.md) martingale argument. Choosing $M=\lceil kb\sqrt s\rceil$ proves the last assertion.

At bounded $\beta$ one can separately use the one-step conditional correlation $\tanh\beta$ of TC105 §1, summing the resulting geometric series directly. A universal enlargement of $C$ then covers every $\beta>0$, without an effective useful constant. For private cuts CT107 (6) holds with $T$ replaced by $\log(2+\beta)$, a changed absolute constant and $\epsilon=0$. In particular the relative conclusion is uniform in the spatial side and in the success probability.

The local sweep starts from [KT28 §3](kinetic28.md) and Anurag Anshu, Itai Arad and Thomas Vidick, [Lemma 2, pp. 3–4](https://arxiv.org/pdf/1602.01210#page=3), where one commutes a test projection to the corresponding complementary projection. Equations (3)–(4) use simultaneous tests and the full family of ordered outcomes. The [older mixed estimate](smoothing35.md) (4) has a factorial cost for a different posterior. Searched that proof, KT28, the main library and both #10132 notebooks of the [digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round107.md), open PRs and the literature for projection sweeps, detectability and tails of simultaneous violations. No external higher-moment bound used. This concerns scan motion. It gives no lower bound on physical loss, no construction and no assertion of a simple limiting vacuum.
