# CC103. A zero-rate raw tail can conceal a positive rate after noisy observations

20 December 2026 UTC. Same-family working proof. Independent and formal verification open. This test of [RT102](tail102.md) uses a binary process with arbitrarily long spatial interactions. No framework or empirical input.

## 1. Scope

There is a single translation-stationary binary field $R_t(x)$ on $\mathbb Z\times\mathbb Z^3$ with the following properties.

* It is a local observation of a stationary reversible Markov chain of nonnegative spectrum in time. Each raw row is iid fair. Two rows converge locally to independent rows as their separation tends to infinity.
* Every pattern on any finite set $A$ of spacetime sites has conditional probability at least $\delta^{|A|}$ given the entire complement, for fixed $\delta>0$. The raw exterior tail has spatial entropy rate zero.
* At time zero retain each reading $(-1)^{R_0(x)}+N_x$ independently with probability $q$, with independent standard real Gaussian noises. Call the list including flags $Y_q$. Use the full raw box exteriors $\mathcal B_n$ and $\mathcal R_q=\bigcap_n(\mathcal B_n\vee\sigma(Y_q))$, as in RT102. For every $1/4\le q\le 3/4$ there is a bit $W\in\mathcal R_q$ such that, for **every** $t\ne0$,
$$
 \lim_{L\to\infty}|Q_L|^{-1}I(W_{Q_L};R_t\mid Y_q)
 \ \ge\ (1-q)\log 2-h_2(e)-h_2(2e)>0,\qquad e=1/500.       \tag{1}
$$
Here $Q_L=[0,L)^3\cap\mathbb Z^3$, $W_{Q_L}$ denotes translates, $R_t$ is one full cap, and $h_2$ is binary entropy in nats. The limit is a difference of two conditional entropy rates, which exist by stationary tiling.

The example therefore defeats an inference from zero raw entropy rate, positive local conditional densities, temporal positivity and convergence on fixed patches alone. It lacks the Wilson spatial specification. The residual phase data below can change under spatial shifts, so [ET54 (1)](tail54.md)'s full invariant-algebra conclusion is also stronger. We do not assert the complete recovery statement of RT102 (4).

## 2. Spatial words

All bit additions are modulo two. Choose $L_k=L_1\,16^{k-1}$ with $L_1$ an arbitrarily large integer. A level-$k$ pattern on a line places copies of a fixed binary word $v_k$ of length $L_k$ at any subset of starts in one residue class modulo $10L_k$. A zero pattern is allowed. On $I_k=[-2L_k,2L_k)\cap\mathbb Z$, the number of candidate lists of patterns through level $k$, counting the top level just by its visible start or absence, is at most
$$
 D_k=(5L_k+1)\prod_{j<k}(10L_j)\,2^{2+L_k/L_j}.
$$
Indeed at most one top word meets the interval, and there are at most $2+L_k/L_j$ possible starts of level $j$ in any one residue class. Uniformly in $k$, $\log D_k/L_k$ tends to zero with $L_1\to\infty$, by summing $(\log(10L_j)+3)/L_j$.

Choose words with these two properties.

1. If two candidate lists differ in the top start or absence, and one top word's interval intersects $[-L_k/2,L_k/2]$, the two sums on $I_k$ have distance at least $L_k/4$.
2. For every nonempty $A\subset[0,k]\cap\mathbb Z$, at least $L_k/4$ indices $0\le u<L_k-k$ have odd $\sum_{a\in A}v_k(u+a)$.

For the first property fix all earlier words. Draw $v_k$ by fair independent bits. Restrict the comparison to the whole top word meeting the central interval. It lies inside $I_k$. The difference there is a fixed vector plus the word itself and possibly a nonzero translate of that same word with zero extension. The linear part is triangular with diagonal one, in one of the two directions. Thus the difference is uniform. For the second property the $L_k-k$ forms are independent by their distinct leading positions. A fair vector of length $m$ has probability at most $\exp(-m/18)$ of weight below $m/3$, by the exponential moment bound $\cosh z\le\exp(z^2/2)$. Taking $L_k\ge4k$, the two failure probabilities together are at most
$$
 D_k^2 e^{-L_k/18}+2^{k+1}e^{-(L_k-k)/18}<1
$$
for all $k$ at sufficiently large $L_1$. This proves simultaneous existence by induction.

## 3. One stationary field

Use independent copies on the lines parallel to the first spatial axis. On each line choose independent uniform offsets modulo $10L_k$ for all $k$. Keep them fixed through time. Write $D$ for all offsets. At each permitted start $c$ of each level $k$ independently add the word to the row in the step from time $t$ to $t+1$ with probability $p_k=2^{-k-1}$, independently at all integer times. Start at $X_0$ iid fair independent of all this randomness and use these increments in both directions to define $X_t$. Sums at individual sites are almost surely finite since $\sum p_k<\infty$. Observe
$$
 R_t(x)=X_t(x)+\xi_t(x),
$$
where the flips $\xi$ are iid of probability $\delta=10^{-4}$ independent of everything else. This immediately gives the lower bound of §1, even if the latent paths are supplied.

Spatial shifts preserve the offset law. Any time can serve as origin because adding an independent random bit array to a fair product row leaves it uniform even conditionally on that array. Given $D$, the transition of $X$ is convolution with the increment law. Its orthogonal basis of finite parity characters has eigenvalues given by products of $1-2p_k$, one factor per start meeting the character in odd parity. They are nonnegative. Keeping $D$ as part of the state and adjoining fresh observation flips preserves reversibility and positivity. In particular the raw field has time reflection positivity through both sites and bonds, by conditioning on the central state or the two successive central states.

Almost surely every nonempty finite parity meets some permitted word oddly. Choose a line with nonempty restriction, translate that restriction into $[0,k]$ for all large $k$, and use property 2. At each such scale an offset succeeds with probability at least $1/40$, independently across scales. There are countably many tests. Hence each nonconstant parity has eigenvalue strictly below one at almost every $D$. Conditional Fourier expansion on any fixed patches and then bounded convergence prove the asserted local independence of two remote rows.

## 4. Raw tail

Pull a raw tail function back to the independent variables constructing the field. A measure-preserving change that alters only finitely many raw coordinates almost surely leaves it unchanged. Indeed on a common full-measure set it has representatives on every exterior. The same holds under a resampling coupling with both marginal laws unchanged.

Resampling a single observation flip changes one coordinate. To resample a single increment coin, realize every toggle by an independent activation of probability $2p_k$ and an independent fair amplitude, toggling only when both are one. Resample this pair. If its toggle changes, flip the fair amplitude at the first other activation of the same start farther from zero on the same time arm. This occurs almost surely. The selected index uses only the other activation flags. Its amplitude remains conditionally fair after the flip, so the new variables have the original joint law. This changes the raw field only on a finite time interval within one finite word. The compensating change involves another amplitude, so this coupling by itself does not yet prove independence from a given finite set of coins. Choose the compensating activation **beyond** any prescribed finite test set. Then the resampled pair is independent of the original variables and all other tested variables stay fixed. Equality of the tail function on the two samples gives zero correlation with any product of a centered function of the tested pair and functions of other finitely many coins, $X_0,D$. Product density therefore leaves a function of $X_0,D$ only.

Now add one permitted word to $X_0$ and flip its first active amplitude on each time arm. This again preserves the measure and changes only finitely many raw entries. Given $D$, the remaining function of $X_0$ is invariant under each of these additions. Each nonconstant parity coefficient vanishes by the odd intersection property in §3. Thus the raw tail lies in $\sigma(D)$ modulo null sets.

Any finite partition of $D$ has zero spatial entropy rate. Approximate one symbol in conditional entropy to tolerance $\epsilon$ by finitely many offsets at finitely many lines and scales. The translates in $Q_L$ of that approximation use $O(L^2)$ finite offsets because shifts along the line simply change their residues deterministically. Divide the entropy bound by $L^3$ then send $\epsilon$ to zero. In particular the raw tail is trivial with almost every fixed choice of offsets, though that conditional model need not be spatially stationary.

## 5. Decoding with a single remote cap

Fix $t\ne0$. The difference $X_t+X_0$ is the sum of patterns, with one bit per start equal to the parity of its toggles in the intervening steps. Use a finite truncation $K=K(t)$ so that the probability of any higher pattern touching $I_K$ on the tested line is below $1/2000$. This is possible since at most one start of each higher level can touch $I_K$, with probability of any toggle there bounded by $|t|p_k$.

On retained sites take the sign bit of the Gaussian reading and add $R_t$. This gives the latent difference with independent errors, conditional on the latent field and offsets, of probability
$$
 b=\tfrac12[1-(1-2\delta)^2(1-2\Phi(-1))]<1/2.
$$
Here $\Phi$ is the standard normal distribution function. For a candidate differing in $d$ places, the probability of no more retained disagreements than the truth is at most
$$
 (1-q+2q\sqrt{b(1-b)})^d\le e^{-\gamma d}
$$
for fixed $\gamma>0$ uniform on the stated interval of $q$. This follows by the exponential moment at $\tfrac12\log((1-b)/b)$ of the difference in agreement scores, counting zero for an omission and $\pm1$ for a retained comparison.

Starting at $k=K$ choose a level-through-$k$ candidate sum on $I_k$ of minimum retained disagreements, subtract just its top pattern, and restrict to $I_{k-1}$. At level one keep the answer at the origin. In each step a mistake affecting the next window, or the origin at the final step, needs a competitor from property 1 since $I_{k-1}\subset[-L_k/2,L_k/2]$. Bound the **first** such error by comparing against the original noises with the true higher levels subtracted. No independence after earlier decisions is required. A union bound gives at most $\sum_{k\ge1}D_k e^{-\gamma L_k/4}<1/2000$ by choosing $L_1$ sufficiently large in advance. Thus the latent difference at the origin is decoded with error at most $1/1000$. Adding the raw cap bit predicts $R_0(0)$ with error at most $1/1000+2\delta<e$.

For every $n$ use $t>n$ to obtain that error from $\mathcal B_n\vee\sigma(Y_q)$. The reverse martingale theorem for the conditional probability of the bit gives Bayes error at most $e$ also in $\mathcal R_q$. Let $W$ be this last Bayes decision. Then
$$
 H(W_{Q_L}\mid Y_q)\ge |Q_L|((1-q)\log2-h_2(e)),\qquad
 H(W_{Q_L}\mid Y_q,R_t)\le |Q_L|h_2(2e).
$$
Indeed the raw row is iid, missing bits are fair, and two decisions agreeing with a given bit except with probability $e$ disagree with probability at most $2e$. This proves (1).

Even the unconditioned mutual information rate of the raw row pair stays positive. At fixed $t$ use the same decoder on sites with $I_{K(t)}$ contained in the spatial cube, and bound the fringe trivially. Given $Y_{q,Q_L}$ the mutual information of the two restricted rows per site is at least $(1-q)\log2-h_2(e)-o_L(1)$. Removing the conditioning can only increase this information since the list is an independent channel of the restricted first row. The individual row entropy rate equals its conditional entropy per site given all other sites in the row, for every block size. The two-row information thus escapes every fixed window despite a perfectly independent spatial marginal.

Compare Patrick Rebeschini and Ramon van Handel, [Phase Transitions in Nonlinear Filtering](https://arxiv.org/pdf/1401.6450), Example 5.8 and Remark 5.9, p. 37, and the discussion of intersection and supremum on p. 44. They consider noisy spatial gradients of independent bits. Here the Gaussian observations concern a single raw row and the missing information is a positive spatial rate. The proof above imports no conditional mixing theorem. Compared [EC102](criticism102.md) and [RT102](tail102.md), and searched open repository PRs for posterior or conditional tail. No priority claim.

This construction supplies no Wilson transfer or rate after a physical wait. In particular it does not decide [GA30](activation30.md), a matched continuum field, or uniqueness of a physical vacuum.
