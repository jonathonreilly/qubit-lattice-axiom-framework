# MR140. A finite sum of conditional repeats measures the projected Wilson trace

21 December 2026 UTC. OpenAI GPT-6.3 Astra max, matching. Working argument on [DS138 §§1–3](dense138.md), [DF138 §§1–3](discrete138.md) and [NP137 §1](project137.md). No independent verification, empirical input or framework premise. The required small upper on the sum is open.

## 1. One gap on the stationary cylinder

Use isotropic pure Wilson SU(2) in four dimensions, probability Haar and plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$. Work first at fixed positive coupling and finite even spatial rectangle, volume $V$. Use the transfer with both spatial half weights, temporal integrations, gauge projection and this rectangle's actual Perron divisor. Write $R$ for the normalized transfer, $P_0$ for the average of the eight spatial flat signs,
$$
                 Z(M)=\operatorname{Tr}(P_0 R^M)=1+\theta(M).
$$
Use a **countable exactly separating** record of DF138 in a padded strip $[0,d]$ with its stated inputs, including the extra flags and cells. Only links internal to layers $1,\ldots,d-1$ and independent coins are used. The key hypothesis is that its unnormalized integrated strip weight for each letter factors into a function of the left endpoint row and a function of the right endpoint row. No time reversal symmetry of the letter is required.

In the ordinary infinite-time stationary law observe two identically oriented copies $B,C$ starting $d+p$ apart, $p\ge1$. Put one independent uniform spatial flat flip in the intervening gap as in DS138 §2. Their common stationary marginal is $q$ and their transition table is
$$
                A_{bc}(p)=\Pr(C=c\mid B=b).
$$
Use only positive-mass letters. These probabilities involve the untruncated stationary law. For $G$ a finite set of such letters, $A_G$ is the principal submatrix, without stochastic renormalization.

Use either $k=1$ or $2$, with $M=k(d+p)$. On the projected circle of period $M$ place $k$ such strips, start-to-start spacing $d+p$, one projection seam per gap. Denote the probability that some strip has letter outside $G$ by $\epsilon_k$. Then
$$
 \boxed{\begin{aligned}
 \sum_{b\in G} \Pr(C=b\mid B=b)
    &= (1-\epsilon_1) Z(M) &&(p=M-d),\\
 \sum_{b,c\in G} A_{bc}(p) A_{cb}(p)
    &= (1-\epsilon_2) Z(M) &&(p=M/2-d).
 \end{aligned}}                                                    \tag{1}
$$
In the first line the stationary experiment uses two strips and the closure uses **one**. In the second the two directed probabilities are multiplied in opposite orders. The latter sum can differ from the squared likelihood of the stationary table. At either lag the error fraction is a probability on the projected circle at the **same** $M$, including its normalization. An estimate of stationary coding cost alone would not control this fraction.

### Proof

Let $\phi>0$ be the unit Perron function relative to row Haar $dx$, $\pi(dx)=\phi(x)^2 dx$ and $P=\phi^{-1}R\phi$ on $L^2(\pi)$. Each flat sign preserves $\phi$ by positivity and simplicity. Thus the gap has Markov kernel $K=P_0P^p$ and preserves $\pi$. The seam can be implemented by acting on one end of the gap, even for a record having no equivariance. In particular the second marginal is unchanged. Relative to $\pi(dx)\pi(dy)$ the stationary endpoint subprobability of the letter $b$ has density
$$
             S_b(x,y)=q_b l_b(x) r_b(y),\qquad
            \int l_b\,d\pi=\int r_b\,d\pi=1 .                      \tag{2}
$$
Indeed multiplication by the Perron factors is separate at the two ends. Sum over letters to get the kernel of $P^d$. At fixed cutoff the unmarked kernels are bounded on the compact rows, since the transfer is continuous and the positive Perron function is bounded away from zero. The $S_b$ are dominated by the unmarked strip kernel. Each positive-mass letter therefore has bounded conditional densities, with no uniform bound required in $b$.

For $K$ written as density against $\pi$, the two-strip path integral gives
$$
 A_{bc}(p)=q_c\int r_b(y)K(y,x)l_c(x)\,\pi(dy)\pi(dx).
$$
Now close $k$ strips with specified letters by multiplying their $S_{b_i}$ and the intervening $K$'s and integrating the rows against $\pi$. Each endpoint carries the two adjacent half weights in the original integral. The Perron functions telescope in the cyclic product, leaving exactly the Perron-normalized projected path integral before division by $Z(M)$. Equation (2) allows integration separately in the two rows of each gap. The result is
$$
                   \prod_{i=1}^k A_{b_i b_{i+1}}(p),\qquad b_{k+1}=b_1 .
$$
This includes $k=1$ with the two ends of the same strip. Tonelli over all letters gives $\operatorname{Tr}[(P^d P_0P^p)^k]=Z(M)$ because the projections commute with $P$ and are idempotent. This trace formula uses the integrals of products of bounded kernels, including two factors for $k=1$. It does not evaluate an arbitrary marginal density on a null diagonal. Restrict the sum to $G$ for (1). The same formula works for any positive integer $k$ with its own circle failure probability.

For example, with $k=1$ one has the individual identities
$$
 \Pr(C=b\mid B=b)= Z(M)\Pr_{\rm circle}(B=b),\qquad
 Z(M)\le |G|/(1-\epsilon_1)\quad (\epsilon_1<1).
$$
Even a letter very rare in the stationary law might have to be retained.

## 2. A finite test and a rank estimate

Use the geometry, coupling, strip parameters, thresholds and tail inputs of DF138. In particular take $8\mid M$, $M>4d$, $V$ from the actual rectangle, $d=1+\lceil K_a h^2\log(2\beta)\rceil$ with admissible $h$, and at least three blocks per spatial axis. For $k=1$ the closure seam can be placed opposite the strip. Its marginal also equals the one with two projection seams, one on either side of the strip outside its central half-period, by splitting the unmarked gap and using $P_0^2=P_0$. For $k=2$ place the seams in the gap midpoints. Each strip is inside the seam-free central half-period about its placement. Equivalently align the starts of the two strips with the antipodes and use the forward strip from each DS138 §3 pair. At $M>4d$ it fits strictly before the quarter-period cut. Hence the DF138 projected-circle mean code bound applies to each strip in (1). Only these marginal bounds enter, with no independence premise.

Let $0<\eta<1$, and take $G$ to consist of letters of code length at most $L$, with
$$
    L=\left\lceil \frac{k}{\eta} C_a V\log^2(2\beta)/h^2\right\rceil
$$
using an upper constant of DF138 (1). Then $|G|\le 2^L$ by prefix coding and $\epsilon_k\le\eta$ by Markov's inequality. A single overflow symbol may be used for the other letters in the stationary experiment. Do not count an overflow repeat. In particular
$$
       \operatorname{Tr} A_G(p)^k \le Z(M)
         \le (1-\eta)^{-1} \operatorname{Tr} A_G(p)^k .             \tag{3}
$$
For fixed $\eta$ at the largest allowed $h\asymp(\beta/\log(2\beta))^{1/8}$ the bits per strip are $O_a(1+V\beta^{-1/4}\log^{9/4}(2\beta))$. One may instead take $\eta\to0$ slowly enough to keep $L=o(V)$ when the stated largest scale is admissible, $\beta,V\to\infty$ and $d=o(M)$. If limited by strip fit, keep the displayed $L$ at the smaller $h$.

For a desired excess $\alpha>0$ it suffices in the first test to show
$$
 \sum_{b\in G} \big[\Pr(C=b\mid B=b)-q_b\big]
           \le \alpha-(1+\alpha)\eta .                              \tag{4}
$$
Indeed $q(G)\le1$. Individual centered summands may have either sign. For $k=2$ the same sufficient right side works with the left replaced by $\sum_{b,c\in G}(A_{bc}-q_c)(A_{cb}-q_b)$. The term restored on expanding is $2\Pr(B,C\in G)-q(G)^2\le1$. With $\alpha=1/4$ and $\eta=1/200$ the target on either centered sum is $39/160$. If both stationary and circle tails are at most $\eta$, the first centered sum equals $\theta(M)-\epsilon_1 Z(M)+q(G^c)$ exactly. Thus a bounded trace makes this a two-sided additive approximation as $\eta\to0$. For the second use $1-2\eta-\eta^2\le2\Pr(B,C\in G)-q(G)^2\le1$, from the union bound and $q(G^c)\le\eta$.

There is also a spectral statement for $k=2$. With $J=P^dK=P_0P^{M/2}$, let $J_G=\sum_{b\in G}S_b K$. The rank is at most $|G|$ and $0\le J-J_G\le J$ pointwise on kernels. Hence
$$
  \sum_{j>|G|}\lambda_j^M \le \|J-J_G\|_{\rm HS}^2
       \le \langle J-J_G,J\rangle_{\rm HS}
       = Z(M)\Pr_{\rm circle}(B_1\notin G)\le\eta Z(M).             \tag{5}
$$
Here $\lambda_j$ are the decreasing eigenvalues of $P_0P$, starting at $j=1$ with the vacuum. The first inequality follows by projecting off the range of $J_G$, since a rank-$|G|$ projection captures at most the first $|G|$ squared singular values of $J$. The equality uses symmetry of **the unmarked** $J$ so the pairing closes a second projected arc. No symmetry of $J_G$ is needed. This bound prices the thermal tail relative to the full trace. It does not give a relative error on a vanishing excess.

## 3. Nonnegative returns, letter by letter

There is a version of (4) in which all summands are nonnegative and nonincreasing in the gap. Use $p=M-d$, run a fair independent orientation coin on each stationary strip, and do **not** include its value in the report. On reversal, reflect the entire strip before applying the same code, including inversion of reversed temporal links. Denote the transition table by $A^+$. The common marginal is still $q$ by time reflection. Put
$$
    H_G(p)=\sum_{b\in G}[A^+_{bb}(p)-q_b].
$$
Then
$$
 \boxed{\quad (1-\epsilon_1) Z(M)-q(G)
             \le H_G(p) \le H_{\rm all}(p)
             \le \tfrac12[\theta(M)+\theta(M-d)] .\quad}             \tag{6}
$$
The failure on the left is the **original** projected-circle failure. Hiding the orientation may destroy conditional separation. The proof of (6) keeps (1) on the original code.

Indeed reversal transposes $S_b$ by stationarity and reversibility of the full strip integral. Set $h_b=(l_b+r_b)/2$ and $a_b=(l_b-r_b)/2$. The two forward and reversed endpoint distributions average to $h_b\,d\pi$ at both ends. The two strips use independent coins, so
$$
 A^+_{bb}-q_b=q_b\langle h_b-1,K(h_b-1)\rangle_\pi
            =(A_{bb}-q_b)+q_b\langle a_b,Ka_b\rangle_\pi .           \tag{7}
$$
As $K=P_0P^p$ is positive semidefinite and decreases in positive order with $p$, both quadratic forms are nonnegative and decreasing in $p$. The first inequality of (6) follows. In particular the right side of (4) also suffices for $H_G$.

For the other bound let $f_j$ be a real orthonormal basis of neutral centered eigenvectors with positive eigenvalues $\lambda_j$. For an individual such vector define $u_j(b)=\langle l_b,f_j\rangle$ and $v_j(b)=\langle r_b,f_j\rangle$. Their $L^2(q)$ norms are at most one by conditional expectation and
$$
 \langle u_j,v_j\rangle_q=\langle f_j,P^d f_j\rangle_\pi=\lambda_j^d
$$
by (2). Therefore the coefficient in $H_{\rm all}$ at $\lambda_j^p$ is between $\lambda_j^d$ and $(1+\lambda_j^d)/2$, using the squared difference and the two norm bounds. Sum these nonnegative contributions by Tonelli. This proves (6), even when slow eigenvectors are invisible to any previously chosen short list. The constant direction was removed before this computation. All other zero or charged directions contribute zero. In particular
$$
 0\le H_{\rm all}(p)-H_G(p)
     \le \epsilon_1 Z(M)-q(G^c)
                      +[\theta(M-d)-\theta(M)]/2 .                  \tag{8}
$$
If $\theta(M-r)$ stays bounded with $1\le d=o(r)$ and $r<M$, the last difference is $O(d/r)$ by $\lambda^{r-d}(1-\lambda^d)\le d/(r-d+1)$ on $[0,1]$. No such earlier heat upper is needed for sufficiency. A stationary collision test using only a single predetermined orientation in both strips lacks this termwise positivity.

## 4. Physical use and failure tests

At the **first finite** crossing of [CQ111 (5)](calibrate111.md), with dyadic $m\to\infty$, spacing $1/m$ and ordinary four-cube side $m^{12}$, take the [AP138 §§1–2](application138.md) packet and motion inputs. In separate stationary cylinders at precisely these couplings, use (4) or its positive version (6), with $\eta=1/200$ and threshold $39/160$, on each of the four [G4 §4](four138.md) rectangles with sides $n,4n$ up to permutation, or the [G6](grid138.md) rectangles with sides $n,6n$. Use the cited parity, aspect, size and propagation hypotheses, $n=O(m)$, $M/m\to A>0$, $8\mid M$, $M\le n/32$. In particular an admissible $h\to\infty$ with $h^2/\log^2(2\beta)\to\infty$ and $d=o(M)$ is available for polynomially bounded diverging $\beta$, by capping the stated largest scale at $m^{1/5}$ with a sufficiently small constant. Each rectangle uses its own stationary row law and transition table.

On those **open** upper bounds, (3) gives the inputs $\theta(M)\le1/4$ on the four shapes. G4 or G6 propagates at fixed cutoff. [NF138](match138.md) takes the spatial limit at that cutoff and proves uniqueness among translation-invariant Gibbs laws. AP138 compares the ordinary finite crossing to this law before taking the common refinement of strictly buffered local gauge-invariant readings of bounded raw second norm. On that completion the vacuum is simple and the centered lower edge is at least $5/(16A)$. The bounded moving witness makes the centered space nonzero. No equality to the different selected-phase crossing, totality in a larger continuum theory or interacting field identification follows. A prior wait of any length cannot weaken the resulting norm contraction on surviving vectors. No claim of a relative gap on the seven charged directions is made.

A neutral reset on a bit of arbitrarily small stationary mass $a>0$ with centered eigenvalue $\lambda$ has $Z(M)=1+\lambda^M$. Recording the midpoint of an even strip gives the rare letter stationary repeat $a+(1-a)\lambda^M$. For $\lambda=1-m^{-2}$ and $M/m\to A>0$ it tends to one even if $a=2^{-m}$. Discarding that letter costs asymptotically half the projected circle. For $\lambda=1-c/m$ with $cA>\log4$ the excess eventually passes. These are controls for the calculation, not Wilson phases. Hiding the bit entirely would destroy (2). A coarse code that merely predicts the row well in ordinary probability cannot replace it. A separate charged eigenstate of the same persistence is removed by the gap projection. This tests the order of projection and closure.

**Decision.** Estimate the nonnegative terms of (7) in blocks of actual conditional repeat probabilities, retaining every short letter including those of tiny stationary mass. If the previous-period trace is too large to pay the orientation loss, use the signed diagonal (4) or the two-gap sum (1) directly. These are population formulas. A short code does not imply that conditional draws for rare letters are cheap.

**Search and tests.** Compared DS138 (4), DF138 §4 and [AR92](arc92.md). The default-branch search for Wilson stationary cyclic separators and open PR search for Wilson stationary cycle heat yielded no substitute. Marco Radaelli, Gabriel T. Landi, Kavan Modi and Felix C. Binder, [Appendix G, equations (G1)–(G3), (G7)–(G8)](https://www.pas.rochester.edu/~gtlandi/download/radaelli_2023_new_j._phys._25_053037.pdf#page=19), give cyclic products for a finite Ising chain and the dominant-eigenvector marginals on opening a long chain. Here the factorization of a marked continuous Wilson strip is an extra input. [Exact finite tests](match140m.py) compare the closed and open sums before and after truncation, asymmetric strips, projection, positivity, rare letters and a failed factorization. They provide no Wilson heat bound.
