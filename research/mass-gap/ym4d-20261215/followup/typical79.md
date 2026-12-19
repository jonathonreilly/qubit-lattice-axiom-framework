# TP79. A lower bound seen by typical pairs of endpoints

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument on [EL79](likelihood79.md), [FD79](fold79.md), [UC79](current79.md), [SS79](spread79.md) and the spatial averaging consequence of [MA63 (1)](match63.md) under the inputs of [TR78](trace78.md). No framework premise or independent verification.

In the actual Wilson strip of EL79 use $i,d,b$ there, the information log ratio of the endpoint pair, its log ratio against the ordinary circle endpoints, and the conditional information log ratio of the prefix of length $k$ with the far endpoint given the near one. Use $1\le k<j$, $V=L^3$ and natural logs. The following probabilities use **one true strip**, with any auxiliaries in the proof integrated out.

## 1. Quantitative claims

For all sufficiently large $\beta,j$, take $r=\min(j,L_*)$ from [SS79 (1)](spread79.md). At each fixed choice of $k$, uniformly in the stationary Gibbs law,
$$
 \boxed{\displaystyle
 \Pr\left\{\frac1V\min\left(i,d,Va(2j)-i,\frac{b}{\min(k/r,1)}\right)
             < c r^{-3} e^{-Cj/r}\right\}
          \le \frac{C\beta j r^4}{L} e^{Cj/r}.}                   \tag{1}
$$
The constants are independent of $k$. For each fixed $\epsilon>0$, sufficiently large $\beta$ depending on it, $j\ge C_\epsilon L_*$, the exponential factors can use $\epsilon$ in place of $C$ with changed outside constants. For example on the growing range $j\le L_*$ the event that **both** endpoint costs are at least $c V j^{-3}$ has probability tending to one when $L/(\beta j^5)\to\infty$. The one-step information log has a simultaneous lower of $c V j^{-4}$. In this assertion the two costs are $i,d$. There is no claim of relative precision for a larger mean.

There is a separate spectral version at **fixed** $0<\beta<\infty$, for a jointly translation-ergodic law. Suppose $\mathbf 1_{[e^{-E},1)}(K)\ne0$ as in FD79, for some finite $E>0$. There are constants depending on this choice and the state such that for $j\ge2$,
$$
 \boxed{\displaystyle
 \Pr\left\{\frac1V\min(i,d,Va(2j)-i,b)<c e^{-2Ej}\right\}
                 \le C j e^{2Ej}/L .}                             \tag{2}
$$
Thus for $L\ge \exp((2E+\delta)j)$ with any fixed $\delta>0$ the positive-energy lower test survives on a set of probability tending to one. If positive energies reach zero, every strictly positive exponential growth rate of side is possible, with the energy chosen first. No independence between different spatial translates is assumed.

## 2. Two estimates used to pass to probability

For a real local gauge-invariant reading $F$ supported in a spacetime box of widths at most $w$, in a jointly ergodic stationary state, average its translates over a spatial cubic array of side $N$ at spacing $l$. With even $w\ge l$,
$$
 \left\|\operatorname{avg} F-EF\right\|_2
                 \le C\|F-EF\|_2\, w/(Nl) .                       \tag{3}
$$
Use the reflection and cone inputs (708), (710) in every orientation as in TR78 §2. First take the common stride $w$ in MA63 (1). Integrating out time bounds the centered spatial spectral density by $C\|F-EF\|_2^2/\max|p_i|$ in principal angles. Inside the cube of radius $1/N$ use one for the squared averaging multiplier and integrate the singularity. Outside it use $N$ for the reciprocal and $1/N^3$ for the integral of the squared multiplier by orthogonality. This proves (3) for $l=w$. In general use the least even multiple of $l$ at least $w$, of size at most $3w$. Split into residue classes in each coordinate and apply the norm triangle inequality. If $Nl<6w$, contraction suffices.

For the second estimate use the augmented trials and references in EL79 §2. For either one write $\ell$ for its log ratio. For every real test $B$ with $\int e^B d\widehat Q\le1$,
$$
               \Pr_{\widehat R}\{\ell<B-u\}\le e^{-u},\qquad u>0. \tag{4}
$$
This follows by integrating $e^{B-\ell}$. For $\ell_c$ the target log is $d$ and for $\ell_k$ it is $b$ on the copied prefix. Replacing $\ell$ by that target at further loss $u$ costs exceptional probability at most $C[1+\beta(j+n)L^2]/u$ by EL79 (4). In particular an extensive test on the augmented pair of strips controls the log on the actual finite endpoints or prefix. Discarding the cost of the extra shared future would not suffice at finite $L$.

## 3. Smooth test

Take $m,a$ as in UC79 and $j\ge 2am$. Use $n=m+1$ in EL79. In each cell replace the projected coefficient of SS79 by the actual future reading
$$
                        g_i=-m^{-1}\sum_{l=1}^m O_{j+l,i}.
$$
Here the subscript $i$ denotes the cell, unrelated to the log ratio. This coefficient is fixed by the variations and has the $C p$ bound of UC79 (4) **before** projection, by its martingale proof. On the augmented reference $U$ is drawn given $Y$ only, so the Haar substitution still gives $\int e^B d\widehat Q\le1$ for the log-density change $B$. Count the spatial score at zero half on each arc. Every changed plaquette and every frame entering its change then belongs to one arc together with the common $Y,U$. The two arc sums have the same marginal law as sums of translates in the actual state. This remains true when the second arc stops at $k$, because the change vanishes there and the depth on **both** sides is $h=\min(k,m)$, or $h=m$ for the circle.

Put $z=h/m$ and
$$
                    S=c_1 a^{-18} e^{-c_a(j+m)/m}\le1
$$
using UC79 (5). The first derivative of the expected change per cell is at least $S$. Indeed the cancellation in SS79 (5) holds with the true future fixed in the single-link integrations and the correlation is exactly the average of $Q(j+l)$ there. The expected absolute second derivative is at most $C/z$ by SS79 (6)–(8) and the unprojected moment bound. Use $\tau=c_2 z S$ with a small absolute $c_2$. Each expected half change is at least $c_3 z S^2$. Its absolute size is at most $C\beta m^4 z$ by the number of incident plaquettes and the bounded half trace, uniformly in the random rotations.

Take a cubic packing of $N^3$ cells at spacing $4m$ with a boundary margin, $N\asymp L/m$. In the nontrivial probability range we may suppose $L\ge Cj$. Each half change is a local gauge-invariant function of width $O(j)$ in the original strip. Apply (3) separately to each sum and use Chebyshev. Outside probability
$$
                    C\left(\frac{\beta j m^4}{L S^2}\right)^2
$$
the test $B$ is at least $c V z S^2/m^3$. For nonergodic states apply the estimate in the ergodic components of each **single actual marginal** and integrate. The Gibbs inputs hold on those components by the argument of TR78 §3, and the mean lower is uniform. The two copies need not be independent after this projection. A union bound suffices.

Use (4) with $u$ a sufficiently small constant times $V z S^2/m^3$. The added exceptional probabilities are bounded by $C\beta j m^4/(L S^2)$ since $z\ge1/m$ and $e^{-u}\le1/u$. Absorb the squared probability bound using the trivial upper one when necessary. This proves the lower for $d$ and $b/z$ under their actual laws. For $Va(2j)-i$ use EL79 (2) and its seam bound, or use (1) there and Markov with another fixed fraction of the same threshold.

For $i$ apply the prefix estimate at total length $j+m$ with $k=m$ and the same $m,a$. The new $S$ decreases by just the factor $e^{-c_a}$. Use EL79 (5), the lower tail $\Pr\{i(X;Y)<-u\}\le e^{-u}$ for the longer pair, and Markov for the error there. The shorter pair at separation $j$ has exactly the desired distribution by stationarity. Intersect the resulting estimates by a union bound on the true strip. This proves (1) by choosing $m$ as in SS79 §3, first at $a=4$, and for the improved exponents at sufficiently large fixed $a$.

## 4. Every fixed positive-energy band

Choose the fixed bounded local gauge-averaged mark of FD79 §3 so that $v=E(O_0\mid X_1)$ has nonzero spectral weight on $[e^{-E},1)$. Take $n=2$ and $g_i=-O_{j+1,i}$ from the common future including $Y$. Use the centered reference test $T$ of FD79 §2. Under the augmented reference, conditional on the complement of the active sets, the same independence and centering hold. Thus
$$
                    B=\sum_i(tT_i g_i-t^2 M^2 g_i^2/2)
$$
obeys (4), with $M\ge\|T\|_\infty$ and fixed packing spacing. The two terms of $T$ are on different arcs. By the true marginal property and transposition as in FD79 (3), with $g_i$ held fixed in the change at time zero,
$$
           E_{\widehat R} T_i g_i=-E_\eta O_0 O_{j+1}
                         =\langle v,K^{j-1}v\rangle\ge c e^{-Ej}.
$$
Choose $t=c' e^{-Ej}$ small enough. For the linear sum, (3) on each arc gives second-norm fluctuation per cell at most $C t j/L$. The quadratic loss is bounded deterministically by a sufficiently small multiple of $e^{-2Ej}$ per cell. Hence outside probability $C(j e^{Ej}/L)^2$ the test exceeds $c V e^{-2Ej}$. Apply (4), EL79 (4) and the same argument for $Va(2j)-i$ and $i$, using length $j+1$ and $k=1$ for the latter. This proves (2).

The two log ratios on the endpoints can both be extensive even though their sum is essentially fixed by the heat. At a fixed coupling the lower in (2) decays. It is consistent with a positive constant part of $J(j)$ as well as with vanishing residual. No matched exponential upper or uniqueness conclusion follows here.
