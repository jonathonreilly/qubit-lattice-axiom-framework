# CR117. Opposite extensive precision bands in a gapped transfer

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic117. Same-family working counterexample to a stronger test in [round 116 §1](sources116-slow.md), outside Wilson theory. No empirical or framework inputs. Independent and formal verification open.

## 1. The test and the full circle

In [TC116 (2)](blocks116.md) write $W_n(h)$ for the deficit conditional on all observations, averaged over their actual law. Write $J_n(a,b)=W_n(a)-W_n(b)$ for the **signed** integral on $[a,b]$ by [SE116 §2](external116.md). Use $s=m^{12}$, $S=m^{11}$, $V=s^3$, $n=S^3$, $T=4\lfloor m^{3/2}/4\rfloor$, $C>0$ fixed and $d$ nearest even to $Cm\log S/2$. Use the singleton schedule $l=0$, $L=1$, $w=2\lceil J\log m\rceil+3$ with fixed $J>0$. Observe both strips of $w$ successive rows centered on the two arc midpoints. All entries have precision $h$ up to $H=K\log m$, for any sufficiently large fixed $K$.

There are strictly positive, symmetric, positive definite transfers with a fixed physical gap, with early $W_n(0)\le S^{3-1/33+o(1)}$, late $W_2(0)=o(1)$ and arbitrarily small polynomial terminal error by choice of $K$. Yet at the early lag two dyadic intervals of $[0,H]$, each of the form $[2^{-j-1}H,2^{-j}H]$, have signed integrals
$$
                  J_n\le -c n,\qquad J_n\ge c n                      \tag{1}
$$
respectively, with the negative one earlier and both at $h\asymp1/w$. The indices can depend on $m$. Even a summable allocation of nonnegative upper bounds over bands with total $o(n)$ fails. This does not refute a Wilson estimate using additional structure.

Take $n$ independent groups each of $D=\lfloor m^{1/3}\rfloor$ fair independent spin chains. Each has transition
$$
              P(x,y)=(1+rxy)/2,\qquad r=e^{-g/m},\quad g=2/(33C).
$$
In every row label the group by the invertible permutation
$$
             Q_1=X_1,\qquad Q_i=X_1X_i\quad(2\le i\le D).
$$
Conjugate the product transfer by that fixed permutation, and use its full rows for both targets and all Gaussian displays. Thus the Perron value is one, the physical gap is $g$, and the true trace is $(1+r^T)^{nD}$. There are $nD\le V$ signs in a row and $2wnD$ noisy entries, each a unit quaternion on the real axis with the other Gaussian coordinates immaterial. The displays are on one circle. At lag $u$ the latent pair has fair marginals and correlation $(r^u+r^{T-u})/(1+r^T)$. Hence $W\le I$ by the exponential tangent bound and each spin contributes at most that squared correlation by chi-square. Now $r^d\sim1/D$ and $r^{T/2}\le e^{-c\sqrt m}$, proving the raw estimates. At $H$, decoding just the two exact midpoint rows by observed signs has per-bit error $\le e^{-H/2}$. Their conditional entropy is at most $2nD\,h_2(e^{-H/2})$, with $h_2$ binary entropy in nats. This bounds the remaining conditional information because the exact midpoint rows separate the arcs even given the other observations, by the Markov factorization with independent observation noises. This proves the terminal claim for both lags.

## 2. A one-group comparison uniform in precision

At the early lag decode both target labels, calling the corresponding latent rows $A,C'$. Set $a=r^{d/2}$, so $Da^2\to1$. For one group only, consider the ideal law with independent fair midpoint spins $X_i$ and, given them, independent endpoint spins of means $aX_i$ at both ends. Repeat the midpoint row identically $w$ times with independent Gaussian noises, retaining the long-arc strip as independent data. The total variation from the actual group joint law of both targets and displays is
$$
                 \eta=O(Dw/m+D e^{-c\sqrt m}).                     \tag{2}
$$
Indeed keep the entire stationary short arc and the stationary long strip independently first. The circle density relative to these two pieces for a single spin is the product of the two connecting factors $1+r^{k}xy$ divided by $1+r^T$, with each gap $k\gtrsim T$. The product over $D$ spins thus differs uniformly from one by $O(D e^{-c\sqrt m})$. In the stationary short arc the chance of any flip in the displayed strip is at most $Dw(1-r)/2$. Replace only the displayed values there on that event, keeping actual endpoints and midpoint. This proves (2), uniformly under the channels.

The error in conditional mutual information per group is $O(D\eta+h_2(\eta))=o(1)$. For a finite variable with $M$ possible values, split the two joint laws including side information into a common part of mass $1-\eta$ and residuals. Conditioning also on the component flag costs at most $h_2(\eta)$ and the residual entropy is bounded by $\log M$. Apply this to each of the three conditional entropies, $M\le 2^{2D}$. Write $P$ for the joint law of the targets and displays and $Q$ for its display marginal times the two conditionally independent actual target marginals. The corresponding change in $\operatorname{TV}(P,Q)$ is $O(\eta)$ as well. Indeed the mean TV change of either conditional marginal under the first display law is at most $2\eta$ by inserting the other display marginal, so the change in $Q$ is at most $5\eta$.

## 3. Creation and disappearance of coherent correlations

In the ideal comparison the sufficient statistics of the repeated short display at $t=wh$ are $Y_i=tQ_i+\sqrt t\,G_i$ for independent standard normals. Conditional on $Y$ the $Q_i$ are independent of each other, with means $b_i=\tanh Y_i$. Put $B=Q_1$. Given $Y,B$, the endpoint pairs are independent across $i$. In each coordinate the endpoint means have absolute value at most $a$ and the covariance has absolute value at most $a^2$. For two signs the chi-square distance to the product law is the covariance squared divided by the product of the two variances, by expanding the binary probabilities. Therefore
$$
 I(A;C'\mid Y)\le O(Da^4)+ I(A;B\mid Y)
 \le O(Da^4)+\min\{a^2[1+(D-1)(t+t^2)],\ h_2(\Phi(-\sqrt t))\}.    \tag{3}
$$
The first cost for the anchor compares the conditional law of $A$ at fixed $B,Y$ to independent fair signs. Their biases are $aB$ and $aB b_i$, and $E b_i^2\le E Y_i^2=t+t^2$. The second cost uses the error probability of $\operatorname{sign} Y_1$, with $\Phi$ the standard normal distribution function. Thus for sufficiently small or large fixed $t$ the per-group information is arbitrarily small in the limit.

For $1\le t\le2$ put $F=D^{-1/2}\sum_{i=2}^D \operatorname{sign}(Y_i) A_i$, and form $G$ from $C'$ identically. Under the ideal laws,
$$
 E_P FG-E_Q FG
 =\frac{a^2}{D}E\left[\sum_{i=2}^D(1-b_i^2)
                  +(1-b_1^2)\left(\sum_{i=2}^D |b_i|\right)^2\right]
 \ \ge\ c_0>0 .                                                   \tag{4}
$$
Indeed given the midpoint the two endpoint scores are independent with common mean $aB\sum_{i>1}\operatorname{sign}(Y_i)Q_i/\sqrt D$. Its conditional variance given $Y$ gives the formula. In the square the distinct-index contribution alone is $(D-1)(D-2)E(1-b_1^2)(E|b_2|)^2$, and the last two expectations stay positive uniformly by continuity. Both scores have bounded fourth moments under either law. Given $X,Y$ under $P$ each has mean of magnitude at most $a\sqrt D$ and independent bounded centered summands before normalization, so expanding the fourth power suffices. The score marginals are unchanged under $Q$. By Cauchy against $|P-Q|$, (4) implies $\operatorname{TV}(P,Q)\ge c_1>0$, also under the actual one-group law by (2).

Write $G_\alpha=\int P^{1-\alpha}Q^\alpha$ for the **actual** one-group integral. Then $1-G_{1/2}\ge\operatorname{TV}(P,Q)^2/2$ by Cauchy on square roots. Concavity of $1-G_\alpha$ gives $1-G_{1/n}\ge 2(1-G_{1/2})/n$. The full deficit is exactly $n(1-G_{1/n}^{\,n})$ by independence of whole groups. Hence $W_n(h)\ge c_2 n$ uniformly over $wh\in[1,2]$, while (2)–(3) give $W_n(h)\le c_2 n/2$ for $wh\le t_0$ or $wh\ge t_1$ with some fixed $0<t_0<1<2<t_1$ and all large $m$. Take a dyadic endpoint $h_*$ with $wh_*\in[1,2]$, then a fixed number of doublings and halvings to reach these two regions. Telescoping separately on each side proves (1). The complete integral still equals the raw deficit up to the terminal error.

## 4. Controls and the outstanding question

* Replace the permutation by the identity. Conditional on the ideal displays the endpoint pairs are independent across coordinates, without paying for $B$ in (3). By (2)–(3) the actual $W_n(h)$ is $O(nD^{-1}\log m)$ uniformly in $h$. Thus the same transfer eigenvalues and endpoints allow qualitatively different bands. For independent refreshed rows all deficits are zero.
* Append independent rare chains and their masks from [MR116 §§1–3](masks116.md), reading the permuted rows through the same strips. One stack per physical unit cell, with mask shift $2^j$ cells, suffices, so there are $O(n\log m)$ extra signs per row. The target rows can be decoded. The endpoint masks are independent of all rare chains and all intervening observations, since they are refreshed at each time. At *every* precision the additional conditional information is at most the entropy of the first rare vector, bounded by $n\lfloor(\log_2 m)/4\rfloor h_2(e^{-m^{1/8}}+e^{-c m^{1/4}})$ by the exact circle marginals. This beats every inverse power uniformly. By multiplication of affinities so does the change in $W$ and in every signed band integral. The decoded normalized fixed-$j$ probes at physical time one still have norm $e^{-2^{-j}}$ after reflection and energy $2^{-j}$, as in MR116. Thus even the full precision profile at polynomial accuracy misses these arbitrarily light positive energies. Spatial rounding and the cone are not supplied by this model.
* The Wilson question remains to bound the **sum** with the true conditional displays, or show from the Wilson law why the amplification in (4) cannot occur. A positive lower on a single precision interval is insufficient. The exact sign of [SE116 §2](external116.md) survives this test. The counterexample uses a growing group of parities with one anchor and neither Wilson spatial reflection nor local plaquette interactions.

Targeted main code search for conditional information and parity and open pull-request search for Hellinger Markov parity found no matching comparison in the returned material. Compare Renato Renner and Ueli Maurer, [About the mutual (conditional) information](https://crypto.ethz.ch/publications/files/RenMau02a.pdf), p. 1 and footnote 1, for the elementary parity example, also in SE116 §5. The present argument uses a time separator of an invertible row transfer and the fractional deficit. No result from that paper is assumed. Analytic derivation and controls only, no independent review.

[Finite check](critic117.py) enumerates four spins given binary observations at several anchor reliabilities, comparing the exact conditional score covariance in (4) with the same calculation before permutation. Python 3 output was `hidden, partial, visible, identity, all exact: 9/32 17/64 9/64 9/64 0`. This checks the algebra only.
