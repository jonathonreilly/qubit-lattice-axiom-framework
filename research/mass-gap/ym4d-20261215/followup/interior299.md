# IR299. Keeping the final Wilson signal with one randomly chosen interior display

30 December 2026 UTC. Working argument on [LS299 §§2–5](latent299.md), [ST227 (2)](tilt227.md), [BR298 §4](bridge298.md), using the superlevel estimate in [ED299 §3](disclose299.md). Same family. [Finite diagnostics](interior299.py).

## 1. Horizon and cost

Use the same ordinary isotropic Wilson SU(2) transfer, probability Haar, spatial side $8\mid s$, $V=s^3$, $\beta\to\infty$, $\beta=O(\log s)$, $M/\beta^2\to\infty$. Take an independent uniform integer $J$ in the middle third of $[0,M]$. Keep the same target endpoint $Y$ at the fixed time $M$, but give $J$ and the BR298 display $D_J$ on row $Y_J$ alone. For **every start** $X$ and every invariant $f\in L^2(P_X^M)$,
$$
 \operatorname{Var}_X E_X[f(Y)\mid J,D_J]\le o(1)\operatorname{Var}_X f(Y)
        \qquad\text{if } B=V\rho^4=o(\beta^2),\quad \rho=(5/8)^q.         \tag{1}
$$
The error is uniform. The cost is one actual path, an independent index, $6qV$ Haar draws and still a posterior over the $3qV$ bits plus the required arc integrations. The display moves, the horizon and its normalized target remain fixed. This assertion concerns no deterministic choice of $J$.

## 2. Atypical intermediate rows under every pair of pins

First pin **both** endpoints $X,Y$, however improbable. Compare the bridge to a periodic torus in time of the next multiple of eight at least $M+8$. The Perron factors telescope and, after freezing the two spatial rows, the interior is precisely a Wilson filling. Changing the two rows modifies only $O(V)$ incident faces, so the bridge law on interior variables is dominated by $e^{C\beta V}$ times the unconditional periodic marginal, by comparing each pin choice then averaging. Thus by ST227 (2) for any deterministic set $D$ of spatial faces on the middle third,
$$
 E_{X,Y}\exp((\beta/2)\sum_{p\in D}d_p)\le e^{C|D|+C\beta V},
 \qquad d_p=1-\chi_2(U_p)/2 .
$$
To estimate the **fraction of hot rows** uniformly, let $I$ be any fixed set of $k$ middle-third times. For $n_a$ the number of faces at these times with $d_p\ge a$, expand the positive product for $\exp(\beta a n_a/4)$ and apply the last estimate to each subset by Markov. This gives
$$
 E_{X,Y}\exp(\beta a n_a/4)\le \exp(C\beta V+C kV e^{-\beta a/4}).
$$
For any law $\mu$ obtained by conditioning this bridge on an event of probability $e^{-R}$, Jensen and integration of $2a E_\mu n_a$ over $0<a<2$ give
$$
       E_\mu\sum_{j\in I}\sum_{p\subset Y_j} d_p^2
             \le C_0(kV/\beta^2+V+R/\beta).
$$
Call a row hot when its sum exceeds $2C_0 V/\beta^2$. If all rows of $I$ are hot, the event therefore costs $R\ge c k V/\beta$ for $k\ge C_1\beta^2$. A union bound over $I$ shows that the expected hot fraction is $o(1)$ uniformly in both pins. Indeed for any fixed $0<\delta<1$ take $k=\lceil\delta n\rceil$ with $n$ candidate rows. There are at most $2^n$ sets and $V/\beta\to\infty$. This is where the full bridge enters.

For each $J$ do LS299 (2) on row $Y_J$ **conditional on both pins**. The local derivative proof is unchanged, since the conditional density at the chosen row is still a mixture of products of Wilson factors. Given the center $z,X,Y,J$ the noise on the intermediate row is independent across links and its law depends only on $z$. For $G=\{z:\sum d_p(z)^2\le C_2 V/\beta^2\}$, using the Lipschitz bound on each half trace and $E\sum_e\|Y_{J,e}-z_e\|^2=O(\varepsilon V)$ conditionally on its center, we obtain
$$
            \sup_{X,Y}\Pr(z\notin G\mid X,Y)=o(1).                       \tag{2}
$$
Indeed $\sum d_p(z)^2\le2\sum d_p(Y_J)^2+C\sum_e\|Y_{J,e}-z_e\|^2$. Take $C_2>4C_0$ and use Markov. This is a statement averaged over $J$. Arbitrarily rare endpoint weights therefore pay the same relative error.

## 3. A cancellation on the true displayed law

We need the sharper comparison
$$
          \sup_{z,z'\in G}\|L_z-L_{z'}\|_{\rm TV}=o(1),                 \tag{3}
$$
where $L_z$ denotes the gauge-averaged display law of LS299 and its reference density. Formula LS299 (4) uses only polylogarithmic $B$ and holds here. Write $b_p=2\mathcal A\chi_2(U_p)$ and $c_p(z)=(1+3\varepsilon)^{-16}\chi_2(z_p)/2$, $\varepsilon=\beta^{-4}$. Conditioned on vertex rotations the link arrays are independent, and the joint law of their displayed plaquette characters is unchanged by rotating all the centers. Indeed rotate the underlying raw links at both ends and conjugate each independent central commutator at the tail vertex. The resolvent noise is central too. Thus bounded-overlap variance estimates still apply. Exactly
$$
 E_{L_z} b_p=4\rho^4 c_p(z),\qquad
 E_{L_z} b_p^2=4\rho^4+O(\rho^4(29/45)^q).
$$
For the first identity use CH298 (3) followed by the four independent noise multipliers. For the second, fix any planted raw links. On each edge the expectation of the tensor square of the averaged fundamental matrix has a singlet multiplier $5/8$ and a triplet multiplier $(1+1/4+1/4+1/9)/4=29/72$ per pair by BR298 (4), followed by the tensor square of the raw unitary. For reversed edges take adjoints. Singlet and triplet projections commute with these unitaries. Multiply around the square and trace, with factor four for the normalization of $b_p$. The singlet gives exactly $4\rho^4$ and the remaining term obeys the displayed bound.

Subtract the two explicit polynomials in LS299 (4). Under $L_z$ their difference has expectation $2\rho^4\sum_p(c_p(z)-c_p(z'))^2+o(1)$ by cancellation of the linear terms, and variance at most $C\rho^4\sum_p(c_p(z)-c_p(z'))^2$ by bounded overlap and $|b_p|\le4$. Both tend to zero because $\sum_p(c_p(z)-c_p(z'))^2=O(V/\beta^2)$. The planted remainders in LS299 (4) tend to zero in probability under $L_z$ as well. Taking $E_{L_z}(1-L_{z'}/L_z)_+$ proves (3).

## 4. All endpoint weights

Fix $X$. For every endpoint $Y$, let $K_Y$ be the joint law of $(J,D_J)$ under the true bridge. Each law at a specified $J$ is a mixture of $L_z$: the interior row is independently gauge invariant even with both pins fixed, and the deconvolution of that row preserves the invariance. For two endpoints $Y,Y'$ couple the index identically, then draw centers independently given that index. Convexity of total variation, (2) and (3) give
$$
                  \sup_{Y,Y'}\|K_Y-K_{Y'}\|_{\rm TV}=o(1).
$$
In particular no competing moments of the likelihood under independent reference are required. Follow the observation by posterior endpoint sampling under $P_X^M$. By postprocessing and averaging, the resulting endpoint kernel has every row within $o(1)$ of $P_X^M$ in total variation. It is reversible, so subtract stationary averaging and apply the absolute row and column bound of Schur in $L^2(P_X^M)$. Its quadratic form on a centered input is precisely the explained variance in (1). This proves (1), even without requiring invariance of the endpoint function.

A shorter variant of §2 suffices for (1). Take $I$ all candidate times, $R=0$, and a threshold $C_2\to\infty$ so slowly that $C_2 B/\beta^2\to0$. Markov gives (2) and the enlarged bound $O(C_2 V/\beta^2)$ in §3 still suffices. The fixed-threshold argument also gives the stated bridge tail. More generally if $M\to\infty$ it suffices for (1) that $B(\beta^{-2}+M^{-1})=o(1)$. Use a slowly diverging multiple of $V(\beta^{-2}+M^{-1})$ as threshold in this shorter proof, keeping $B$ times the per-site threshold vanishing. Section 3 still uses at most polylogarithmic $B$.

## 5. Decision

One may choose $q=\lceil\log(V/\beta^{3/2})/(4\log(8/5))\rceil$. Averaging (1) over the stationary start preserves the true loss $\|f\|_\pi^2-\|P^M f\|_\pi^2$ to relative $o(1)$ after **any** wait with a nonzero survivor normalized before the comparison. At $\beta\asymp\log m$, $M/m\to A>0$ and $s\ge2M$ with $8\mid s$, the hypotheses hold. No absolute lower results. Test the actual posterior variance at this fixed horizon on the least-changing normalized input, or the absolute purity of OR263 (1) with fixed margin. Neither the matching, simple vacuum, physical gap nor independent review is supplied.

## 6. Sharpness test for the squared-deficit input

Here is a gauge-invariant comparison on $n$ disjoint SU(2) squares. It tests (3) at the threshold with the same resolvent, and separately tests the dynamical loss on a gapped positive transfer. It is nonlocal and does not satisfy ST227 for arbitrary subsets. Write $k=\lfloor n/\beta^2\rfloor$, $\beta\asymp\log m$, $n\ge m^3$, and choose $q$ by rounding so $k\rho^4\asymp1$. Use the first $k$ squares as an exceptional set. Given a sign $S=\pm1$, the latent centers there are independent with Haar density $1+c S f_i$ per square, $f_i=\chi_2(U_i)/2$, $0<c<1$. Elsewhere use flat centers in independent Haar gauge frames. Every center has total squared deficit at most $4k$. Apply the same independent resolvent noise as LS299 to obtain the raw law $\mu_S$. The exceptional factors now have density $1+c' S f_i$, $c'=c(1+3\varepsilon)^{-16}$. The remaining raw squared deficit is $O(n\varepsilon)$ in expectation.

Use $H(D)=\sum_{i\le k}\mathcal A f_i$. Under either sign, the display factors on the exceptional squares are $1+c' S\mathcal A f_i$ relative to independent reference. By CH298 (3) the reference second moment of $\mathcal A f_i$ is $\rho^4/4$, with odd moments zero by flipping one residue. Hence
$$
 E[H\mid S]=S a,\qquad E[H^2\mid S]\le k\rho^4/4+a^2,\qquad a=c' k\rho^4/4 .
$$
The two display laws have TV bounded below by a positive constant by Cauchy against their absolute difference. Both are mixtures on the good centers just described. Thus (3) cannot hold uniformly for this class of square arrays at $B\asymp\beta^2$.

For the dynamical test take $\pi=(\mu_++\mu_-)/2$, $F=(d\mu_+-d\mu_-)/(2d\pi)$ and $b=\|F\|_\pi^2=1-O(e^{-c_0 k})$, by estimating $S$ with the sign of $\sum_{i\le k}f_i$ and applying the bounded independent sum tail. Use the reversible positive transition
$$
 P(x,dy)=\pi(dy)(1+u F(x)F(y)),\qquad u=e^{-1/m}.
$$
Its sole nonzero centered eigenvalue is $\lambda=ub$. For $g=F/\sqrt b$, stationary start, $M/m\to A>0$ and any middle-third $j$, the true loss is $1-\lambda^{2M}\to1-e^{-2A}$. Moreover
$$
 E[(g(Y)-\lambda^M g(X))H(D_j)]
   =\lambda^{M-j}(1-\lambda^{2j})a/\sqrt b .
$$
Indeed condition both past and future on row $j$ and use reversibility, with $E[F(Y_j) H(D_j)]=a$ by the posterior sign identity. The displayed covariance is uniformly positive in the limit. Average over $j$ then use Cauchy and the second-moment bound for $H$ to see that the explained variance averaged over starts stays bounded below. The bridge law of a middle row is bounded by a constant times $\pi$ uniformly in both pins, since its density is the product of the two transition densities divided by the full one, whose minimum is $1-u\lambda^{M-1}$. Thus a total raw squared-deficit bound of order $n/\beta^2$ with high probability still holds on every such bridge. This last observation does not assert the exact two-pin resolvent decomposition for this transition.

Changing to $u=e^{-1/m^2}$ collapses the true loss to zero. Neither sign comparison is an interacting four-dimensional Wilson field. To go beyond (1), exploit information on the locations of large deficits in the same two-pin law, keeping the normalization on rare readings.

## 7. Deterministic simultaneous displays

On the hypotheses about $s,\beta$ above, observe **any** deterministic list of $k\to\infty$ distinct strictly interior times, including all $M-1$ if desired. Only spatial links are displayed, using independent auxiliaries on distinct links. No random index is needed. Write $W=kV$. The conclusion (1) for the joint display holds when
$$
               W\rho^4(\beta^{-2}+k^{-1})=o(1).
$$
There is no additional growth condition on $M$ beyond allowing the list. Indeed in §2 take $I$ to be this list and $R=0$. The pin comparison holds for every interior spatial face. The expected total squared deficit of the $W$ sites is bounded by $CW(\beta^{-2}+k^{-1})$ uniformly in both pins. Apply the positive splitting of LS299 §2 jointly to these links. Even neighboring selected slices have bounded interaction degree, as only faces containing the differentiated links enter the proof. The centers obey the same expectation bound using the independent resolvent noise. Use a threshold of a slowly diverging multiple of this bound in Markov, so the threshold times $\rho^4$ still tends to zero.

Gauge rotations at all interior vertices are independent symmetries. Given the centers with independent frames randomized, the likelihood is the product of the $k$ orbit averages. Apply the proof of LS299 (4) on this disjoint union with size $W$, since $\beta=O(\log W)$ and $W\rho^4=o(\beta^2)$. The uniform expansion and the moment proof of §3 sum over all selected plaquettes. The total mean and variance of the polynomial difference are bounded by a constant times $\rho^4$ times the threshold, plus $o(1)$. The same data processing and Schur argument gives the result. The cost includes $6qW$ independent Haar draws and up to $2^{3qW}$ joint bit assignments. No independence of the true rows enters. Repeated factorizations of the **same** raw link would change the channel and are excluded.
