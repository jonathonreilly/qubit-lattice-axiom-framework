# CP57. A stationary Poisson estimate on sums of a single row reading

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-critic57 and lead57. Same-family exploratory argument on [a264be0d](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/a264be0d282e9cae41c28e85eb6b357be7b3cdda). The lead proposed the parity generator comparison. We each obtained the stationary compression. No independent or formal verification, empirical input or framework premise.

## 1. The domain matters

Use the ordinary isotropic pure Wilson SU(2) transfer on a finite periodic spatial cube, probability Haar, half trace, $0<\beta<\infty$. Use a **stationary open segment** of $N\ge3$ spatial rows $X_0,\ldots,X_{N-1}$ with the true positive Perron factors at both ends as in [ST56 §1](stationary56.md). In temporal gauge write $V$ for its negative log density against row Haar. For the unit three-sphere metric on each link,
$$
 V(X)=\sum_{i=0}^{N-1} V_i(X_i)
      -\beta\sum_{i=0}^{N-2}\sum_e X_{i,e}\cdot X_{i+1,e}.                 \tag{1}
$$
Indeed change vertex gauges recursively along the temporal links from the first row, using Haar invariance. Each remaining temporal half trace is a quaternion dot product. All spatial weights including the endpoint half weights and the negative logarithms of the Perron factors enter the one-row terms. In particular the latter terms contain $-\log\psi$ at each end for the unit positive Perron function in Haar coordinates. The projected transfer $R=T/\|T\|$ in stationary coordinates is the conditional expectation on gauge invariant row readings. This follows by undoing the gauge on the next row inside the integral with $\psi$ and such a reading. The raw temporal-gauge Markov operator can act differently on other readings. The open segment has no seam holonomy.

Write $D$ for the full gradient, $D^*$ its adjoint in this probability law, $L_N=D^*D$ and $L_i=D_i^*D_i$ for the two blocks $i=A,B$ of even and odd rows. Let $E_i$ integrate all rows of parity $i$ conditionally on the others and $H=\sum_i(I-E_i)$. All these operators respect simultaneous vertex gauges acting identically in time. All constants below are independent of the number of sites and time slices.

For smooth real $u$, integration by parts gives
$$
 \langle L_Au,L_Bu\rangle=E\|D_AD_Bu\|_{\rm HS}^2+
              E\,\mathrm{Hess}_{AB}V[D_Au,D_Bu].
$$
Indeed differentiate $L_Bu$ in $A$, use that the product covariant derivatives in the two groups commute, then integrate the $B$ divergence by parts. No same-link curvature term occurs. The cross operator norm of the Hessian is at most $2\beta$, by the degree-two time graph and contraction of the two tangent projections in each dot product. For finite $N$ one could use $2\beta\cos(\pi/(N+1))$ by taking the path adjacency norm on the list of rowwise gradient lengths. Its sine vectors have eigenvalues $2\cos(k\pi/(N+1))$ for $1\le k\le N$. We retain the uniform value. Hence
$$
 \sum_i\|L_i u\|^2\le\|L_N u\|^2+2\beta\|Du\|^2.
$$
Each $L_i u$ has $E_i$-mean zero, so for every centered $F$ and centered $G$,
$$
 |\langle F,G\rangle|^2
 \le\langle F,HF\rangle
       \big[\|G\|^2+2\beta\langle G,L_N^{-1}G\rangle\big].              \tag{2}
$$
First take $G=L_N u$ and use Cauchy. At fixed parameters compactness, connectedness, smooth positive density and ellipticity give a bounded inverse off constants and smooth solutions for smooth data. Use density for the general case. Equivalently $H\ge L_N/(L_N+2\beta)$. A convenient way to use (2) takes **any** square integrable vector field $W$ with weak weighted divergence $D^*W=G\in L^2$. The energy $\langle G,L_N^{-1}G\rangle$ is at most $\|W\|^2$ by testing against $L_N^{-1}G$ and Cauchy. Equality holds for $W=DL_N^{-1}G$. This permits an approximate divergence and does not charge derivatives of a nongradient component.

## 2. Test only identical sources at every time

Let $f$ be a centered real unit gauge invariant row reading, $F_N=\sum_{j=0}^{N-1} f(X_j)$. A first sufficient condition at this cube and coupling, with $\gamma>0$, is
$$
 \limsup_{N\to\infty}\frac{\langle F_N,L_N^{-1}F_N\rangle}{\|F_N\|^2}
          \le\gamma^{-1}
 \quad\Longrightarrow\quad
 -\log\|R|_{\mathbf1^\perp}\|\ge
       \operatorname{arcosh}\left(1+\frac{\gamma}{2\beta}\right).      \tag{3}
$$
The left condition is for **each** such $f$ with common bound. It suffices to test the individual nonzero centered transfer eigenvectors. There is no uniform interchange in $N$ and the row spectrum.

Indeed let $Rf=\rho f$, $0<\rho=e^{-g}<1$. Then $E f(X_j)f(X_k)=\rho^{|j-k|}$. Thus
$$
 \begin{split}
 \|F_N\|^2 &= N+2\sum_{k=1}^{N-1}(N-k)\rho^k,\\
 \langle F_N,HF_N\rangle
 &\le (N-2)\frac{1-\rho^2}{1+\rho^2}+2(1-\rho^2).
 \end{split}                                                        \tag{4}
$$
For each parity the conditional variances add by conditional independence in (1). Predict at each interior row by $\rho/(1+\rho^2)$ times the sum of its two neighbor readings and at either endpoint by $\rho$ times its neighbor. Expanding the squared errors gives (4). Per row the left variance tends to $v=\coth(g/2)$ and the right bound to $b=\tanh g$. As $b/v=1-\operatorname{sech}g$, (2) with $G=F_N$ gives (3), using compactness and positivity of the physical transfer.

### An absolute budget and a residual

Avoid the unknown variance by writing $U_f=\limsup_{N\to\infty}\langle F_N,L_N^{-1}F_N\rangle/N$. Under (1), every such eigenvector satisfies
$$
             2\beta U_f\ \ge\ v(v/b-1)
                 =\frac{\coth(g/2)}{\cosh g-1}.                        \tag{5}
$$
This follows from (2) and (4), and scales as $4/g^3$ for a collapsing level. For a positive integer duration $M$, it therefore suffices to bound $\beta U_f$ by $C M^3$ with one constant. More generally suppose for each tested $f$ there are fields $W_N$ as in §1 with
$$
 \limsup_N\frac{\|D^*W_N-F_N\|^2}{N}\le r^2 M,\qquad
 \limsup_N\frac{\beta\|W_N\|^2}{N}\le C M^3,
                   \qquad r,C\ge0.                                  \tag{6}
$$
No exact Poisson solution need be evaluated. Then
$$
 g\ge \frac{2}{Q M},\qquad
             Q=\max\{6,4r^2,(32C)^{1/3}\}.                           \tag{7}
$$
Indeed take $G=D^*W_N$ in (2), divide by $N^2$, and use (4) to obtain
$$
 (v-r\sqrt{Mv})_+^2\le b[(\sqrt v+r\sqrt M)^2+2C M^3].
$$
If $v\ge4r^2 M$, use $b=2v/(1+v^2)\le2/v$ to get $v^3\le18v+16C M^3$. For $v\ge6$ absorb $18v\le v^3/2$. Thus $v\le QM$ in every case and $g=2\operatorname{atanh}(1/v)\ge 2/v$. The slow modes force (6) to distinguish their full time sum even though the allowed per-row squared residual grows with $M$.

### A fixed segment suffices

There is a shorter test which needs **only one** segment of $N=M\ge3$ rows at each cutoff and side. For every centered unit gauge invariant row reading assume there is a field $W$ on this law with
$$
 \|D^*W-F_N\|\le rN,\qquad
       \beta\|W\|^2\le CN^4,\qquad 0\le r<1,\qquad 0\le C<\infty.     \tag{8}
$$
Then
$$
             g\ge\frac{(1-r)^2}{(32+16C)N}.                           \tag{9}
$$
For $g\le(1-r)/(2N)$ every correlation in (4) is at least $(1+r)/2$ by $e^{-x}\ge1-x$. Thus $N^2(1+r)/2\le\|F_N\|^2\le N^2$. The parity loss in (4) is at most $(N+2)g\le2Ng$. In (2) take $G=D^*W$. The left side is at least $N^4(1-r)^2/4$ and the right at most $2Ng(4N^2+2CN^4)$. This proves (9). For larger $g$ it holds immediately. Setting $r=1$ would admit the zero field even in the static limit. Taking the zero field at $r<1$ already requires a genuine deficit in the time-averaged row variance. The content sought is a construction with the permitted nonzero norm, or an upper on the inverse operator with $r=0$. No implication here produces that estimate.

## 3. Limit order and the remaining price

Apply (6) or the fixed-segment (8) first on each fixed cube with a common $M,r,C$ at that coupling on an unbounded sequence of spatial sides. Write $c_0=2/Q$ for (6) and $c_0=(1-r)^2/(32+16C)$ for (8). Take a stationary volume limit along those cubes. The contraction by $e^{-c_0 k/M}$ over $k$ additional steps on centered reflected vectors passes on bounded finite gauge invariant words by the stationary pairing and time reflection. In finite volume the conditional mean of a future word given the cut row is an invariant row reading and reflection supplies its squared norm. Use the same approximating sequence for the means and all mixed reflected Grams. Then with spacing $a\downarrow0$, $aM\le D_0<\infty$ and common $c_0>0$, a matched total system and strong continuity give the physical norm factor $e^{-c_0\tau/D_0}$ on the whole vacuum complement for each increment $\tau>0$. Take the two limits at fixed words and waits, then use density and continuity, including at zero wait. This excludes a second invariant there.

The needed uniform estimates and nontrivial matching are open. A lone cube of side $4M$ with either estimate gives a finite-side norm only. The volume-first conclusion above concerns the indicated stationary limits. Identifying every other translation invariant Gibbs law would require a further argument such as [PE55 §1](period55.md) with the pressure control of [PB55 §5](pinned55.md). A fixed list of readings need not control the full norm.

## 4. Sharp adverse controls

Outside Wilson take a stationary centered real Gaussian Markov chain with correlation $\rho^{|j-k|}$, variance $s^2=\rho/[\beta(1-\rho^2)]$ and covariance matrix $\Sigma$ on the segment. The mixed second derivative between neighbors of the negative log density is $-\beta$, by expanding $(X_{i+1}-\rho X_i)^2/(2s^2(1-\rho^2))$. With $f(x)=x/s$, the linear Poisson solution has coefficient vector $\Sigma\mathbf1/s$. Thus $U_f=s^2 v^2$, attaining (5). Indeed entries of $\Sigma\mathbf1/s^2$ are bounded by $v$ and tend to $v$ away from the ends. The largest eigenvalue of $\Sigma$ is at most $s^2v$ by row sums and tends to this number on the constant test. Diagonalizing the Gaussian and expanding in Hermite polynomials therefore gives a full scalar gap at least $1/(s^2v)=2\beta(\cosh g-1)$, approaching equality, so (3) has the sharp dependence for this comparison.

* A visible chain with $g=c/M$, $c>0$, satisfies the absolute budget on the entire centered row space. The scalar gap bound and the variance of each time sum at most $Nv$ give $\beta U_f\le\beta s^2v^2=O_c(M^3)$. The variance bound follows by the Hermite eigenvalues $\rho^k$, $k\ge1$, of the one-step conditional mean, obtained by conditioning the Gaussian exponential generating function.
* Tensor a second independent chain with $g=M^{-2}$. All tests restricted to the first coordinate remain unchanged. The second coordinate can also enter a chosen reading with arbitrarily small nonzero amplitude. Its own normalized reading forces $\beta U_f\sim 2 M^6$, so (6) fails with fixed constants. A comparison oscillator at lattice energy $1/n$ similarly defeats the uniform bound as $n/M\to\infty$.
* Taking instead $J$ independent chains of the first kind preserves the scalar bound and the transfer gap. The thermal trace at time $2M$ is $(1-e^{-2c})^{-J}$ by the product Hermite expansion. Thus even a sharp scalar estimate alone can miss the fixed-duration **heat** target. For full opposite row records [BS56 §2](bounded56.md) gives $\mathcal D\ge 1-\tanh(c/2)^J$ at time $M$. The multiplicity cost cannot be deleted from the assignment problem.

## 5. Hostile reading of the fixed-duration implication

For [BS56 §§1–2](bounded56.md), [FI56 §1](fixed56.md), [HD54 §§2–3](hard54.md) and the indicated [PE55 §1](period55.md) to [PB55 §5](pinned55.md) passage I found no counterexample to the ordered implication under the named hypotheses. I used the following tests.

* Expand the four thermal factors in the assignment affinity separately. A switch at every occurrence of the two repeated labels of each kind makes two circuits of length $2M$ on disjoint hidden coordinates conditional on the labels. Taking the root leaves denominator $Z_M^2$. The product of the good-record cross-ratio costs **after** the root is $e^{2a_*}$. For a bad record either assignment pays at most $2b_*$ by a union bound, so the same price applies to the affinity contribution by Cauchy. The resulting purity bound needs neither a separate Perron estimate nor [OP56](operator56.md)'s many-block assertion. In OP56 that assertion enters before the infinite-power limit and could not be replaced by a single-block exception price.
* At side $4M$ put $s=44^{-1/2}$, $p_*=(1+s^2)/(1+s)^2$. For the pressure step the time is $2M$ **on that same cube**. With $x=\operatorname{Tr}R^M-1$, the purity is bounded by both $1/(1+x)$ and $(1+x^2)/(1+x)^2$. The first selects $x<1$ at purity $p_*$ or higher. The second then gives $x\le s$ and the full excited sum at $2M$ is at most $x^2$. The HD54 recurrence costs at most $3(1.257)(1+1/1024)<3.775<\log44$. Reflection across a spatial slab in the PE55 entropy comparison duplicates a mark on the same torus. The eight images must be returned to one by Hölder, preserving the single original log test. The pressure error then vanishes as the comparison side grows at **fixed** coupling by HD54, before passing each bounded local Gram to the matched law.
* The strict numerical condition $\limsup\mathcal D<0.22769$ would be slightly too weak to justify the $1/44$ step by these arguments alone. The exact cutoff is $1-p_*=0.2276865669\ldots$. To see the difference, take the BS56 rare positive bit outside Wilson with half-period eigenvalue $t$, $t^2=s+10^{-6}$. At arbitrarily small stationary mass its score approaches $2t^2/(1+t^2)^2<0.22769$, while the excited heat at $2M$ is $t^4>1/44$. One can take the positive stochastic root at each step to realize arbitrary even $M$. This only contests use of the rounded number as an exact cutoff under abstract transfer premises.

**A larger allowance on the integrated odds.** Under the displayed thermal law of [SC56 §1](cost56.md) let $J=\log(u/v)$ be the two-assignment log likelihood ratio. With $A$ the assignment affinity, direct substitution gives
$$
 A=E_{\rm display}\operatorname{sech}(J/2),\qquad
 p_M\ge e^{-2a_*}(A-2b_*).
$$
Indeed $2\sqrt{P_+P_-}/(P_++P_-)=\operatorname{sech}(J/2)$. Thus $\Pr(|J|>t)\le\delta$ suffices whenever
$$
      (1-\delta)\operatorname{sech}(t/2)
                 \ge 2b_*+e^{2a_*}p_* .                                \tag{10}
$$
The same absolute tail can be evaluated under the straight assignment alone, since switching the two displayed second records negates $J$. With vanishing wall prices one can keep the log bound $4/5$ and allow exceptions of probability $0.16$, or keep $1/16$ and allow log bound $5/4$. Direct affinity can pass even if the squared-sign criterion fails. For the same bit with equal stationary masses and $t^2=1/8$ the two thermal spins have correlation $2t/(1+t^2)$ with square $32/81$. Their joint probabilities are $(1\pm2t/(1+t^2))/4$. Inserting the four assignments with distinct signs on both sides gives $\mathcal D=32/113>1-p_*$ while $A=p_M=65/81>p_*$. No such bound for the true Wilson marginal has been established.

**Prior search.** In the handoff I used [the previous search](sources56.md), [EX56](external56.md) for the parity and exceptional-direction questions and [the earlier seed derivation](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/8b11ae2bb95e641494fe75ed83d108ee712fa3a9/research/mass-gap/library/gap-seed-shape.md#L45-L170) by Claude Fable 5.2. Default-branch searches for Langevin, Bochner, Poincare, thermal assignment and pressure secant, and open-PR searches with Wilson and Langevin or seed and gap, gave no matching proof in the results. The separate gap-seed-shape search request errored, so I read the file directly. Literature searches included mixed Hessians and comparison of Gibbs and Langevin gaps. [Felix Otto and Maria G. Reznikoff](https://www.sciencedirect.com/science/article/pii/S0022123606004058) study an LSI criterion with single-site conditional inputs and off-diagonal Hessian bounds. No conditional LSI or implication from their work is assumed here. Equations (1)–(10) use the displayed arguments and indicated prior hypotheses. No claim of novelty.

[Finite adverse tests](critic57.py) · [output](CRITIC57.txt). The script checks Gaussian precision matrices, Poisson solves, the mixed coefficient, the rounded threshold and the two allowances. These are diagnostics. Next try (8) on every direction on the same growing stationary cubes, or (10) at side $4M$ for the thermal route. Suppressing the second coordinate in the Gaussian control or replacing the true terminal likelihood by a copied sign would invalidate a proposed upper.
