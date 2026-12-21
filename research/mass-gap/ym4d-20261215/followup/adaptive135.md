# AD135. The price of finding a signal with adaptive sign counts

21 December 2026 UTC. Same-family working argument. The lower uses binary product transfers. The upper applies to the full ordinary Wilson histories of [ST134](stopped134.md) at their actual Perron normalization. No small heat estimate or independent verification.

## 1. Allowing fully adaptive counts

Under either guarantee of [CR135 §1](critic135.md), let the procedure now change its allocation after any answer and stop at any time. Charge the number $k_i$ of signs actually requested. Then
$$
 \boxed{\quad \sup_{\text{null transfers}} E\sum_i k_i
                          \ \gtrsim\ N\log N .\quad}                \tag{1}
$$
Use precisely the ordinary histories, free proposals and random parameters in CR135 §2. Write $I$ for the uniform subset of $r$ active sites, $r$ running over powers of two through $N^{1/5}$. The same null prior is used at every scale. Assume finite expected cost there, as otherwise the result is immediate. For each $r$ truncate the alternative by giving fair signs **after** the first $r$ requests per site. The likelihood product proof in CR135 §3 applies with at most $r$ joint queries per intersection site. The initial ratios have the same bound, so the new mixture is within $O(r/\sqrt N)$ in total variation of the null. This also holds for a uniform set of $r-1$ active sites outside a specified site, keeping strength $d=1/(2\sqrt r)$. Indeed CR135 (2) now uses $b=4e^{1/4}$ as an upper bound. At fixed $N$ all truncated likelihoods are bounded by $4^r(1+d)^{r^2}$ even on arbitrary finite transcripts. Thus termination under the null suffices for these comparisons by taking limits.

Put $A_i(k)=\{k_i\ge k\}$. Couple truncated and original alternatives until the first active site reaches $r$ requests. By the required separation,
$$
   \Pr_{\rm truncated}(\exists i\in I:\ A_i(r))\gtrsim1.            \tag{2}
$$
To see why reaching such a site costs something under the null, fix $i$ and the other $r-1$ active sites $J$. Write $P^+,P^-$ for the truncated laws with active sets $J\cup\{i\}$ and $J$. Their likelihood ratio starts at most four. Only queries at $i$ can change it. The first such query gives a factor at most $1+d$. Group subsequent queries at this site into blocks numbered by powers of two $k<r$, with local indices $k+1,\ldots,2k$. A block is exceptional if its log likelihood increment exceeds $(k/r)^{1/4}$. Use only the queries actually made in a block.

Under $P^+$, condition on the transcript just after reaching $k$ requests at the specified site. The conditional probability of an exceptional block is at most
$$
              \exp[-(9/8)\sqrt{r/k}] .                               \tag{3}
$$
Indeed $\log(1+a\sigma)\le a\sigma$, where $a$ is known before the sign and $a\sigma$ has conditional mean $a^2\le d^2$. The log moment generator of the centered variable $a\sigma-a^2$ is at most $v^2d^2/2$ at parameter $v$, by the tilted variance bound in AL134. Other queries contribute zero. Multiplying the conditional bounds, compensating only the at most $k$ relevant requests, gives the exponential tail $\exp(-s^2/(2kd^2))$ above $kd^2$ by $s>0$. This follows also at a random end by stopping the nonnegative exponential supermartingale at a finite horizon and using Fatou. Use $kd^2=k/(4r)$ and $s\ge(3/4)(k/r)^{1/4}$.

Before the first exceptional block, the ratio at the end of each completed block is at most an absolute constant $C$ because $\sum_{k<r}(k/r)^{1/4}$ is bounded on dyadic $k$. Either no such block occurs through reaching $r$, or bound the probability of the first one from its **start** by (3). Changing law at the corresponding request gives
$$
 P^+(A_i(r))\le C\left[P^-(A_i(r))+
    \sum_{k<r} e^{-\sqrt{r/k}} P^-(A_i(k))\right].                 \tag{4}
$$
This uses the ratio at a reached request, before any later adaptive choices. For $r=1$ only the first query is needed.

Average over $J$ before replacing $P^-$ by the null within $O(r/\sqrt N)$ for each event. Put $n_k=\sum_i \Pr_0(A_i(k))$. The sum of the weights in (4) is bounded. The union bound in (2) gives
$$
 1\lesssim\frac rN\left[n_r+
      \sum_{k<r} e^{-\sqrt{r/k}} n_k\right]+O(r^2/\sqrt N).
$$
The error tends to zero uniformly. Sum over the same dyadic $r$ as before. For each $k$, $\sum_{r>k}r e^{-\sqrt{r/k}}\le C k$ over dyadic $r$. Hence $N\log N\lesssim\sum_k k n_k\le2 E_0\sum_i k_i$, giving (1).

## 2. An adaptive alarm at any tolerance

For the ordinary histories and forecasts of [AL134](alarms134.md), including continuous links, the following alarm obeys (1) of that note for every $0<\epsilon<1/4$, at expected cost per history
$$
                      O(N\log(8N/\epsilon))                          \tag{5}
$$
signs. Keep the original prefixes and proposals, with no change of filtration. Retain the independent Poisson counts of means $2Nt_j$ at $t_j=2^{-j}$ through $J=\lceil\log_2(N/\epsilon)\rceil$. Each trial uses a uniform site and a fresh proposal at its realized prefix. Keep that proposal throughout the trial.

Replace AL134's fixed batch by the sequential pilot of [RM135 §1](methods135.md) at **each** level, including $J$, without its compulsory pass or independent final means. Put $B=8(J+1)$, $t=t_j$, $a=\sqrt t$ and $S_k$ the sign sum. Stop a trial when $a|S_k|-3kt/4$ reaches $B$ from below or $-8$ from above, or at $k=32B/t$. A trial passes only at an upper crossing. The alarm is the union of passes.

For squared bias $z$ the pilot estimates used here are
$$
 \begin{array}{c|c|c}
 &\Pr(\text{pass})& E\,\#\text{signs}\\ \hline
 z\le t/4 &\le2e^{-B/2}&O(1/t)\\
 t/4<z<t &\le1&\le32B/t\\
 z\ge t &\ge7/8&\le4(B+1)/\sqrt{tz}.
 \end{array}
$$
The proof in RM135 uses exponential sign supermartingales for both exits and the deterministic cap. It applies to any such $t$, including $t_J$. The pilot is independent across trials given the ordinary history and proposals. Condition on the history and put $T=N E z=\sum_i v_i$ for a uniform site and fresh proposal. The Poisson mean of passing trials lies between $T-\epsilon$ and $16T+\epsilon$. Indeed
$$
 \sum_{t_j\le z}t_j\ge z-t_J,\qquad 2\sum_{t_j\le4z}t_j\le16z,
 \qquad 8N e^{-B/2}\le\epsilon .
$$
The first inequality sums the full eligible tail including its last term. The resulting probability of at least one pass, averaged over histories, lies between $(1-e^{-1})C-\epsilon$ and $16C+\epsilon$ by the unit Lipschitz bound and chord of $1-e^{-x}$ on $[0,1]$.

At **every** fixed site and proposal, sum the last column multiplied by $2t_j$ over $j$. The first range costs $O(J+1)$. The middle covers at most three scales. The last costs $O(B)$ by summing $\sqrt{t_j/z}$ over $t_j\le z$. This proves (5), even running every trial. Because the estimate is uniform in the proposal after summing the scales, the original rejection method of ST134 §4 costs $O((1+6\beta)^{3/2}N\log(8N/\epsilon))$ conditional fields in expectation. At each sign the decision to request it precedes the fresh rejection trials. The integrated single-sign cost uses the same proposal law at every scale. No efficiency of drawing a conditional field follows.

## 3. The cost of tiny false-alarm probabilities

For $0<\epsilon\le10^{-5}$ let a sign procedure satisfy AL134 (1) on **all** CR135 §2 binary product transfers with parameters in $1/4\le p\le3/4$, $0\le d\le1/2$. Allow fully adaptive requests, one complete ordinary history and all its exact proposal distributions as before. Then for all sufficiently large $N$, uniformly in this tolerance,
$$
 \boxed{\qquad \sup_{\text{these transfers}} E\sum_i k_i
                              \ \gtrsim\ N\log(N/\epsilon).\qquad}  \tag{6}
$$
The supremum now includes alternatives. To prove the additional term set $d=1/(2\sqrt N)$ on **every** site of the alternative, with $d\le1/16$. Use a different pair of priors, independent across sites. On $[l,b]=[1/4,3/4]$ take a null density $w(p)$ proportional to $(p-l)^2(b-p)^2$, with strength zero. In the alternative condition this density on $[l+d,b-d]$. Every alternative has $v_i\ge d^2/16$ by CR135 §2, so $C\ge1/64$. The alarm probabilities are therefore separated, with null at most $\epsilon$ and alternative at least an absolute $c>0$.

For this choice of priors even the law of the complete initial data has relative entropy $O(1)$ from alternative to null. To see this, let $q=q(1)$ at one site and $\tau(q)=\min(q-l,b-q)$. At fixed $X=x,Y=y$ the initial likelihood ratio on the active image is
$$
 L=\frac{w(p)}{w(q)}\,
   \frac{h(x) f_x(y)}{q(x)q(y)}\,
   \frac{1}{(1-d/2)\int_{l+d}^{b-d}w},\qquad
 q=(1-d/2)p+dx/2 .
$$
Outside the image $L=0$. On it $|q-p|\le d/2$ and $\tau(q)\ge d/2$. Thus each linear factor in $w(p)/w(q)$ differs from one by at most $d/(2\tau(q))\le1$. The remaining factors are $1+O(d)$ by the positive lower bound on both bit probabilities and the $O(d^3)$ mass removed at the ends. Off the image $\tau(q)\le 3d/2$. Hence $|L-1|\le C_0 d/\tau(q)$ almost everywhere. The squared likelihood distance is $O(d^2)$ since $\int w/\tau^2<\infty$. Relative entropy is no larger by $\log u\le u-1$. Add the entropies of the $N$ independent sites.

Given the initial data and the alternative, each sign has bias at most $2d$ in magnitude regardless of the chosen bit, by $h(x)\ge1/4$. Its conditional relative entropy to the fair sign is at most $4d^2$, again by the squared likelihood comparison. The entropy chain rule through a finite horizon, padding after termination by identical dummy data, therefore gives
$$
      c\log(1/\epsilon)-\log 2
          \ \le\ O(1)+4d^2 E_{\rm alt}\sum_i k_i .
$$
Indeed factor the transcript likelihood into the initial and successive conditional likelihoods and take expected logarithms. Projection to the bit of an alarm by that horizon only decreases relative entropy by Jensen. Its binary entropy is at most $\log 2$. Let the horizon grow, using termination or the immediate infinite-cost case. This proves the $N\log(1/\epsilon)$ lower for sufficiently small $\epsilon$. Together with (1), which holds uniformly for these tighter tolerances, it gives (6). Both priors are used only to bound the worst case of the same procedure. A Wilson-specific algorithm can inspect information absent from this model.

[Exact controls](adaptive135.py) test the adaptive likelihood comparison, block weights, early pilot exits and the need to account for the initial observations.
