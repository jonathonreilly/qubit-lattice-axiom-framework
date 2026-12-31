# UC310. An unweighted list of rows replaces both observed Wilson bands

31 December 2026 UTC. Working argument with [exact controls](short310.py). Compare [FB310](band310.md) and [GP309 §7](gaussian309.md). Same-family only. This uses the two true neighbors of each queried row. It is a different observation from rounding that row.

Use ordinary isotropic Wilson SU(2) in four dimensions, positive face cost $\beta(1-\operatorname{Tr}U_p/2)$ once per face, probability Haar, both spatial halves, integrated temporal links and the actual Perron divisor. Write $p_j$ for the Haar kernel of $R^j$, $Z_j=\operatorname{Tr}R^j$, $D_t=\log(Z_t^2/Z_{2t})$. Let $V=s^3$, $s\ge4$, $r=2V+1$, $\beta\ge2$, $0<\eta\le1$. We obtain a **single list** of rows $z_1,\ldots,z_N$, independent of the exterior, the time period and the tested state, with
$$
 \log N\ \le\ \tfrac32 r\log\beta+Cr+C\log(1/\eta),
 \qquad
 e^{-\eta}\le S(u,v):=\frac{\sum_i p_1(u,z_i)p_1(z_i,v)}
                              {N p_2(u,v)}\le e^\eta             \tag{1}
$$
simultaneously for every pair of rows $u,v$. The coefficients are all $1/N$. Each row in the list has a fixed spanning tree set to the identity.

On a real Wilson circle, given the two neighbors $u,v$ of a designated row, report index $i$ with probability proportional to $p_1(u,z_i)p_1(z_i,v)$. The index has a generally **nonuniform** distribution. No Perron function or divisor is required for this operation. Use fresh coins independently at the two opposite designated rows of any even $t\ge6$ and on the other independent circle. Compare the resulting pair law on two copies with interchanging just the second indices. For its affinity $A$,
$$
                    |D_t+\log A|\le8\eta.                        \tag{2}
$$
Thus both records use only the neighbors at distance **one**. There is no cost of an earlier heat. The alphabet estimate is for the output, excluding construction of the list, evaluation of the weights, and access to the neighbors.

## 1. A bound on every midpoint density

For fixed endpoints write $h_z(u,v)=p_1(u,z)p_1(z,v)/p_2(u,v)$. This integrates to one in $z$ and is separately vertex-gauge invariant in every row argument. Setting the tree of $z$ to identity leaves independent probability Haar on the remaining $r$ chords in this integral. Indeed the gauge obtained recursively from the tree with root frame fixed depends only on the tree variables and acts on each independent chord by left and right multiplication. Take a maximizing $z_*$ in this compact chart.

For the chord geodesics out of $z_*$ of lengths $\theta_e\le\pi$ parametrized on $[0,1]$, the second derivative of $\log h_z(u,v)$ is at least $-18\beta\sum_e\theta_e^2$. To see this, first fix temporal links on both adjacent steps. In each changed face the quaternion product has second derivative in norm at most the square of the sum of incident speeds, by the product rule and unit norms. For the spatial action this is at most four times the sum of squared incident speeds. Each chord occurs in four spatial faces, with a full weight from the two halves. Two temporal faces each add one squared speed. Differentiating the log integral over time links adds a nonnegative conditional variance to the mean second derivative. This computation is valid even when the maximizing configuration is far from flat.

The first derivative at the maximum vanishes. Consequently the ratio to the maximum is at least $\exp(-9\beta\sum_e\theta_e^2)$. Integrating over the product of caps $\theta_e\le\beta^{-1/2}$ and using Haar radial density $2\sin^2\theta/\pi$ gives
$$
                          h_z(u,v)\le H=(C_0\beta^{3/2})^r.       \tag{3}
$$
For instance take $C_0=100e^9$ by $\sin\theta\ge2\theta/\pi$ on these caps. No dimension-dependent radius is needed.

## 2. One list for every exterior pair

Draw the $N$ chart rows independently with the above chord Haar distribution. At fixed $u,v$, $h_z$ is in $[0,H]$ with mean one. For $0<c\le1/2$ the probability of $|S-1|>c$ is at most $2\exp(-Nc^2/(3H))$. Indeed $E\exp(\lambda h_z/H)\le\exp((e^\lambda-1)/H)$ by the secant inequality, for either sign of $\lambda$. Use $\lambda=\log(1\pm c)$ for the two tails and $(1\pm c)\log(1\pm c)\mp c\ge c^2/3$ by the second derivatives.

Changing one endpoint link through round distance $\delta$ changes either log transition in which it occurs by at most $3\beta\delta$, from four spatial halves and one temporal face, also after integration. Hence $\log h_z$ and $\log S$ change by at most $6\beta\delta$ per endpoint link. Cover the $6V$ endpoint links by a product net of individual radius $\eta/(100\beta V)$, of size at most $(C_1\beta V/\eta)^{18V}$ by packing disjoint half-radius caps. Take $c=\eta/4$ in the tail above. For
$$
 N=\left\lceil 48H\eta^{-2}\big(1+\log2+18V\log(C_1\beta V/\eta)\big)\right\rceil
$$
some list succeeds on the entire net by a union bound. There $|\log S|\le\eta/2$, and extending to arbitrary endpoints costs at most $.36\eta$. This proves (1). Fix this same list before any measurement. The proof concerns existence. It does not assert a feasible cost for finding or verifying the list.

## 3. The true channel and the doubled circle

The unnormalized kernel of each reported index between its endpoints is
$$
 L_i(u,v)=\frac{p_1(u,z_i)p_1(z_i,v)}{N S(u,v)} .
$$
Indeed those endpoints are joined by $p_2$ before the report. The sum is identically $p_2$. Denote the numerator divided by $N$ by $B_i$. It has rank one, with $e^{-\eta}B_i\le L_i\le e^\eta B_i$ pointwise.

Set $d=t/2-2\ge1$. The probability $P(i,j)$ on one circle is the integral of the cyclic product $L_i R^d L_j R^d$ divided by $Z_t$. Keeping both connectors nonnegative, replacing the two $L$'s by $B$'s costs at most $2\eta$ in log. The replacement is $p_{t/2}(z_i,z_j)^2/(N^2 Z_t)$. In the swap affinity there are four such probabilities under a square root. Thus the log cost is at most $4\eta$. After replacement the sum is
$$
 \frac{1}{N^4 Z_t^2}\sum_{i,j,k,l}
 p_{t/2}(z_i,z_j)p_{t/2}(z_j,z_k)p_{t/2}(z_k,z_l)p_{t/2}(z_l,z_i).
$$
This is a $2t$-circle with four segments carrying $\sum_i B_i=p_2 S$ instead of $p_2$, still divided by $Z_t^2$. Restoring them costs another $4\eta$ in log. This proves (2) without multiplying unordered operator inequalities. For $k$ independent experiments log errors add to at most $8k\eta$. Repeating observations on shared endpoints gives a different experiment.

## 4. A relative estimate for every late unit

Take stationary time at fixed side and coupling. Let $\Omega$ be the true positive Haar-unit Perron function and $P$ the conjugate Markov operator on $\Omega^2$ times row Haar. Write $I$ for the report between rows $U,V'$ two steps apart. For every real unit $f$ in this space take $g=P^M f$, $M\ge1$. Then
$$
 E\operatorname{Var}(g(U)\mid I)
 \le e^{2\eta}\langle g,(1-P^2)g\rangle
 \le \frac{e^{2\eta}}{M}(1-\|g\|_2^2).                          \tag{4}
$$
The joint mass element at $i$ is $\Omega(u)L_i(u,v)\Omega(v)\,du\,dv$. Replacing $L_i$ by $B_i$ gives a multiple of a product of identical probability laws. Test the true prediction error with the mean under each such product. First dominate by $e^\eta$ times the integrated error under the product measures with their original masses. There the error equals the integral of $(g(u)-g(v))^2/2$, so returning to the true law costs at most $e^\eta$ again. Finally $x^{2M}(1-x^2)\le(1-x^{2M})/M$ on $[0,1]$.

In particular $f$ can be any normalized centered survivor after any earlier wait. A bound $\|E[g(U)\mid I]\|^2\le1-c$ for all centered units would imply $1-\|g\|^2\ge c/(1+e^{2\eta}/M)$. Another sufficient upper at $s=2t$, $t/m\to A_0>0$, is $-\log A+8\eta\le\log(50/41)$ by [OR263 (1)](orbit263.md). Both upper inputs remain open. The list alone gives no physical gap, simple unselected vacuum or interacting identification.

## 5. Failure tests and sources

A reversible two-state transfer of eigenratio $\rho$ has purity $(1+\rho^{2t})/(1+\rho^t)^2$ at arbitrary positive stationary masses. A collapsing sign $\rho=e^{-1/m^2}$ costs $\log 2+o(1)$ at fixed $t/m\to A_0>0$. Any experiment satisfying (2) with $\eta=o(1)$ retains this obstruction. A list containing only the common state can instead give zero cost. The runner checks this failure and (1), (2), (4) on imbalanced lists by rational bounds. Positive fixed physical energy $\rho=e^{-c/m}$ passes the purity threshold at sufficiently large fixed $A_0$. The even massless oscillator control of OR263 §5 fails it. The Wilson cap bound (3) is not assumed on those controls.

For comparison see Nikhil Bansal, Vincent Cohen-Addad, Milind Prabhu, David Saulpic and Chris Schwiegelshohn, [Algorithm 1, §2.1 and Appendix B.1](https://arxiv.org/pdf/2405.01339#page=3). Their sample uses inverse sampling probabilities for clustering costs. Here a uniform Haar proposal works for all endpoint queries by (3). We proved the scalar concentration argument and its uniform extension directly. Main code and open PR searches for Wilson posterior coreset and Wilson sensitivity importance sampling band returned no matches. No priority is claimed.

## 6. Replace all long connectors by a single short-transfer matrix

There is no need to evaluate a half-period kernel to apply (1). Form the positive semidefinite $N$ by $N$ matrix $C_{ij}=p_2(z_i,z_j)/N$ at this same cutoff and side. Let $\gamma_i$ be its eigenvalues divided by its largest, in decreasing order starting at $\gamma_0=1$, extended by zero. Write $\rho_i$ for the corresponding eigenvalues of $R$. Then for every $n\ge1$
$$
 \boxed{\quad |\rho_i^2-\gamma_i|\le 2(e^\eta-1)\quad(i\ge0),
 \qquad \left|\log Z_{2n}-\log\sum_i\gamma_i^n\right|\le2n\eta. \quad} \tag{5}
$$
One can compute the normalized matrix using **unnormalized** two-step kernels because their scalar divisor is common.

Indeed the operator $B=\sum_i B_i$ is a sum of outer products and has exactly the same nonzero spectrum as $C$ by Gram duality. Since $B(u,v)=p_2(u,v)S(u,v)$, for every square-integrable $h$ the difference satisfies $|(B-R^2)h|\le(e^\eta-1)R^2|h|$ pointwise. This bounds its operator norm by $e^\eta-1$. The minimum principle bounds every corresponding eigenvalue difference by the same amount, including the top. Renormalization of each eigenvalue costs at most the top difference. For the second comparison integrate the cyclic kernel product with $n$ factors, using the diagonal integral at $n=1$. The unnormalized traces differ by at most $n\eta$ in log. The top of $B$ lies in $[e^{-\eta},e^\eta]$ by testing the true positive ground state and by positive domination. Its power costs another $n\eta$.

For even $t$ the ratio using the normalized finite matrix at exponents $t/2$ and $t$ therefore approximates $D_t$ to $4t\eta$. Taking $\eta=t^{-2}$ retains the coefficient in (1) at $s=2t$. Alternatively, a finite matrix bound $1-\gamma_1\ge c/m$ at **every** sufficiently large side and $\eta=o(1/m)$ would imply a physical contraction after arbitrary waits by (5). Neither matrix bound is proved. Even at constant precision the number of entries can be exponential in spatial volume.

## 7. A different reference at a short growing lag

Conditionally on [PC301 (1)](slab301.md) with its AD164i inputs, retain $s\ge8\lceil\sqrt\beta\rceil$, sufficiently large $\beta$, $l=\lceil\sqrt\beta\rceil$, and arbitrary fixed $0<\epsilon<1/2$. The stationary conjugation cancels in the cross ratio, so the Haar kernel $p_l$ has log cross ratio at most $U=C_\epsilon V\beta^{-1/2+\epsilon}$. Fix a row $w$ and use probability reference $q(z)=p_l(w,z)^2/p_{2l}(w,w)$ against Haar. This uses only finite bridges. Define
$$
 h_z(u,v)=\frac{p_l(u,z)p_l(z,v)}{q(z)p_{2l}(u,v)}.
$$
The ratio of its values at any two $z,z'$ is at most $e^{2U}$ by the two cross ratios with $w$. Its $q$-mean is one. Thus $H=e^{2U}$ suffices in §2, with unchanged endpoint Lipschitz constants. Draw the list from $q$. This gives $|\log S|\le\eta$ for $S=N^{-1}\sum_i h_{z_i}$ at
$$
             \log N\le 2U+C\log(\beta V/\eta).                      \tag{6}
$$
The list has equal coefficients in the new reference. In Haar coordinates the factors $1/q(z_i)$ are essential.

Use true neighbors at distance $l$ and probabilities $h_{z_i}/(NS)$. The proof of (2) is unchanged for even $t\ge4l+2$, with $d=t/2-2l$ and $B_i=p_l(\cdot,z_i)p_l(z_i,\cdot)/(N q(z_i))$. In (4) replace $P^2$ by $P^{2l}$ and $1/M$ by $l/M$, by $1-x^{2l}\le l(1-x^2)$. In (5) replace the matrix by $p_{2l}(z_i,z_j)/(N\sqrt{q(z_i)q(z_j)})$, $\rho_i^2$ by $\rho_i^{2l}$ and $Z_{2n}$ by $Z_{2ln}$. These are the same Gram and positive product arguments. Thus even the entire matrix has log entry count $o(V)$ at logarithmic running and $\eta=t^{-2}$, $s=2t$. Its physical contraction is still open.

## 8. A smaller reference constant and its obstruction

With the same notation use $h_z^0(u,v)=p_l(u,z)p_l(z,v)/p_{2l}(u,v)$ relative to Haar. Write $m(z)=\max_{u,v}h_z^0(u,v)$ and $M_0=\int m(z)\,dz$. Under the log cross ratio upper $U$ of §7 one has
$$
               e^{D_l}\le M_0\le e^U .                             \tag{7}
$$
Indeed take maximizing pairs $\alpha_z,\alpha_y$ for $z,y$. The two cross ratios give
$$
       m(z)m(y)\le e^{2U}h_z^0(\alpha_y)h_y^0(\alpha_z).
$$
Take square roots, multiply by $\sqrt{m(z)m(y)}$ and integrate. Cauchy on $\sqrt{m(y)h_z^0(\alpha_y)}$ and $\sqrt{m(z)h_y^0(\alpha_z)}$ gives $M_0^2\le e^U M_0$. For measurability choose the first pair on a countable dense list achieving a factor $1-\sigma$ of the maximum. This costs at most $(1-\sigma)^{-1}$ on the right after taking square roots, then send $\sigma$ to zero. The lower uses $u=v=z$ and integral Cauchy on $p_l(z,z)/\sqrt{p_{2l}(z,z)}$ and $\sqrt{p_{2l}(z,z)}$. All kernels are strictly positive and continuous on the finite compact space.

Thus sampling from density $q=m/M_0$ permits $U$ in place of $2U$ in (6). In fact the best possible essential upper of $h_z^0(u,v)/q(z)$ uniform in endpoints is $M_0$, by integrating $m(z)\le Hq(z)$. This choice requires a supremum over both exterior rows and its normalization. A bound forcing that reference cost close to one at physical scale would itself have to exclude a collapsing sign by (7). The subextensive estimate alone does not do that.
