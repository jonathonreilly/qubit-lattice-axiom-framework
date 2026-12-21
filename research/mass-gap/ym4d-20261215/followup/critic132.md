# CR132. A signed one-edge test for the distant Wilson swap

21 December 2026 UTC. Working calculation on the supplied isotropic four-dimensional pure Wilson SU(2) system with Haar probability and action $\beta(1-\operatorname{ReTr}U_p/2)$ per plaquette. Use [RMJ131](remote131.md) and [TH131 (5)](thermal131.md) on their stated inputs. Keep both spatial half weights, temporal integrations, gauge projection and ordinary Perron divisor. No empirical premise or independent verification. The required exponential response upper is open.

## 1. Fixed numbers of switches

Use even $n\ge4$, periodic transverse side $b=2n$, and the two single-interface comparisons of RMJ131. In each comparison, let $D$ be the spatial edges at the new midpoint value, $M=|D|$. The first comparison adds $b^2$ normal edges, the second $2b^2$ tangential edges. At cap $R$, write $Z(S)$ for the partition with the old sewing plus swaps of the terminal assignments of exactly $S\subset D$ at join zero. Put
$$
 Z_k=\binom Mk^{-1}\sum_{|S|=k} Z(S),\qquad
 l_k=\log(Z_{k+1}/Z_k),\qquad 0\le k<M
$$
with $Z_M$ included. A star means the additional swap of the **whole** join at $n/2$. RMJ131's reflection $x\mapsto c-x$ followed by exchanging the upper half of the replica labels complements the reflected set. It acts by a permutation on $D$, including an orientation inversion on normal edges. All the terminal assignments in each final half weight transform together. Thus $Z_k^*=Z_{M-k}$, $l_k^*=-l_{M-1-k}$, and
$$
 (b-n)^2 a_\beta(n)\le 2F_n-F_{2n}
       =\lim_{R\to\infty}\tfrac12\sum_{D,k}(l_k^*-l_k).           \tag{1}
$$
Here $F_j$ is the log spatial transfer norm on the $j$-circle from TH131. Indeed the unstarred sum telescopes within each comparison. The two ratios combine in the cap limit by RMJ131, including the different right endpoints for the two comparisons. No finite-$R$ sign is presumed. The spatial limit in $a_\beta$ is first.

Fix $D,k$. Draw a uniform $k$-set $S$, a uniform $e\in D\setminus S$, a bit $B$ with prior log odds $t$, and all links from product Haar. Reweight the **joint** draw by the Wilson factor with assignments $S$ if $B=0$ and $S\cup\{e\}$ if $B=1$, then normalize. The enlarged set in the prior is uniform among $(k+1)$-sets by counting its preimages. Consequently with $\sigma(t)=(1+e^{-t})^{-1}$,
$$
 \Pr(B=1)=\sigma(t+l_k),\qquad
 \Pr(B=1\mid S,e,\text{links})=\sigma(t-j),                       \tag{2}
$$
where $j$ is the difference of the two actions on these same links. The starred experiment has its **own** normalization, and uses the same local function $j$. Only two temporal plaquettes and the adjoining final spatial half plaquettes per changed edge pair are needed, so $|j|\le L=C\beta$ for an absolute constant, for example $C=32$. This also gives $|l_k|,|l_k^*|\le L$. No gauge change of just one occurrence of a shared edge is used. Averaging ratios of individually normalized fixed-mask laws would in general give the wrong marginal odds.

## 2. One bounded report preserving cancellation

Let $g(t)=\exp[-(|t|-L)_+]$, $H=\int g=2(1+L)$. Choose $D,k$ uniformly among the $3b^2$ possibilities, then $t$ with density $g/H$. At these choices take the normalized draw in (2). Report a sign whose conditional mean is
$$
                 \frac{\sigma(t-j)-1_{t\ge0}}{g(t)}.
$$
It lies in $[-1,1]$ by $|j|\le L$. Do not reveal the other data. If $u_R,u_R^*$ are the respective means of the report, then
$$
 \boxed{\qquad a_\beta(n)\le 6 H\lim_{R\to\infty}(u_R^*-u_R).\qquad}       \tag{3}
$$
Indeed $\int_\mathbb R [\sigma(t+x)-1_{t\ge0}]\,dt=x$ by the antiderivative $\log(1+e^{t+x})$. Thus the unstarred conditional mean given $D,k$ is $l_k/H$, and similarly with the star. Use (1) and $b=2n$. Only the difference needs a cap limit. The total variation of the two sign laws equals half the absolute difference of their means.

At fixed coupling, an exponential upper at lattice rate $g_0/m$ along unbounded even periods on that total variation suffices for physical edge $g_0$ by [DB130 (3)](doubling130.md) on its phase inputs, if common to the selected refinement. Alternatively use [SP132 (1)–(2)](single132.md) for **one** sufficiently late period per cutoff, keeping the factor $H$ in (3). These statements apply to arbitrary subsequent waits on the stated limiting centered space. They provide no uniform ratio on a sequence disappearing before the limit. Nontrivial total continuum identification and the actual upper remain open.

At fixed $R,n,\beta$, rejection from the joint prior in (2) costs at most $\exp[C'\beta n b^2(R+1)]$ proposals in expectation, by the action range. On rejection refresh $S,e,B$ and all links while keeping $D,k,t$ fixed. This needs no estimate of the partition function. The mean of $N$ independent signs has variance at most $1/N$, with no claim of a useful cost at exponential accuracy or an error estimate for the cap limit.

## 3. Why retaining the individual switch labels can lose an exponential

For a more stringent test set
$$
 U_R=\frac1{3b^2}\sum_{D,k}\sup_t
        |\sigma(t+l_k^*)-\sigma(t+l_k)|^2,\qquad U=\liminf_R U_R .
$$
With $d_k=l_k^*-l_k$, the supremum before squaring is $\tanh(|d_k|/4)$, attained at $-(l_k^*+l_k)/2$ by the formula for the logistic difference. Even the maximum over integers in $[-L-1,L+1]$ is equivalent up to an absolute factor, since the derivative of $\log\sigma'$ has modulus at most one and the difference integrates $\sigma'$ over a translated interval. When the supremum is at most $1/2$, $|d_k|$ is bounded by a constant times it. Otherwise use $2L$ and charge the exceptional fraction by $4U_R$. By (1) and Cauchy,
$$
               a_\beta(n)\le C(\sqrt U+\beta U).                    \tag{4}
$$

Here is a hostile finite example for the **reverse inference** from small signed price to small $U$. It respects swap purities, bounded per-edge log ratios and reflection of the two sides. It does not realize the Wilson law or claim the thermal or spatial consistency of such a family.

For one list of $M$ slots, divisible by three, take triplets of systems $A_i,B_i,C_i$, each of dimension eight, with a reflection exchanging $A_i,C_i$. The initial swap set is all $A$, the options are $B_i$, and the starred set is the full complement. The two-copy expectation of a swap on a subset is the purity of its reduced density operator, by contracting the two copies in a product basis. Take a product of local density operators. In one third of the slots use the reflected mixture
$$
 \tfrac12\left(\Phi_{AB}\otimes I_C/8 + I_A/8\otimes\Phi_{BC}\right)
$$
with $\Phi$ the projector on $8^{-1/2}\sum_{j=1}^8 |jj\rangle$. Then $\rho_A=I/8$, $\rho_{AB}=(\Phi+I/64)/2$, so the ratio of $AB$ purity to $A$ purity is $r=67/32>1$. In the other slots use pure product ends and a diagonal middle of purity $s=r^{-1/2}\exp(-e^{-n}/2)$. For $n\ge4$ this is in $(1/2,1)$, realized by the binary probabilities $(1\pm\sqrt{2s-1})/2$. Every local density operator is positive semidefinite with nonnegative entries.

Dropping the common $A$ purity gives $Z(S)=\prod_{i\in S}\lambda_i$ where the multipliers are $r,s,s$ repeated. Reflection gives $Z^*(S)=Z(D\setminus S)$. Thus
$$
 -M^{-1}\log(Z_M/Z_0)=e^{-n}/3,
 \qquad d_0=\log\frac{r^{-1}+2s^{-1}}{r+2s}.
$$
As $n\to\infty$ the latter has a strictly negative limit since $r-r^{-1}-2(\sqrt r-1/\sqrt r)>0$. Moreover $Z_{k+1}/Z_k$ is an average of the means of the remaining $M-k$ multipliers over $k$-sets weighted by their products. Each such mean differs from the original by $O(k/M)$, uniformly for $k\le M/2$. The starred ratios use the reciprocal multipliers. All means are bounded away from zero. Consequently $d_k$ stays bounded away from zero on a fixed positive fraction of the indices as $n,M\to\infty$. The analogue of $U_R$ for this list has a positive lower bound. Even though revealing $k$ allows a strong test, **forgetting** it in (3) leaves just the exponentially small signed price.

For comparison, identical independent two-level slots with thermal probabilities proportional to $(1,e^{-n h})$ give each multiplier $(1+e^{-2nh})/(1+e^{-nh})^2$. For $h>0$ fixed, the price per slot is of order $e^{-nh}$, and the squared switch contrast is of order $e^{-2nh}$. A single extra collapsing two-level factor can change a total log heat by at most $\log2$ and vanish from the spatial density. The positive phase inputs in (3) are essential.

**Search and checks.** Default-branch code and open PR searches for “Wilson replica swap purity interpolation” found no matches. Compare Matthew B. Hastings, Iván González, Ann B. Kallin and Roger G. Melko, [Eq. (10)–(11)](https://arxiv.org/pdf/1001.2335#page=3), for ratios of swaps on nested regions and modification of the sampling weight. Here the number of edges is fixed before the normalized experiment, while the set itself is reweighted. [Finite tests](critic132.py) check the prior, the local formula, the signed report, adverse purities and a wrong normalization. Same-family work only.

## 4. Retaining just odd winding in the four-replica experiment

Here use [TW132 (1)–(3)](tensor132.md) on its torus, with **fixed** prefix $A$ and next edge $e$. Return to that note's notation $D\ge2$ for its ratio bound. This experiment does not use the random-subset averaging of §1. Give $c=0$ prior probability $\sigma(t)$, keep $i_h=h\oplus c$, and jointly normalize the two runs and $c$ by the product of their Wilson weights. Generate the marks of TW132 §2 as there. Write $E_t$ for this normalized expectation and put
$$
 x=\log\frac{Z(A)Z(B)}{Z(A+e)Z(B+e)}
   =2\operatorname{atanh}d,\qquad |x|\le L'=2\log D.
$$
Then $\Pr_t(c=0)=\sigma(t+x)$. On $W_e^c$ the two contributions **before applying the prior** are equal by the winding relabelling of TW132. Thus
$$
 E_t\big[(1_{c=0}-\sigma(t))1_{W_e}\big]=\sigma(t+x)-\sigma(t).
$$
Now choose $t$ with density $g'(t)/H'$, where here the prime denotes a new function $g'(t)=\exp[-(|t|-L')_+/2]$ and $H'=2L'+4$. Report
$$
                 V_* = \frac{H'}{2g'(t)}(1_{c=0}-\sigma(t))1_{W_e}.
$$
Then $EV_*=\operatorname{atanh}d$, $EV_*^2\le C\log^2 D$, and the report vanishes identically when there is no odd winding at the root. For the mean integrate the logistic difference as in (3). For the second moment drop the indicator after squaring. At fixed $|t|>L'$ the probability that the selected orientation opposes the more likely prior orientation is at most $e^{L'-|t|}$. Otherwise the centered indicator has modulus at most $e^{-|t|}$. Its conditional second moment is therefore at most $2g'(t)^2$ everywhere. This proves the bound. The report need not be bounded. Conditional resampling of both fields and $c$ by joint Haar rejection has mean cost at most $\exp(48\beta n V)$ at spatial volume $V$, keeping $t,A,e$ fixed.

Finally average the report over positions in any order chosen independently of the fields. By TW132 (1), three times its expectation equals $(2G_n-G_{2n})/V$. This preserves every sign cancellation in the heat comparison, using one normalized tilted draw per position. At large coupling TW132 (5) cautions against applying absolute values to the sampled winding indicator. Neither this identity nor the finite variance bounds the signed mean at the required exponential scale.
