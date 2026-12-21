# SP141. Splitting a Wilson overlap before summing the signed triples

21 December 2026 UTC. Working addendum to [JP141](period141.md) and [RG141](tensor141.md), using their Wilson conventions. No independent verification. A positive decomposition gives a signed test with an exponentially small log error and no fine row cells. Its omission can impose a strictly positive false cost even for nonnegative Gram matrices.

## 1. One period, six pieces and three conditional labels

Use either ordinary or neutral $P$, $M=6q$ and $Z=\operatorname{Tr}PR^M$, $g=\log Z$. Use [RG141 §§2–3](tensor141.md)'s strip construction **in each sixth** with $q=kd+2r_0$ and the same constraints on $d,k,r_0$. Impose its period restrictions too, for example take $24\mid M$ for the shorter code. Write $X=PR^q$, $Y=\sum_a B_a$, with $B_a$ rank one for the $K$ successful labels. Then
$$
 0\le Y\le X\ \text{on kernels},\qquad \|X-Y\|\le\epsilon,\qquad
          1-\epsilon\le\|Y\|\le1 .
$$
Indeed $X-Y=PR^{r_0} D^k PR^{r_0}$ and RG141 bounds $\|D\|$ by taking long ordinary roots before choosing the period. Only this operator estimate is used. Thus $\epsilon=e^{-kW}$ for its one-step construction, or $2^{-k}$ for its shorter code with $\log K=o(V)$ in the indicated physical regime.

Use the six successive orientations $+,-,+,-,+,-$, reversing the entire rule in the minus pieces. All gap projections are averaged independently before normalization. Keep the **unconditional** mass of each fully successful string. Factor $B_a/Z^{1/6}=f_a g_a^*$ with nonnegative factors of equal norm. Drop zero labels, and let $A,B$ be the Gram matrices of $g_a,f_a$, respectively. The measured joint array is
$$
          p_{abcdef}=A_{ab}B_{bc}A_{cd}B_{de}A_{ef}B_{fa}.            \tag{1}
$$
For $v_a=A_{aa}=B_{aa}$ use $p_{aaaaaa}=v_a^6$, $p_{aabbbb}=v_a v_b^3 B_{ab}^2$ and $p_{abbbba}=v_a v_b^3 A_{ab}^2$. No reference letter is needed.

Take **any** entrywise nonnegative factor $A=CC^\top$ with at most $K(K+1)/2$ columns. It exists because $A$ is the integral of nonnegative vector outer products. Normalize the vectors to unit length and weight by squared norm. The normalized integral belongs to the convex hull of the compact set of unit outer products. Affine dependence removes points until at most $K(K+1)/2$ remain in the trace-one hyperplane. The same argument applies to $B$.

Given a successful string, independently output an index $i$ with probability $C_{ai} C_{bi}/A_{ab}$, and similarly $j,l$ for the next two pairs. Zero denominators cannot be sampled. By (1) their subprobability is
$$
 p'_{ijl}=H_{ij}H_{jl}H_{li},\qquad H=C^\top B C,\qquad
                    \rho(H)=\|Y\|^2/Z^{1/3}.
$$
Indeed if $F,G$ have columns $f_a,g_a$, then $(FC)(FC)^*=FG^*GF^*$. The columns of $FC$ are nonnegative, so $H$ in turn has a finite nonnegative Gram factor. This last property supplies the triple trial.

For cyclic probabilities $Q$ define $U(Q)=-E_Q\log p'_{ijl}-3H_Q(j\mid i)$ using entropy in nats. Then
$$
 g\le U_*:=\min_Q U(Q)=-3\log\rho(H)
             =g-6\log\|Y\|\le g+\Gamma,\qquad
                     \Gamma=-6\log(1-\epsilon).                     \tag{2}
$$
For the lower apply [JP141 (3)](period141.md) with the unnormalized array. For equality write $H=LL^\top$, $L\ge0$, take a positive unit Perron vector $v$ on a top connected component and use the middle index with weights $(L^\top v)_w^2/\rho(H)$. Draw three leaves independently with probabilities $L_{iw}v_i/(L^\top v)_w$, omitting zero centers. Every pair is $v_i H_{ij}v_j/\rho(H)$. For reducible $H$ any finite-cost triple stays in a single component at a time, so apply (3) on each component and average. The retained mass is $\operatorname{Tr}H^3\le1$.

There is also an explicit nonoptimal trial replacing $v$ by a unit vector $b$ proportional to $H^3(\sqrt{(H^3)_{ii}})_i$, and replacing the middle-index denominator by $b^\top H b$. The same calculation as [JP141 (5)](period141.md) gives
$$
                g\le U(Q)\le g+\Gamma+3\log(1+(e^{g+\Gamma}-1)^3).    \tag{3}
$$
Indeed the effective excess of $H/\rho(H)$ is $\operatorname{Tr}H^3/\rho(H)^3-1\le e^{g+\Gamma}-1$. The trial calculation may also be made directly by canceling the two log $b$ terms. It is unaffected by zero columns or by restricting to nonzero components.

For [the two-orientation test](orientation141.md) denote the orientation ratio by $x$ and its defect by $r$. Seek $2U(Q)+\log x\le\log(1+1/316)$ on $M\times(2M)^3$. This is sufficient by (2). If $r\le1/318$ and $\epsilon\le10^{-7}$ even (3) passes, using $e^g-1\le r$ and
$$
  2U(Q)+\log x-\log(1+r)
    \le \log(1+r^2)+2\Gamma+6\log(1+((1+r)e^\Gamma-1)^3).
$$
In particular a surviving rare neutral mode and the 21-state zero-deleted parity control of JP141 still fail. A finite massive list with the orientation defect tending to zero passes as $\epsilon\to0$. The same $1/(100T_*)$ conditional rate covers every nonzero survivor after every previous wait on the stated limit inputs. The missing estimate is on the leading signed cost itself.

**Cost.** Exact table entries suffice algebraically. To bound errors without dividing by a rare label, fit any two nonnegative Gram pairs with common diagonals satisfying (1)'s three types of entries to absolute tolerance $u<1/2$ around the measured frequencies. With $t=(2u)^{1/6}$ their diagonals differ by at most $t$. The products $v_a v_b^3$ differ by at most $4t$. If their maximum is at most $t^{3/4}$ then both possible squared entries are at most $t^{1/4}$ by Gram Cauchy and $v_a,v_b\le1$ (impose the latter in the fit). Otherwise dividing the squared-entry difference times the larger product gives an upper $5t^{1/4}$ on that difference. The Gram norm error is therefore at most $\sqrt5 Kt^{1/8}$. By RG141's positive square-root inequality, telescoping the product $A^{1/2} B^{1/2}$ gives error at most $3Kt^{1/16}$ in $\rho(H)^{1/2}$. By Hoeffding, $\lceil\log(6K^2/\xi)/(2u^2)\rceil$ independent complete circles control all the frequencies except with probability $\xi$. Thus fixed additive precision on this root costs polynomially in $K$ before generating the fields. Ordinary Haar rejection costs at most $e^{12\beta MV}$ proposals per circle in expectation. No efficient nonnegative factorization or field sampler follows. In particular (2) can be evaluated without constructing the conditional labels.

## 2. Why the intervening labels cannot simply be dropped

The obvious alternative keeps every other original letter. Its triple has the form $(AB)_{ij}(AB)_{jl}(AB)_{li}$. Equality in (3) of JP141 would need a cyclic extension of the Perron transition of $AB$. Even two completely positive Gram matrices can prevent it.

Use the 45 incidences of an edge of the complete graph on six vertices with a perfect matching containing it. The bipartite graph on edges and matchings has degree three. Two disjoint edges determine a unique matching, so there is no four-cycle. A six-cycle would use three mutually disjoint edges whose pairs all determine the same matching. Write $A,B$ for uniform resampling of an incidence at fixed edge or fixed matching respectively. They are symmetric nonnegative Gram projections with nonnegative factors. The doubly stochastic $D=AB$ has $D^2_{ij}\ge1/81$ since in the target matching some edge misses the initial edge, and those two disjoint edges lie in one matching. Its stationary law is uniform.

For any finite-cost cyclic triple, fill each intervening incidence according to the conditional two-step bridge. The resulting six incidence edges form a closed walk of length six in the bipartite graph. There must be at least two immediate reversals (including across closure). If consecutive reversals occur there are at least three. Indeed the walk lies in a tree by the girth bound. There are reversals at both ends of the spanned tree, and exactly two force a length-three path traversed once each way. Let $n(i,j)$ be the expected number of reversals on a two-step bridge from $i$ to $j$, counting adjacent equal incidence labels. For $i=j$ both reverse. Therefore for the trial pair law $q$,
$$
               E_q[3n(i,j)-1_{i=j}]\ge2 .
$$
In the stationary $D$ pair this mean is $2-1/9$. The integrand lies in $[0,5]$, hence the pair TV distance is at least $1/45$. If $a$ is the mean TV discrepancy of the trial transition from $D$, stationarity of the trial and contraction of $D^2$ give marginal TV from uniform at most $2a/(45/81)$. The pair distance is at most $23a/5$, giving $a\ge1/207$. By Pinsker the signed cost exceeds the spectral optimum by at least $6/207^2$. Tensor powers multiply this lower bound by the copy count by subadditivity of conditional entropy and additivity of log weights. A common normalizer merely translates both objectives.

The obstruction persists to any prescribed smaller positive margin for strictly positive Gram entries. Replace each projection by its convex combination with the uniform averaging matrix, giving the latter weight $\eta>0$. The matrices remain completely positive and doubly stochastic with equal diagonals. On the compact set of cyclic triples the objective is jointly lower semicontinuous at $\eta=0$ since each $-q\log p$ is nonnegative, lower semicontinuous with $0\log0=0$, and conditional entropy is continuous. A subsequence of minimizing trials has a limiting trial there. Hence the lower limit of the perturbed minima cannot be smaller than the original minimum. The spectral radius remains one.

This is an obstruction for the stated Gram argument. No Wilson realization is claimed. A related failed construction used independent rows given one center and then marked adjacent arcs. It gets neighboring row pairs right, but matching two adjacent marks requires the consecutive row **triple**. The two outer rows need not be independent given the middle row. The conditional split in §1 uses a different triple law and avoids that premise.

Compare Naomi Shaked-Monderer, [p. 2](https://scispace.com/pdf/a-note-on-the-cp-rank-of-matrices-generated-by-soules-31xg52a8q4.pdf#page=1), for nonnegative Gram factors. The incidence graph is the [Tutte–Coxeter graph](https://en.wikipedia.org/wiki/Tutte%E2%80%93Coxeter_graph). All its needed properties were proved above. Main and open-PR searches on Wilson completely positive Gram and Tutte–Coxeter incidence gave no further input. [Exact checks](split141.py) enumerate the obstruction and test the overlap split, precision and thresholds. Same-family working evidence.
