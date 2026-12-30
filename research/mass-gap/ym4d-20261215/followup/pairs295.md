# PP295. Uniform parity comparison for noisy Wilson updates

30 December 2026 UTC. Working argument using [HR195 (2)](refresh195.md), the score step of [VC239 (2)](variance239.md) and the upper comparison of [NR294 (2)](noisy294.md). [Exact finite diagnostics](pairs295.py). No empirical premise.

## 1. The exceptional set can be removed

Use the ordinary stationary path of isotropic four-dimensional pure SU(2) Wilson theory, spatial torus of side $s\ge8$, probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face. Keep time links on the path. The invariant transfer $P$ uses both spatial halves, temporal integration, the true Perron divisor and vacuum conjugation. Take stationary time first at each fixed side and coupling.

Fix any set $D$ of spatial columns with no common spatial plaquette. Write $B_a$ for conditional projection retaining its full exterior and parity $a$ of private spins. Set $B=(B_0+B_1)/2$. The operation $C$ of NR294 retains that exterior plus independent noisy observations on exterior-flagged sites, then averages the prediction over these observations given the original path. For sufficiently large $\beta$ we obtain in quadratic form order on **all** path $L^2$
$$
 \boxed{\quad (1+9C_0)^{-1}(I-B)\le I-C
            \le \frac{2}{1-\sqrt{19/20}}(I-B).\quad}                 \tag{1}
$$
Here $C_0$ is the absolute constant in HR195 (2). There is no six-face error, oscillation bound or cost for the probability of the test. The same inequalities hold on compressing both operations to any common finite segment, including its intervening time links. For the finite records of NR294 §4 with tolerance $1/a$, $a\ge1$, multiply just the upper constant by $1+1/a$.

**Proof of the new lower.** Reveal an observation $w_j$ at **every** private site $j$, with conditional probability density proportional to $\exp(9\beta x_j\cdot w_j)$ on the unit quaternion sphere. Given the path $X$, these draws are independent and use private randomness. The flagged record is contained in this enlarged record because its flags read only the exterior. For a path test $F$, let $U$ be its prediction on the enlarged record, $u=E[U\mid X]$. Then
$$
 \|F-u\|^2+E\operatorname{Var}(U\mid X)
          =\|F-U\|^2\le\langle F,(I-C)F\rangle.                    \tag{2}
$$
Approximate $U$ by bounded cylinder functions $U_n$ of the enlarged record. Their averages $u_n$ given $X$ are smooth in the private variables they read. In any joint unit tangent direction in these variables the log derivative of the observation law has mean zero and variance at most $9\beta$. Indeed differentiate the constant normalizer twice on a geodesic in each sphere. The negative expected second log derivative is $9\beta E[x_j\cdot w_j\mid X]$ times squared speed. The cross terms vanish by conditional independence. Differentiate the average and apply Cauchy in the gradient direction, separately to real and imaginary parts, to get
$$
          \sum_{j\ {\rm private}}E|\nabla_j u_n|^2
                         \le9\beta E\operatorname{Var}(U_n\mid X).
$$

Given the exterior and one parity, the released spins are conditionally independent. The product variance bound gives $\|(I-B_a)u_n\|^2\le\sum_{j\ {\rm released}}\|(I-P_j)u_n\|^2$ for the single-link conditional averages $P_j$. Now **undo this conditioning**. Pair each released spin with its private temporal successor. The pairs are disjoint for this parity. Given everything off either pair the original path has score divided by $\beta$, up to an additive constant and two fixed round isometries,
$$
                x\cdot y+A\cdot x+D'\cdot y,\qquad |A|,|D'|\le5 .
$$
This uses one common temporal face and five other incident faces per link. There are no observation terms left in this law. HR195 (2) bounds each single-link residual by $C_0/\beta$ times the integrated squared derivatives at the pair. Its weak-field step uses the negative Hessian direction $(z,z/6)$ for the negative score, $z$ a common perpendicular unit, when $|A+y|\le1/12$, then cutoffs and a polynomial pair bound. A frozen one-link comparison alone would fail at $A+y=0$.

Summing, $\|(I-B_a)u_n\|^2\le9C_0 E\operatorname{Var}(U_n\mid X)$. Pass to the limit in these two scalar quantities by $L^2$ contraction. Hence
$$
 \|(I-B_a)F\|\le\|F-u\|+\sqrt{9 C_0 E\operatorname{Var}(U\mid X)}.
$$
Cauchy, (2) and averaging prove the lower. The upper is NR294 (2). The lower alone holds even with an arbitrary exterior-measurable set of flags. Exact revelation of private spins is excluded. No derivative of an exterior weight, and no independence of the exterior under a selected signal, is used.

## 2. Prescribed lists and the whole return

At each position choose any such $D$, and compare its noisy update $A_j$ with its fair parity average $B_j$. Use the common compressed space of [AE293 §1](adaptive293.md), refilling the continuation at every step. A fresh independent parity at each position realizes the product of averages in expectation. Set $G=A_k\cdots A_1$, $H=B_k\cdots B_1$ and $d_G(F)=\|F\|^2-\operatorname{Re}\langle F,GF\rangle$. For any symmetric bound $r\ge1$ on both ratios of the defects in (1), including the finite-record cost if needed, set $b=\sqrt r-1/\sqrt r$. Then
$$
 \boxed{\quad |d_G-d_H|\le2b\sqrt{d_G d_H},
 \qquad d_G\le(\sqrt{1+b^2}+b)^2d_H\quad}                         \tag{3}
$$
and conversely. This includes vanishing losses. No growth with the length of the list occurs.

Indeed for $L=I-A_j$, $N=I-B_j$, $r^{-1}L\le N\le rL$,
$$
        |\langle x,(L-N)y\rangle|
          \le b\,\langle x,Lx\rangle^{1/2}\langle y,Ny\rangle^{1/2}.
$$
Add $\epsilon I$ to both, conjugate $N+\epsilon I$ by $(L+\epsilon I)^{-1/2}$, and use $\max_{[1/r,r]}|1-t|/\sqrt t=b$ in the spectral theorem. Let $\epsilon$ decrease to zero. Apply this bound in the telescoping sum with $x=A_{j+1}\cdots A_k F$ and $y=B_{j-1}\cdots B_1 F$. As in AE293 (3) the sums of the two squared factors are at most $2d_G$ and $2d_H$ by $I-A_j\le I-A_j^2$ and its counterpart. This proves (3). In particular no operator monotonicity of powers was assumed.

## 3. A single random schedule suffices for any input-specific list

Fix the nine spatial colors of [RP294 §1](attack294.md). Let $R$ be the uniform average of the 18 compressed parity operations, $\Delta=I-R$. Even the **best** prescribed list of $k$ parity updates using arbitrary allowed column sets has real loss at most
$$
       \boxed{\quad 38\,\langle F,k\Delta(I+k\Delta)^{-1} F\rangle
                  \le38\, d_{R^k}(F).\quad}                       \tag{4}
$$
The same estimate with a further absolute factor holds for noisy updates by (1). The list may be chosen for the input, independently of the sampled paths. For the converse $d_{R^k}$ is itself the average over prescribed parity lists. The noisy analogue uses (3) on the nine-color average.

Indeed the released spins of one parity share no face. Conditional on everything else they are independent, so the projections refreshing their intersections with the fixed colors commute with product the full update. Its defect is at most the sum of their defects, which only increase on enlarging to the fixed colors. Compress afterwards. Thus each defect is at most $18\Delta$. By [RP294 §1](attack294.md) the list loss on any $Y$ is at most $36k\langle Y,\Delta Y\rangle$. The square root of real loss is a seminorm bounded by $\sqrt2$ times norm. Triangle and Cauchy with coefficients $\sqrt2,6$ give a bound on the loss at $F$ of
$$
               38\left[\|F-Y\|^2+k\langle Y,\Delta Y\rangle\right].
$$
Choose $Y=(I+k\Delta)^{-1}F$ and use $kt/(1+kt)\le1-(1-t)^k$ on $[0,1]$.

For the distinct squared-norm reading let $Q_j$ be iid positive contractions, $A=E Q_j$, $Y_0=F$, $Y_j=Q_jY_{j-1}$. Then
$$
 \tfrac12 d_{A^{2k}}(F)\le \|F\|^2-E\|Y_k\|^2\le d_{A^{2k}}(F).     \tag{5}
$$
The upper is Jensen. The variance of $Y_j$ is at most the preceding variance plus $E\langle Y_{j-1},(EQ_j^2-A^2)Y_{j-1}\rangle$ by conditioning. Since $EQ_j^2-A^2\le A-A^2\le I-A\le I-EQ_j^2$, the sum of these increments is at most the total squared-norm loss. Use $EY_k=A^kF$ to obtain the lower. A single reused random choice need not have that mean.

## 4. What is still required

Fix $M/m\to A_*>0$ in physical units, $k=\lceil K M^2\rceil$, $K>0$. Take $v$ any centered invariant row unit, including any normalized survivor after any wait. If $q=\|P^M v\|^2\ge1/2$, set $u=P^M v/\sqrt q$ and $F=M^{-1}\sum_{t=0}^{M-1}u(X_t)$. Each parity loss on $F$ is at most $2e(u)/M$ by conditional independence across released times and prediction with the next row as in RP294. The positive spectrum of $P$ gives $e(u)\le(1-q)/(2Mq)$ by summing powers. Hence
$$
               d_{R^k}(F)\le k\langle F,\Delta F\rangle
                         \le k(1-q)/(M^2q).                       \tag{6}
$$
A fixed positive lower on the left, uniform for every such unit and all sufficiently large sides at each fine cutoff, would bound $q$ away from one. First take stationary spatial limits and then refine, with convergence of means and translated Grams on a nontrivial total matched family. Centering and density would then give vacuum simplicity and an edge of at least $-\log q_*/(2A_*)$ if $q\le q_*<1$. No lower, match or independent verification is supplied by (1)–(5).

All estimates persist for simultaneous operations on independent copies with independent observation channels, by the same product variance and score proof and the pair specification in each copy. For a product of $n$ identical unit tests and a fixed list independently run on each copy the return amplitude is the $n$th power of the one-copy amplitude. Averaging a shared list instead gives a moment of its amplitude. Even the former only changes $1-\epsilon$ to loss at most $n\epsilon$ for real amplitude in $[0,1]$. Arbitrarily small deficits can escape square-root replication. At the first massless frequency of [CR294](critic294.md), $Mq_{\rm energy}\to0$ in lattice energy units, so (6) forces vanishing loss. The gapped Gaussian test there uses whole columns. Comparison with parity requires additional control of its conditional law. A static label present in every retained record survives all lists.

**Decision.** Retire the six-face sensitivity obligation for this comparison. Seek the lower on the single uniform update $R$ or disprove it by a gapped obstruction. Even the best input-specific list of the allowed type cannot fix vanishing loss there. Keep [GA30.5](activation30.md#limits-and-discrimination) and its separate zero-sector test in parallel. The finite diagnostics check noncommuting order, the independent score sum, product comparisons, the mean versus squared-norm distinction and resolvent endpoints. The first attempted numerical witness for failed power order, $p/4$ in the script's notation, still obeyed the square order. The exact counterexample uses $9p/20$. Same-lineage scrutiny of the pairing and score argument found no failing step conditional on HR195 (2). No formal standing.
