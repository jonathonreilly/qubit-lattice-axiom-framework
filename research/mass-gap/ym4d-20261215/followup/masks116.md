# MR116. A gapless rare sector hidden from every polynomial amplitude

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic116. Working adverse control for [CR116](critic116.md) and [PA116](poly116.md), outside Wilson theory. No empirical premise or independent review. It tests the one-axis transfer, ordinary matching, time returns and deficits. The spatial cone fails.

## 1. A strictly positive row kernel

Use $s=m^{12}$, $S=s/m$, $2d/m\sim C\log S$, $T=4\lfloor m^{3/2}/4\rfloor$, $C>0$. On the periodic spatial cube take at every site $x$ the following independent stationary binary chains in time.

* A fair sign of energy $g\ge\max(1,4/C)$.
* For $1\le j\le J=\lfloor(\log_2 m)/4\rfloor$, a bit $X_{j,x}$ with probability $p=e^{-m^{1/8}}$ of one and physical energy $g_j=2^{-j}$.
* At each such $j$ a fair bit $B_{j,x}$ refreshed independently at every step.

A bit of energy $h$ and stationary probability vector $\pi$ has transition $P_h=r I+(1-r){\bf1}\pi^t$, $r=e^{-h/m}$. Use $r=0$ on the masks. In counting coordinates the symmetric transfer is
$$
 R_h=\operatorname{diag}(\sqrt\pi)P_h\operatorname{diag}(1/\sqrt\pi)
     =rI+(1-r)\sqrt\pi\,\sqrt\pi^t .
$$
Every entry is strictly positive and the spectrum is $1,r$, allowing zero. Now change the row labels. Keep every visible sign and every $B$, and replace each $X_{j,x}$ by
$$
             A_{j,x}=X_{j,x}\ \mathrm{XOR}\ B_{j,x+2^j m e_1}.
$$
This is a permutation of the full row. Use the conjugated tensor product as the actual transfer. Its top is one, it remains entrywise strictly positive and positive semidefinite, and it commutes with all spatial translations. The true trace is
$$
 Z_L=\left[(1+e^{-gL/m})\prod_{j=1}^J(1+e^{-g_jL/m})\right]^{s^3}.
$$
In particular $Z_T\to1$ since $g_J T/m\gtrsim m^{1/4}$. Also $Z_{s/4}-1\le e^{-c m^{43/4}}$ eventually. No artificial normalizer or independent replacement of a held sign is used.

## 2. Whole records and the two tests

The ordinary-circle pair at lag $u$ for each latent chain has probability $P_h^u(i,k)P_h^{T-u}(k,i)/(1+r^T)$. The rare row probability is $(p+(1-p)r^T)/(1+r^T)$, at most $p+e^{-c m^{1/4}}$. Its binary entropy times $s^3 J$ tends to zero. This bounds the sum of all rare pair informations even at the early lag. Masks are independent across distinct times. The visible pair has fair marginals and correlation $(r^u+r^{T-u})/(1+r^T)$, at most $2r^d$ at either tested lag. Its information is at most the correlation squared by the chi-square upper. Thus the visible sum is $O(s^3 S^{-Cg+o(1)})=o(1)$. Pair information is preserved under the two row permutations. The elementary bound $n(1-e^{-z/n})\le z$ gives $0\le W_n\le I=o(1)$ for both raw tests and by data processing for separately coded outputs.

Even relative matching holds on fixed physical time windows. For a latent chain the ordinary window of length $a=O(m)$ on period $L=T$ or $s$ has density relative to the stationary path
$$
            \frac{1+r^{L-a}({\bf1}_{i=k}/\pi_k-1)}{1+r^L}
$$
at its two endpoint symbols. Uniformly the sum of absolute log errors over the entire row is $O(s^3(1+J)\exp[-c m^{1/4}+m^{1/8}])=o(1)$. This is unchanged by the permutation and passes to every restriction. On the ordinary period $s$ even $a\le s/4$ costs $O(e^{-c' m^{43/4}})$. Local windows agree with the infinite-spatial stationary construction at fixed cutoff by using the same independent chains on the spatial cover. Indeed their enlarged supports, including every shifted mask, have widths $O(m+m^{5/4})\ll s$ and fit without additional identifications.

## 3. The time-return test still holds

Take any centered local mark $F$ in the stationary model of second norm at most one, supported at times $\ge0$ and in a spatial box of width $Wm$, $W\ge1$ fixed. The reflected vector $V(F)$ is the conditional expectation given the complete time-zero row. Apply one or more transfer steps. These average the time-zero masks independently. All future masks are already independently averaged. For $2^j>W$ the mask paired with every observed $A$ lies outside the spatial box. These masks are distinct at distinct observed sites and times, and no observed $B$ is among them. Thus even conditional on the entire corresponding $X$ trajectories the local data of these layers are independent fair bits. Repeated uses of a given label retain the same bit. The displacement is always much smaller than the spatial circumference. Therefore after mask averaging the conditional mark is a function only of the visible trajectory and the layers $2^j\le W$. The centered joint transfer on these chains has norm at most $e^{-1/(mW)}$. Equivalently first project the time-zero vector off all nonconstant mask factors, which commute with the transfer and are killed by the first step. For integers $k\ge1$ this gives
$$
              \|R^k V(F)\|^2\le e^{-2k/(mW)} .
$$
In particular the time estimate CR116 (3) holds at $k=bmw$, $w\ge W$. By relative matching one may instead center on the ordinary cube with a vanishing error. The time vacuum is simple after refinement by the same fixed-delay then large-delay argument.

Every fixed polynomial amplitude family on these boxes has the same limiting reflected vector as one formed with the rare bits set to zero. Indeed the probability of even one rare value in the complete row history over $O(m)$ steps is at most $O(ms^3 Jp)$, smaller than any inverse power. Use the original mask values at every occurrence when making the replacement. The raw squared error therefore vanishes for every such family and its fixed translates. The replacement depends only on the fair visible signs and the masks. Its reflected centered part has rate at least $g$ after any positive buffer. A visible sign at time $m$ gives the return difference $e^{-2g}(e^{-4g}-e^{-8g})>0$ at delays 4 and 8. This is nontrivial motion, with no identification with the Wilson calibration gate.

In contrast, for each fixed $j$ decode $X_{j,0}$ at time $m$ using the two displayed bits separated by $2^j m$. The reading $(X_{j,0}-p)/\sqrt{p(1-p)}$ has raw norm one, fixed physical width $2^j$ and reflected norm $e^{-g_j}$ with exact energy $g_j$. Its amplitude grows faster than every power. Every $j$ occurs eventually in the same refinement. The all-second-norm completion is gapless since $g_j\downarrow0$. No one fixed-width mark was required to see every rate.

This model violates the four-axis tests. The decoded vector at the adjacent spatial site is orthogonal to the original even at one lattice step, at the same finite energy. Thus (6) of CR116 with $a=0$ fails, as does spatial rounding continuity. No common Wilson swap positivity, local plaquette law, or continuum identification is asserted. A proposed amplitude-free deduction relying only on the tested time properties and both deficits would have to answer this example.
