# IC94. The two one-sided costs at an arbitrary display

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument on the supplied Wilson law. Independent check open. This treats the signed comparison in the [round 93 handoff](sources93.md).

On the ordinary isotropic pure SU(2) Wilson circle use Haar probability, log weight $\beta>0$ times the sum of plaquette half traces, side $s\ge8$ even, $N=3s^3$, length $L=4d$, $d\ge4$. Write $X_i$ for the spatial rows, $X=X_0$, $R=(X_d,X_{-d})$, $A,C$ for rows $1,-1$ respectively with their intervening temporal links. Use **any** standard Borel channel $U$ from $X$ alone, sampled independently of the rest given $X$. Define
$$
 D(U)=I(A;C\mid U)-I(A;C\mid U,R),\qquad
 H(U)=I(X;R\mid U)=I(X;R)-I(U;R).
$$
All quantities are in nats before division by $N$. Put $P=T/\|T\|$ for the positive symmetric row transfer and $G_j=\log\operatorname{Tr}P^j$. Let $q_j=I(X_1;X_j\mid X)$, $2\le j<L$. Then
$$
 \boxed{\begin{aligned}
 D(U)&=H(U)+q_{L-1}-2e(U),\qquad e(U)=I(X;R\mid A,U),\\
 0&\le e(U)\le q_{d+1}\le q_d\le
        \frac{G_m-G_L}{d-m},\qquad 2\le m<d .
 \end{aligned}}                                                     \tag{1}
$$
In particular $|D(U)-H(U)|\le 2(G_m-G_L)/(d-m)$ simultaneously for all such channels. For any sequence of successive degradations, even a continuous path of increasing heat times, the **total variation of $D-H$** is at most $2q_{d+1}$. This also bounds the entire downward variation of $D$. No exponential upper for $H$ is assumed.

## 1. Bound the unsubtracted cost

Here is the transfer input explicitly. Split each spatial action in half between steps. In temporal gauge the remaining kernel before the spatial multipliers is the product of $\exp(\beta x_e\cdot y_e)$ in unit quaternion coordinates. Each factor is positive semidefinite by the tensor power series. Independent Haar integration of the temporal links averages the endpoint over vertex gauge transformations, an orthogonal projection commuting with this product by simultaneous invariance. The spatial multipliers preserve positivity. The continuous kernel is strictly positive pointwise. Its square has finite trace. The positive eigenvalues after normalization are at most one and include one. Thus $0\le G_j\le G_2\le C_\beta N$ for $j\ge2$, the last bound by uniform bounds $\exp(\pm C\beta N)$ on the raw kernel and a constant trial function.

For every $2\le m\le L-2$ one has
$$
                 \sum_{j=m+1}^{L-1}q_j\le G_m-G_L .                \tag{2}
$$
Cut out a return of length $m$ and retain the rows $0,\dots,k$ with $k=L-m$. Their density is the product of $k$ kernels $P$ times $P^m(X_k,X_0)e^{-G_L}$. Use as trial Markov law that same product of $k$ kernels with factors $\sqrt{\pi(X_0)\pi(X_k)}$ instead of the return, normalized by $\langle\sqrt\pi,P^k\sqrt\pi\rangle\le1$, where $\pi$ is the true one-row density. This is the cut of [OS93 (3)](strip93.md), with arbitrary end separation. By positivity
$$
       P^m(x,y)\le\sqrt{P^m(x,x)P^m(y,y)} .
$$
For odd $m$ apply Cauchy–Schwarz for the positive form of $P$ to the two kernels at power $(m-1)/2$. Both true terminal marginals equal $\pi$. The divergence to the trial law is therefore at most
$$
     -G_L+\int\pi(x)\log[P^m(x,x)/\pi(x)]\,dx\le G_m-G_L .
$$
Conversely, by the chain rule the divergence to **any** forward Markov law dominates
$$
 \sum_{i=2}^k I(X_i;X_0,\ldots,X_{i-2}\mid X_{i-1})
 =\sum_{i=2}^k I(X_i;X_0\mid X_{i-1})
 =\sum_{i=2}^k q_{L-i+1}.
$$
Indeed the initial and one-step marginal divergences are nonnegative. Conditioning on $X_0,X_{i-1}$ separates the intervening rows from $X_i$. Translation gives the last index, proving (2). With $X$ fixed the rest is an open chain, so $q_j$ is nonincreasing in $j$. The first $d-m$ terms in (2) are at least $q_d$ when $m<d$. Unlike [FL64 (2)](flow64.md), no opposite conditional information has to be subtracted.

## 2. Keep the arms on the true circle

At fixed $X$, $X_d$ separates $A$ from $X_{-d}$ on the open chain. Given its two endpoints the temporal links of a step have no further information about the remote labels. Thus $I(A;R\mid X)=q_d$. Also
$$
       I(X;R\mid A)=q_{d+1}.
$$
To see this, write $A=(X_1,v)$. Given $X_1,R$ alone, $v$ has product Haar law because changing gauge independently at all vertices of $X$ changes $v$ by arbitrary left multiplication and leaves these rows fixed. Thus the left side equals $I(X,v;R\mid X_1)=I(X;R\mid X_1)$. Open at $X_1$ and go backwards through $X$ to $X_{-d}$, which screens $X_d$. This gives the index $d+1$ as in the shift of [PS83 §2](past83.md). It would be incorrect to impose this Haar independence **after** adding an arbitrary display. Instead
$$
     e(U)=q_{d+1}-I(U;R\mid A)
$$
by the sampling rule. This proves its range and monotonicity under degradation. Reflection in time fixes $X$, interchanges the labels in $R$ and gives identical formulas with $C$.

The two steps are independent given $X,R$, while $X$ and $R$ are independent given $A,C$. The latter separation persists after adding $U$. Given $X$ the two temporal link lists are independent when their neighboring rows are supplied. Hence $I(A;C\mid X)=q_{L-1}$. Expanding in both orders gives
$$
 \begin{aligned}
 I(A;R\mid U)&=I(C;R\mid U)=H(U)+q_d-e(U),\\
 I(A,C;R\mid U)&=H(U)+2q_d-q_{L-1}.
 \end{aligned}
$$
The sum of the first two informations minus the third is $D(U)$. This proves (1). The displayed identities use only finite informations, including for an exact channel, since any information with $R$ across its boundary is bounded by finite Wilson log-density bounds. The incident variables have bounded positive conditional densities relative to their product Haar reference even given the display, by conditioning first on $X$ and the exterior.

## 3. Scale and limits

For $d=2^h$, $h\ge2$, (1) gives, even at fixed finite side,
$$
       \sum_{h\ge2} d\,\sup_U |D(U)-H(U)|
                 \le 12G_2 .
$$
Indeed $m=d/2$ gives $4(G_{d/2}-G_{4d})$ after multiplication and each dyadic drop occurs at most three times. In the spatial-first limit the same summation holds for the upper limits of the terms divided by $N$, with $G_2/N$ replaced by its spatial limit. For this last assertion take the limits of the individual pressure differences first. The fixed-period log partition per spatial site has a limit by spatial tiling with omitted boundary plaquettes at cost $O_\beta(L/s_{\rm tile})$ per site for fixed period $L$. For the Perron term, $(\log\operatorname{Tr}T^j)/j$ differs from $\log\|T\|$ by at most $G_2/j$ uniformly after the same volume normalization. This proves the required pressure limits. In particular the per-link error is $o(1/d)$ after space first for **all** $d$ by $m=\lfloor d/2\rfloor$ and monotonicity.

At exact $U=X$ the change is $q_{L-1}$. At constant $U$ it is $I(X;R)+q_{L-1}-2q_{d+1}$. At intermediate noise (1) leaves the actual lost information $H(U)$, which could be extensive. The extensive incident cost of [AJ93](adjacent93.md) alone does not imply an extensive change. Nor can monotonicity of $H$ alone exclude a rise at a positive duration.
