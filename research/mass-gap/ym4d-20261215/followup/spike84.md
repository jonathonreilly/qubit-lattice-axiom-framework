# SP84. A genuine zero-noise concentration in the changed two-arm class

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working counterexample to an inference, independent check outstanding. Use the modified arm inputs of [PC84](parity84.md), its gauge-invariant letter $t_i=x_i\cdot v_i$, convolution inverse and notation. Compare [BN83](bins83.md) for a change of conditional information at a one-channel threshold. Here both arms are retained, and the threshold is crossed by heating the **starting row**.

## 1. Quantifiers

Fix $\beta>0$ with $q<1$ in [AP84](approx84.md). There are modified examples with $n$ disjoint letters and $N\asymp_\beta n$ on even spatial tori tending to infinity. They have the original spatial exponent $V$, original first temporal kernels, identical arms, smooth positive gauge-invariant mixing densities with bounded one-link ratios, and the correct normalized square. The opposite row $Z$ is independent. In the notation of [DP84](display84.md) set $p=D\log P_Y(X)$ for the conditional label density $P_y$, $F_t=E[p\mid X(t),Y,Z]$ and $J_*(t)=E|F_t|^2/N$ as there. Then
$$
 \boxed{\quad J_*(0)\ge c_\beta,\qquad J_*(n^{-2/5})\le C_\beta n^{-1/5}.
       \quad}                                                       \tag{1}
$$
All clean projections of $p$ of total degree below $c'_\beta n$ vanish. The analogous statement holds for the difference $r$ with both labels allowed. **Nevertheless** the averaged estimates [DP84 (1)](display84.md) and [NW84 (1)](window84.md) both hold uniformly on this sequence. The opposite prediction $m=DV/2$ even has bounded range. For the curvature in NW84,
$$
                       \liminf_n K(n^{-2/5})>0 .                   \tag{2}
$$

This changes the factors beyond the two starting steps as in PC84 §5. In this same small-coupling range AP84 (2) proves a stretched exponential on the **actual** tori. Thus the example cannot be attributed to the unrestricted bridge.

## 2. One letter per sign

Use PC84 §§1–2 with just one letter per block. Denote the independent binary letters by $u_i$, their signs by $\sigma_i=(-1)^{u_i}$ and the positive polynomial strength by $\lambda$. Then $g=1$, so the starting law is exactly $\mu(dx)\propto e^{V(x)}dx$. Given $X$, the signs in one arm are independent with means $\lambda t_i(X)$ of magnitude at most $1/2$. The full sign score is
$$
      S=\sum_i S_i,\qquad S_i=D\log(1+\lambda \sigma_i t_i).
$$
The vector supports are disjoint. Each $S_i$ is bounded, has zero conditional mean given $X$, and $E|S_i|^2\ge c_\beta>0$ by the nonzero central derivative in PC84 §1 and bounded local energy. For any subsequent label channel depending only on $u$, $p=E[S\mid X,Y]$.

Use nats and write $b(z)$ for the entropy of a sign of mean $z$. Set $H_n=\sum_i E_\mu b(\lambda t_i)$. We have
$$
  c_\beta n\le H_n\le (\log 2-c_\beta)n,\qquad
             \operatorname{Var}\Big(\sum_i b(\lambda t_i)\Big)\le C_\beta n .
$$
For the upper entropy bound use $\log 2-b(z)\ge z^2/2$ and the same local lower bound on $E t_i^2$. For the variance, apply the conditional martingale range argument of AP84 §4 just on the three-dimensional spatial law. The interaction graph has fewer neighbors and the same per-neighbor bound by the single-link proof there. The bounded differences of this sum have squared sum $O_\beta(n)$. The same variance bound holds for $\sum_i |v_i|^2$, and its mean is bounded below by $c_\beta n$ by PC84 §1.

Encode the signs by a random affine binary map $B$ to $k$ bits, with independent fair matrix and offset, where
$$
                    k=\left\lceil(H_n+n^{11/20})/\log 2\right\rceil .
$$
Distinct inputs have independent uniform images by the offset and the fair product of each row with their nonzero difference. Call the image $L_0$. Encode its $2^k$ possibilities into $n$ signs with pairwise distance at least $\epsilon_\beta n$. This is possible for large $n$ by the ball bound of PC84 §3 and greedy removal of one ball per word, since $k/n$ is bounded below one. Use $l$ independent disjoint plaquette readings per output sign on $Y$ as in that section, so that given $L_0$ the label is independent of the hidden input and $X$. Choose the fixed $l$ large enough that $2^n\alpha^{l\epsilon_\beta n}$ decays exponentially. The probability of mistaking $L_0$ by maximum likelihood is bounded by this quantity for every input, since each competitor wins only where its likelihood dominates, with probability bounded by the pairwise square-root integral. Choose the spatial sides with room for all these readings in advance using any upper rate bound coming from the local estimate above. The value of $H_n$ refers to those sides.

At the clean row the surprise $-\log\Pr(u\mid X)$ has mean $H_n$ and variance at most $C_\beta n$ by conditional independence, bounded single-letter surprises and the variance estimate. With probability $1-O_\beta(n^{-1/10})$ it is at most $H_n+\frac12 n^{11/20}$. For given $X$ the number of inputs below this threshold is at most its exponential. The expected probability of collision with any other member of that list, averaged over the maps, is at most $\exp(-n^{11/20}/2)$. Thus given $X,Y$ one can estimate the whole vector with mean error probability $O_\beta(n^{-1/10})$. In particular the averaged squared error of the posterior estimate of $S$ is $o(n)$ by the uniform bound $|S|^2\le C_\beta n$. This gives the clean lower bound once a good map is selected.

## 3. A more informative heated reading

Let $\tau=n^{-2/5}$. Give the observer $D_0$ consisting of every link of $X$ except the $n$ central links, plus the heat readings at those centers at time $\tau$. From this one can simulate the complete heated display by independent noise on the remaining links. Also give $L_0$ itself, which suffices to simulate $Y$.

Given the clean noncentral links the centers are independent, each with a one-link density bounded below by $e^{-8\beta}$ relative to Haar. The other factors in the hidden sign posteriors use only their own neighborhoods. Thus the signs remain independent given $D_0$. Write $h_i=b(E[\lambda t_i\mid D_0])$. Conditionally on the noncentral links,
$$
         E[h_i-b(\lambda t_i)\mid X_{\rm off}]
                             \ge c_\beta \tau |v_i|^2 .             \tag{3}
$$
Indeed $-b''(z)\ge1$, so the gain is at least half the mean conditional variance of $\lambda t_i$ after this observation. For any predictor of that letter, the integrated squared error is at least $e^{-8\beta}$ times its error for a uniform initial center, with the same heat kernel. Minimize there. The Haar error is $\lambda^2(1-e^{-6\tau/\beta})|v_i|^2/4$, since the linear functions are sphere eigenfunctions of eigenvalue three. This proves (3).

With probability $1-O_\beta(n^{-1/5})$ the noisy surprise $-\log\Pr(u\mid D_0)$ is at least
$$
                   H_n+c_\beta n^{3/5}\ge k\log 2+c'_\beta n^{3/5} . \tag{4}
$$
For detail, $\sum |v_i|^2$ exceeds a positive multiple of $n$ except with probability $O_\beta(1/n)$. The conditional mean of the clean entropy sum given $X_{\rm off}$ has variance $O_\beta(n)$ by contraction. Use (3) to raise it by a positive multiple of $n^{3/5}$. Both the fluctuations of $\sum h_i$ given $X_{\rm off}$ and those of the noisy surprise given $D_0$ have variance at most $C n$ by conditional independence and boundedness. Apply Chebyshev to all three fluctuations at sufficiently small constant multiples of $n^{3/5}$. The constants in (4) may be reduced.

Fix $D_0$. Keep only conditional input masses $\pi_u=\Pr(u\mid D_0)$ no larger than $2^{-k}e^{-c'_\beta n^{3/5}}$, and let $v$ be the discarded mass. For any one sign $i$, the expected sum of absolute differences between the law of $(\sigma_i,L_0)$ and the law of $\sigma_i$ times an independent uniform image is at most
$$
                      2v+\sqrt{2}\exp(-c'_\beta n^{3/5}/2).
$$
For the retained subprobability, each sign and image cell has its product mean, and the sum of cell variances is bounded by $\sum_{\rm kept}\pi_u^2$ by pairwise independence. Apply Cauchy on $2^{k+1}$ cells, then restore both discarded subprobabilities. Replacing the uniform image by the actual marginal costs at most the same bound again by projection. Integrating gives $O_\beta(n^{-1/5})$ by (4).

Given $D_0$ and $\sigma_i$, the mean of $S_i$ is bounded and is unaffected by giving $L_0$, because the remaining signs are conditionally independent of this center and sign. Before giving the image its mean is zero by conditioning first on $X$ and the independent noise. The last absolute-difference bound therefore bounds the expected squared norm of its prediction from $D_0,L_0$ by $C_\beta n^{-1/5}$, using boundedness to pass from first to second moment. Sum over the disjoint supports. The tower property with the independent display noise gives $F_\tau=E[S\mid X(\tau),Y,Z]$. Simulating these data from the more informative reading proves the upper in (1) in expectation over the maps.

## 4. Selecting the maps and checking the claimed separation

With probability tending to one every nonzero combination of the rows of the random matrix has weight at least $\epsilon'_\beta n$, by the same small ball bound and union over $2^k-1$ combinations. Each such combination is uniform before the selection. Markov's inequality applied to both averaged errors, allowing a fixed factor of four, therefore gives a single map for each large $n$ satisfying both bounds and the distance requirement. The label law depends only on the affine image, so the Fourier support lies in the matrix row space. PC84 §4 applies to $r$ and the same proof with $DP_y$ alone applies to $p$ since the constant differentiates to zero. This proves all clean projection claims. There is no small information density assumption in this example.

For the averaged claims, $J_*$ decreases with noise, so its average through $h\le1$ is bounded by $C_\beta\min(1,n^{-2/5}/h+n^{-1/5})$. If $L\le n^{9/4}$ then $M\le C_\beta n^{3/8}$ in NW84. For $h\ge M^{-1}$ the first term is at most $C_\beta/(Mh)$ and the second at most $C_\beta M^{-1/3}$. For smaller $h$ use boundedness. For any fixed interval length the integral is $O_{\beta,T}(n^{-1/5})$, which also fits DP84 (1) on this range. If $L>n^{9/4}$ approximate $F_t$ on the whole row with sup error per component $C_\beta\exp(-c_\beta\sqrt L/n)$ by AP84 (3), uniformly in time. Indeed the density in the ratio is a positive mixture of $e^V\prod_i(1+\lambda\sigma_i t_i)$ with label weights, rotated by heat. To apply the cube argument choose $\lambda$ at the start small enough that the factors stay above $1/2$ throughout the real cube even after orthogonal rotations. This is a fixed local polynomial condition. The insertion is the bounded local derivative of the sign log factor. The relative perturbation on the angle tube is bounded by the sum of coordinate increments times a fixed constant. As $N=O_\beta(n)$ this gives the stated error, with $\sqrt L/n>L^{1/18}$ on this range, sufficient for both claims.

Finally the clean conditional score given $Y,Z$ equals $p+DV$. The error of predicting $DV(X)$ by $DV(X(\tau))$ has squared norm $O_\beta(N\tau)$ by locality. Apply the Fisher identity NW84 (4) to this smooth positive density. As in NW84 (5), the square root of its integrated curvature differs from $\sqrt{J_*(0)-J_*(\tau)}$ by $O_\beta(\sqrt\tau)$. This proves (2). Spatial locality of the **intervening arm factors** was lost in making the image readings. This is a failure of an inference from averaged bounds and smooth starting interactions alone.
