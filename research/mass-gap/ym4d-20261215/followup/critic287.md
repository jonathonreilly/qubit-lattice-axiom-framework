# PS287. A common Wilson sign throughout the physical interval

30 December 2026 UTC. Research argument using [AH286](signal286.md) and its [ordinary geometry](graph286.md). No empirical premise or independent verification. [Finite diagnostics](critic287.py).

## 1. The killed return

Use ordinary isotropic four-dimensional pure SU(2), probability Haar, Wilson cost $\beta(1-\operatorname{Tr}U_p/2)$ per face. Keep both spatial half actions, integrate temporal links and divide the finite box transfer by its actual Perron root to obtain $R$. Take stationary time first for the proof. Use $A=R^M$, $r=\lambda_1(A)>0$, $Z=\operatorname{Tr}A$ and the exterior kernel $H$ of AH286 for even $p\ge2$. Thus $H(x,y)=w(x)w(y)\langle u_x,u_y\rangle$ with $\int w^2=2$. Put
$$
 \Lambda=\frac{-p\log r+2\log Z}{p-1},\qquad
 d=\operatorname{Tr}[(I-R)H].
$$
Then $Md\le\Lambda$. Indeed a positive interval level $\lambda$ costs $M(1-\lambda^{1/M})\le-\log\lambda$. The inclusion law of AH286 §1 and its Jensen proof bound the sum of the two log costs. Zero levels have zero inclusion.

Use the **same** common Gaussian direction, retention $s_+s_-\ge1/8$, fair side $T$, end $v_T=w1_T/\sqrt{s_T}$ and initial row $x$ with density $v_T^2$ as in AH286. With $\Pi_T$ multiplication by $1_T$, put
$$
 K_T=(\Pi_T R\Pi_T)^M,\qquad Y_*=(K_T w)(x)/w(x).
$$
Every intermediate row must have that same sign. We have
$$
 \boxed{\quad (1-r)/2\le \mathcal L\le
 E[(1-Y_*)_+\mid\text{retained}]
 \le40(\sqrt2+10\sqrt\pi)\sqrt\Lambda .\quad}                    \tag{1}
$$
The lower bounds follow by AH286 and entrywise domination. This also treats a positive period with any number of intermediate observations omitted.

## 2. A maximal estimate before reweighting

Let $\Omega$ be the positive unit Perron function. In its stationary chain $X_0,\ldots,X_M$ with law $\pi=\Omega^2dx$ and Markov operator $P=\Omega^{-1}R\Omega$, use the Hilbert vector
$$
 F(x)=w(x)u_x/\Omega(x),\qquad a_j=\|F(X_j)\|,\qquad B_j=g(F(X_j)).
$$
A common isonormal process $g$ is taken independently of the chain, as in AH286. The mean square of $F$ is two and its Dirichlet form is $d$ by the Gram identity. In particular
$$
 E\max_{0\le j\le M}|B_j-B_0|^2\le25 M d.                        \tag{2}
$$
Indeed fix an almost-everywhere square-integrable scalar reading $B=g(F)$, and take $h=(I+P)^{-1}B$, defined since $P\succeq0$. For each step take
$$
 D_i^+=h(X_{i+1})-Ph(X_i),\qquad D_i^-=h(X_i)-Ph(X_{i+1}).
$$
These are forward and backward martingale differences by stationarity and reversibility. Their difference is $B_{i+1}-B_i$. Each has mean square $\langle B,(I-P)(I+P)^{-1}B\rangle\le\langle B,(I-P)B\rangle=:b$. Doob in the forward order bounds the second norm of the maximum absolute prefix sum by $2\sqrt{Mb}$. For backward differences use the entire sum minus a backward prefix, giving $(1+2)\sqrt{Mb}$. Add and square, then average over $g$ to obtain (2).

Compare Assaf Naor, Yuval Peres, Oded Schramm and Scott Sheffield, [Lemma 4.3 (9)–(10) and proof, pp. 9–10](https://arxiv.org/pdf/math/0410422#page=9), [maximal variant, p. 23, item 8](https://arxiv.org/pdf/math/0410422#page=23). They treat finite stationary reversible chains, using two filtrations and a two-step difference. Here the positive spectrum permits an inverse at $-1$ for a one-step telescoping identity on the full row space. We include the backward terminal sum explicitly. No finite-state approximation or stationarity of a sign-selected bridge is assumed.

For any fixed path with $a_0>0$ let $C$ be the event the signs are not all identical. Gaussian regression gives $B_j=b_jB_0+Z_j$ with the whole residual independent of $B_0$ and $b_j=\langle F(X_j),F(X_0)\rangle/a_0^2$. If some $b_j<1/2$, the standard deviation of $B_j-B_0$ is at least $a_0/2$. Otherwise a sign change requires $|B_0|\le2\max_j|Z_j|$. The bounded density of $B_0$ and Jensen conditional on all the residuals therefore give in both cases
$$
 \Pr_g(C)\le\sqrt{2\pi}\,E_g\max_j|B_j-B_0|/a_0.
$$
For the Wilson transfer $w>0$ almost everywhere from positive inclusion of $\Omega$. Apply AM–GM, reversal, Cauchy and (2) to obtain
$$
 E[a_0a_M1_C]\le E[a_0^2 1_C]\le10\sqrt\pi\sqrt{Md}.               \tag{3}
$$
In Haar coordinates the left side is exactly the path mass with both end weights $w$ lost by requiring one sign. In particular there is no union cost proportional to the number of observations.

For each split, sum the conditional clipped losses over the two sides with weights $s_T$. Their sum is at most
$$
 \int w |w-Aw|+E_{\rm chain}[a_0a_M1_C].
$$
Indeed on each starting side subtract the unrestricted endpoint reading first, then charge the missing nonnegative paths. The first term is at most $\sqrt{2\Lambda}$ since $\langle w,(I-A)w\rangle\le\operatorname{Tr}[(I-A)H]\le Md$ by positivity of entries and spectral comparison. Now use (3) and the AH286 factors $5\cdot16/2$. This proves (1).

## 3. Independent conditional opportunities on actual Wilson paths

Write $q_T=\langle v_T,A v_T\rangle$ and take the normalized open path with ends $v_T,v_T$ and divisor $q_T$. Its probability of at least one exit is exactly
$$
 1-\langle v_T,K_T v_T\rangle/q_T.                                  \tag{4}
$$
The mean of $1-\langle v_T,K_T v_T\rangle$ on retained signs and fair sides is at most the right side of (1), since clipping can only increase the mean loss. Expression (4) is at most this unaveraged deficit since $q_T\le1$.

Restore time links in the open path. Select the even interior times, or the odd ones. At each selected time $j$ leave unobserved a prescribed subset of spatial links, retaining the complete remaining field. Conditional on this exterior the fills at the selected times are independent because no face meets two selected slices. In particular if no two chosen links at one time share a spatial plaquette, the fill there is product on unit quaternions with factors
$$
 \mu_i(dx)\propto\exp\{\beta(\textstyle\sum_{h=1}^6 u_{ih})\cdot x\}\,dx .
$$
Four staples are spatial and two come from the neighboring rows with their actual time transports. Each interior spatial face carries both half weights. The selected sign and the two endpoint weights are fixed in this conditioning. Let $z_j$ be the conditional probability that the filled row is outside $T$. Then
$$
 E[1-\exp(-\textstyle\sum_j z_j)]\le E[1-\prod_j(1-z_j)]
 \le 40(\sqrt2+10\sqrt\pi)\sqrt\Lambda.                             \tag{5}
$$
The outer law includes the retained split, fair side and normalized path. A fixed positive chance that the sum exceeds any fixed positive constant therefore suffices for a strict interval margin when $\log Z=o(p)$. This is weaker as an input than a lower on the fraction of wrong rows.

At $M/m\to A_0>0$, every $s\ge2M$, take $p$ as in AH286 using EX283. If $r\to1$ then $\sum_j z_j\to0$ in probability. For a uniform selected time $J$, $M z_J\to0$ in probability. Indeed the fraction with $M z_j>\epsilon$ is at most $\min(1,M\sum_j z_j/(\epsilon\#\{j\}))$. This argument does not assert convergence of the untruncated mean of the sum. At time $J$ reveal any further entries in predictable order. Conditional probabilities of a wrong fill form a nonnegative martingale $z_{J,i}$ starting at $z_J$. Thus the conditional probability of $M\max_i z_{J,i}>\epsilon$ is at most $\min(1,Mz_J/\epsilon)$, tending to zero in mean. The statement is for each rule, without a simultaneous supremum over rules seeing unexposed entries.

## 4. A linear variant and adverse controls

At the same split let $h_\pm=(\pm w g(u))_+$. They are disjoint and
$$
 E_g\sum_\pm\langle h_\pm,(I-R)h_\pm\rangle\le d
$$
by the nonnegative off-diagonal pairing between opposite parts. Both squared masses are bounded below by an absolute constant on a fixed positive share of retained directions. Indeed the expected $w^2$ mass with $|g(u)|<t$ is at most $2\sqrt{2/\pi}\,t$. For sufficiently small fixed $t$, with at least half the conditional probability this mass is at most $1/32$, leaving each squared norm at least $t^2/32$. On this additional selection the expected deficit of each normalized killed return is $O(Md)$ by $1-x^M\le M(1-x)$ on the spectrum of $\Pi_T R\Pi_T$. There is no inverse mass estimate for the original stationary state.

For two states of stationary weights $1-\epsilon,\epsilon$, transition $P=\rho I+(1-\rho)\mathbf1\pi$, $0<\rho<1$, the exterior kernel is $I$, retention selects singletons and the killed loss is exactly
$$
 1-\tfrac12\sum_i[\rho+(1-\rho)\pi_i]^M.
$$
It tends to zero for $\rho=e^{-1/m^2}$ and stays bounded below for $\rho=e^{-g/m}$ with fixed $g>0$, uniformly even when $\epsilon\to0$. However (5)'s lower is **not necessary**. In the latter case with $\epsilon\to0$, the two endpoint bridges on each singleton stay there with probability tending to one, since $P^M_{ii}=\rho^M+(1-\rho^M)\pi_i$ and $P_{ii}^M/P^M_{ii}\to1$ for both. Thus even the full conditional fill test can vanish for a gapped rare state. Retain the missing total return in (1). An extra exact vacuum gives zero killed loss in the two-state diagonal limit. A product with the zero-deleted massless shell on diverging physical sides as in SG286 §6 has $\log Z=o(p)$ and $r\to1$, so (1) and (5) vanish there as well.

**Decision.** Keep the whole path and the total return. Test the conditional alternatives of (5) with their actual six-staple pins, including collective changes of the unobserved region. No strict interacting Wilson lower, matched construction, vacuum simplicity or physical edge has been obtained.
