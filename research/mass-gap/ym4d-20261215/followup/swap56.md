# XS56. Forgetting all endpoint choices on a sampled Wilson line

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-lead56 with the joint rare-event test of critic56. Working argument, same-family review only. [DS56](split56.md) · [TL25](timeline25.md) · [AG26](aligned26.md) · [Prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round56.md). No framework axioms, empirical evidence, independent review or formal verification.

## 1. The estimate

On the genuine isotropic Wilson SU(2) slab of DS56 with $\beta\ge2$, consider one arc of $L$ time steps with arbitrary spatial endpoint rows pinned and no pins inside. Fix the exterior of a line, including temporal links. Its endpoint kernel in transported frames is
$$
 K(x,y)=\int \exp\left(\beta\sum_{i=0}^{L-1}u_i\cdot u_{i+1}
                  +\beta\sum_{i=1}^{L-1} A_i\cdot u_i\right)
                 \prod_{i=1}^{L-1}du_i,\qquad u_0=x,\quad u_L=y .
$$
Use probability Haar and half trace. Separate endpoint factors cancel from the comparisons. For $\lambda$ as in DS56 set
$$
 q=\lceil 2/\lambda\rceil,\quad
 s=1+q\lceil\log_2(1+8\beta)\rceil,\quad
 g=-\tfrac12\log\tanh(17/\lambda),\quad
 b_L=e^{-L}+e^{-gL}.
$$
For $L\ge4s$, except on a set of actual exteriors of probability at most $e^{-L}$, simultaneously for **all** $x,x',y,y'$,
$$
     \frac{|K(x,y)K(x',y')-K(x,y')K(x',y)|}
          {K(x,y)K(x',y')+K(x,y')K(x',y)}\le b_L .                      \tag{1}
$$
The exception can be the failure of (1) itself, measurable using a countable dense set. In particular this event reads **no endpoint values of the line**. Its probability bound holds for every choice of the pinned spatial rows. Alternatively [CV56 (4)](critic56.md) permits replacing $\lambda$ throughout by $288\lambda$ since $\tfrac12\log20<2$. The constants remain very large. The claim is asymptotic in its usefulness.

## 2. How to change even very unlikely endpoints

For the original pins let $Q$ be the conditional line law on sites $1,\ldots,L-1$. By DS56 (1) and Markov, outside a set of exterior probability at most $e^{-L}$,
$$
 \log E_{Q\otimes Q}\exp\left(\lambda\beta\sum_{i=1}^{L-1}d_i^2\right)
           \le 3L ,\qquad d_i=|u_i-v_i|.                             \tag{2}
$$
Fix any such exterior and keep this **one** $Q$. For the same fields, let $P$ be the bridge with any alternative endpoints. Comparing the two boundary terms directly costs up to $8\beta$ in log density. We need only a logarithmic distance to remove this price.

Let $\mu$ be any law with $D(\mu\Vert P)\le L$, for relative entropy $D$. Write $D_j$ for the entropy of its marginal on $[j,L-j]$ relative to the corresponding marginal of $Q$. Thus $D_1\le L+8\beta$. For $j\ge2$ interchange the two paths on $[j,L-j]$ in $P\otimes Q$. The first interior marginal of the resulting law is that of $Q$. Data processing for $\mu\otimes Q$ against this interchanged law gives
$$
 D_j\le L + \beta E_{\mu\otimes Q}
             (d_{j-1}d_j+d_{L-j}d_{L-j+1}).                         \tag{3}
$$
In fact only the two crossing terms survive in the log ratio, each a dot product of differences. Both normalizers cancel. For $h\ge1$ and $h+q\le L/2$ sum through $j=h+1,\ldots,h+q$. Entropies decrease under restriction and each bond enters once. Hence
$$
 D_{h+q}\le L+\frac{\beta}q E_{\mu\otimes Q}\sum_{i=h}^{L-h}d_i^2
        \le L+\frac{D_h+3L}{\lambda q}\le \tfrac52L+\tfrac12D_h.
$$
The middle step is Jensen applied to (2) on those marginals, where the product relative entropy is exactly $D_h$. Iteration gives $D_s\le6L$.

For two independently sampled alternatives $P,P'$ with arbitrary and possibly distinct pairs of pins we now have
$$
   \Pr_{P\otimes P'}\!\left(\beta\sum_{i=s}^{L-s}d_i^2>17L/\lambda\right)
                    \le e^{-L}.                                    \tag{4}
$$
Otherwise condition this product on that event. The resulting law has entropy at most $L$ relative to the product. By the entropy chain rule both marginal entropies and the mutual information are each at most $L$. Apply the recursion to **each tilted marginal**. The joint core entropy relative to the product of the two $Q$ core laws is at most $6L+6L+L=13L$. Jensen with (2) now bounds the expected quantity in parentheses on the left, before thresholding, by $16L/\lambda$, a contradiction.

## 3. The exact order of the samples

Fix starting order $x,x'$ and allow both final orders of $y,y'$ with counting measure. Use the product of **raw** path weights, so each order has probability proportional to its product of kernels. For distinct endpoint pairs, the left of (1) is the absolute mean final sign. Coincident pairs give zero directly.

Condition on unordered pairs at all interior times. Internal ties have Haar probability zero. In any measurable ordering let $\Delta_i$ be the difference and $\sigma_i$ the actual order sign, with $\sigma_0=1$. Spatial fields cancel from the order dependence. The time term gives a constant plus
$$
              J_i\sigma_i\sigma_{i+1},\qquad
              J_i=(\beta/2)\Delta_i\cdot\Delta_{i+1}.
$$
This open Ising chain has independent bond signs by the bijection to successive sign ratios. Thus the conditional final mean is $\prod_i\tanh J_i$. This concerns a **single** line with sampled exterior held fixed. In two whole Wilson configurations a face can involve four signs. See the different obstruction in [PR28](parity28.md).

Under either final order (4) holds before conditioning on unordered pairs. Off that event, on the $L-2s\ge L/2$ core bonds, $\sum |J_i|\le17 L/(2\lambda)$. Concavity of $\log\tanh x$ on $x>0$ bounds the absolute product by $\tanh(17/\lambda)^{L/2}$, also valid if a bond vanishes. This proves (1).

## 4. An operator estimate for a whole color

Take any deterministic $k\ge1$ spatial edges with no two on a common spatial plaquette. Include **all temporal links** in the complementary record. Conditional on this record and the endpoints, the $k$ lines factor. Each kernel in (1) uses only the complementary record on the arc. Its law is the pushforward of the original one-line exterior law even when the other $k-1$ lines are integrated away. A union bound costs $k e^{-L}$.

In [OF55](outside55.md)'s four-arc bridge at stride $L$ with fixed outside rows, take $X$ as middle row and $Y$ as the two neighbors. Let $B$ be the complementary path including the fixed end rows. For $b_L<1$ put
$$
       \omega=2\operatorname{atanh} b_L,\qquad r=\min(1,e^{2\omega}-1).
$$
The failure event for the two inner arcs has probability at most $2ke^{-L}$ **conditional on $X,Y$**, since with such pins we are exactly in §1. On success each conditional pair kernel between one center and its two neighbors, given $B$, has log cross ratio bounded by $2\omega$ in absolute value. Its density factors into one weight on each side and the two inner kernels. Integrating the cross ratio inequalities against the other pair shows the joint density relative to the product of its true marginals lies in $[e^{-2\omega},e^{2\omega}]$. Thus the centered norm is at most $r$ by Cauchy. It remains so for their product by the constant/centered decomposition in [TL25 §2](timeline25.md). For every unit $f(X)$ it follows that
$$
    \|E[f\mid Y]\|^2\le
      1-(1-r^2)E\operatorname{Var}(f\mid B)+2ke^{-L}.                 \tag{5}
$$
Indeed add $B$ to the conditioning and apply the conditional norm to the centered remainder. On failure charge $E[|f|^2{\bf1}_{\rm fail}]$ by conditioning on $X$. There is no restriction on the rarity of a direction. Without a cross-color estimate, $f$ can already be $B$-measurable.

For a stationary application take the ordinary Wilson transfer $T$ on the finite torus, temporal links integrated, $R=T/\|T\|$ in Perron coordinates. The stationary path density has the two true ground state factors at its ends. With temporal links retained the transfer is represented by the original plaquette density. Conditional on spatial endpoint rows the ground state factors and spectral radius cancel. Let $B_0$ be all complementary links on $[-L,L]$, including temporal links, without selected endpoints. Write $F=f(X_0)$ for a slice reading of unit norm. Then
$$
   \boxed{\quad E\operatorname{Var}(F\mid B_0)
       \le 2 e^{2k\omega}\langle f,(I-R^L)f\rangle+2k e^{-L}.\quad}   \tag{6}
$$
Indeed except on a $B_0$ event costing at most $2ke^{-L}$ conditional on $X_0$ (pin all three rows first), the central product law given $B_0$ and selected endpoints has pointwise ratio in $[e^{-2k\omega},e^{2k\omega}]$ to that for any other endpoint choices. The unnormalized log ratio has oscillation at most $2k\omega$ by (1), and normalization removes its offset. The same bounds hold against the mixture given just $B_0$. Thus the squared deviation of $F$ from $f(X_L)$, integrated with endpoints fixed, is at least $e^{-2k\omega}\operatorname{Var}(F\mid B_0)$ on success. Charge the failure by the conditional second moment and use stationarity.

For $\beta\to\infty$ one may take $L$ the ceiling of a sufficiently large absolute multiple of $\log(2+\beta)+\log(1+k)$. Then $k\omega$ and $ke^{-L}$ tend to zero. On the entire band $R\ge e^{-aH}$ for fixed $H$ in physical units the loss in (6) is bounded by $aHL$ before its prefactor. Thus for $aL\to0$ the shared orthogonal projection error vanishes uniformly, also for normalized vectors after any waiting time in this band. This improves the multiplicative logarithms in [AG26 §§3–4](aligned26.md), using no marked-operator or near-alignment hypothesis. The record includes temporal links and the endpoints of the unselected lines. Neither an interacting scaling trajectory nor its matching is inferred.

## 5. Scope and falsification

The [soft duplicate](critic56.md) has both colors conditionally concentrated at every site and a stronger endpoint estimate than (1) for either color, with exactly the heat of an arbitrary positive-entry symmetric positive semidefinite matrix. Its product of rates $1/h$ is genuinely gapless even with simple vacuum, and a fixed rate gives a gapped control. Thus (5)–(6) cannot replace the joint angle. Estimate the part predictable from the shared complement. In particular seek a Wilson lower bound on simultaneous losses over several overlapping records on the **same** four-arc law, or work on the thermal order signal instead of all endpoint pairs. A large loss for each direction on a different law would not suffice.

Sources include the [prescribed-field comparison in DS56](split56.md), the conditioning and tensor cost of [TL25](timeline25.md), and the distinction in [LR55](line55.md) between copies of labels and independent conditional draws. Here both copies use a single exterior, two fresh conditionals and the same core. The cost of the change of boundary data is in (3), separately from averaging over exteriors. No efficient Wilson sampler is assumed. [Finite checks](swap56.py) · [output](SWAP56.txt) test the swap entropy, partition weights and signed product directly. No independent standing.
