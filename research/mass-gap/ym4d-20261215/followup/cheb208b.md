# CH208b. A signed return for the two posterior Wilson forecasts

26 December 2026 UTC. Working argument for the ordinary isotropic four-dimensional SU(2) Wilson circle with Haar probability and the two actual Poisson records of [PC207 (1)](poisson207.md). Use [SC207 §1](offset207.md) with fixed spread, including the shifts and the no-mark weights. No equilibrium selection, mixing or spectral premise. The time in the resampling operator below counts artificial updates.

## 1. A comparison in both directions

At fixed shifts and clock times condition on the displayed records $Z$. Group all spatial links of a time row, the outgoing temporal links and the starting Haar variables of a crossing into one layer. The second frame of a crossing is recovered using the temporal links. Every likelihood factor is within one layer or two adjacent layers, as is each term in the action. Hence on the even $B$-cycle, given all layers of one parity the others are independent, and an omitted layer has a conditional law depending only on its two neighbors and $Z$. This applies at the observed crossings too. Write $P_a$ for conditional expectation given all layers of parity $a$ at this fixed $Z$, and
$$
           K=(P_0+P_1)/2.
$$
The inner product is in the full posterior law. $K$ is a positive self-adjoint contraction. For functions $f,h$ on disjoint sets of layers, possibly also depending on $Z$, the pairing $\langle P_a f,h\rangle=\langle f,h\rangle$ follows by conditional independence of their omitted layers. The support grows by at most one layer in each direction. If the cyclic distance between the supports exceeds $d\ge0$, then
$$
 \langle q(K)f,h\rangle=q(1)\langle f,h\rangle\qquad(\deg q\le d).
$$
Indeed at each application the current support is still disjoint from that of $h$. No factorization of the observed records is used.

Let $S$ be half the sum of $2n$ independent fair signs, $n\ge1$. With $T_k(\cos\theta)=\cos(k\theta)$,
$$
 x^n=E T_{|S|}(2x-1),\qquad 0\le x\le1,
$$
since $E e^{i\theta S}=\cos^{2n}(\theta/2)$. These polynomials have norm at most one on the indicated spectrum. For $|S|\le d$ the pairing is unchanged. Otherwise the absolute difference is at most twice the product of the norms. Using $E e^{tS}=\cosh^{2n}(t/2)\le e^{nt^2/4}$ gives
$$
 |\langle f,h\rangle-\langle f,K^n h\rangle|
        \le 4\|f\|_2\|h\|_2 e^{-d^2/n}.                             \tag{1}
$$
In particular this is a uniform comparison at each record, with the actual conditional norms. There is no factor for the spatial volume.

For $B\ge16$, $m\ge1$, take $n=\lceil mB\rceil$. Center $f=D_i-E[D_i\mid Z]$ and $h=D'_j-E[D'_j\mid Z]$. Write $J_4(n)$ for the very same test as $J_4$ with its conditional covariance replaced **before squaring** by $\langle f,K^n h\rangle$. By (1) at $d=B/2-2$, bounded norms and the triangle inequality in the weighted measure,
$$
                  |\sqrt{J_4}-\sqrt{J_4(n)}|
                         \le C\beta e^{-cB/m}.                       \tag{2}
$$
The total measure apart from $\beta^2$ is bounded because the weight is summable in three spatial dimensions, each crossing has eight types per link and the clock lengths are at most two. One may estimate the new signed pairing by taking two independent posterior starts, evolving each for $n$ updates, reading half the product of the two differences at the initial and final times. Use two independent repetitions given the same $Z$ for the square. No assertion of practical posterior sampling is needed.

At any $0<a<1$, (2) still holds with another $C\beta e^{-aB/m}$ on the right if one inserts
$$
              {\bf1}_{[1-a/m^2,1]}(K)
$$
beside $K^n$ in the test. The omitted operator norm is at most $(1-a/m^2)^n$. Thus an exponential with some positive exponent for this **signed low-energy pairing** is equivalent to one for $J_4$ in the order of limits of SC207, $s=mL$ dyadic, $B\sim C_*m\log L$ even, $L\to\infty$ first for each sufficiently large $m$. Here $\beta(m)\asymp\log m$ is fixed by the calibration before taking $L$ large. Large diagonal returns of modes having little overlap with the opposite reading need not prevent this test. A lower on the massless comparison of SC207 that is a power of $B^{-1}$ survives (2) and the spectral deletion there when $B/m\asymp(\log m)^2$ and $\beta$ is at most polynomial in $m$.

## 2. Application directly to walls

Choose one padded tube around each of the two links at their separate crossings, with $\lfloor B/32\rfloor$ available interfaces on each side and spare layers as in [TB208b §§1–5](tube208b.md). The two padded intervals can have radius at most $B/8$ for all sufficiently large $B$. With their respective raw wall records $W,W'$ including boundary frames, set $u=E[f\mid Z,W]$, $v=E[h\mid Z,W']$. At fixed $Z$ these are functions of the corresponding time bands. Write $J_4^{\rm wall}(n)$ for the same test with pairing $\langle u,K^n v\rangle$. Here the evolution conditions on **only** $Z$, and updates the walls along with the other variables. On TB208b's hypotheses,
$$
 |\sqrt{J_4}-\sqrt{J_4^{\rm wall}(n)}|
       \le C\beta\left(e^{-cB/m}+e^{-c B e^{-C r^3}}\right).          \tag{3}
$$
Indeed decompose the difference at zero updates as $\langle f-u,h\rangle+\langle u,h-v\rangle$. In the first term $h$ is exterior to the first tube and in the second $u$ is exterior to the second tube. For each term apply the mean squared prediction change of TB208b (1) followed by conditional Cauchy and the uniform bounds on the exterior functions. Integrate in the weighted measure as above. Now (1) applies to $u,v$ with $d=\lfloor B/8\rfloor$. The same spectral deletion applies in (3). The choice $r^3\le c_0\log m$ with sufficiently small $c_0$ makes the extra error at most $C\beta e^{-c B/\sqrt m}$ on the stated calibration. This does not estimate the retained signed pairing.

## 3. Simultaneous restriction to several grids

There is freedom in the choice of updates, including on the posterior with both records. Let $1\le b\le m$ be an integer. Take any finite probability mixture of conditional expectations $P_\alpha$ given $Z$ and a fixed subset of the raw and auxiliary coordinates. Require that the omitted variables split into blocks with no action or likelihood factor meeting two different blocks. Require also that the time layers used by each omitted block together with all factors touching that block have cyclic diameter at most $b$. Denote the mixture by $K$. The choices may depend on $Z$ alone.

For instance, keep all variables on a set of time layers with successive cyclic gaps at most $b$. In each intervening slab one may additionally keep the walls of any spatial tiling of TB208b, including the required starting frames. Each remaining block then uses layers strictly inside the slab and touches at most its two endpoint layers. The walls and time layers can be translated differently in different choices. Product Haar and locality give the required conditional independence.

For functions on time supports at distance greater than $b$, $P_\alpha$ preserves their pairing in the sense of §1, since no omitted block is used by both. The updated function is supported on the $b$-neighborhood of its former support. Thus (1) holds for the mixture with $d=\lfloor B/(16b)\rfloor$ when the initial distance is at least $B/8$ and $B\ge32b$. In (2) and (3) one may use
$
       n=\lceil mB/b^2\rceil,\qquad
       \Pi={\bf1}_{[1-a b^2/m^2,1]}(K),\qquad 0<a<1.
$
Indeed $d^2/n\ge cB/m$ and $(1-a b^2/m^2)^n\le e^{-a B/m}$. All spectral pairings are measurable by bounded approximation of spectral indicators by limits of continuous functions, then polynomial approximation.

Every surviving vector $g=\Pi g$ obeys the simultaneous restriction
$
 E_\alpha\|g-P_\alpha g\|_2^2=\langle g,(I-K)g\rangle
       \le a(b/m)^2\|g\|_2^2.                                     \tag{4}
$
The expectation over grids in (4) is at each fixed record. With $b$ comparable to $m$ the test takes order $B/m$ updates of larger blocks. For $b=o(m)$ any retained vector must be reconstructed to vanishing relative mean squared error from the fixed coordinates of a random grid. In particular for $\epsilon>0$ the share of grids where the relative norm error exceeds $\epsilon$ is at most $a(b/m)^2/\epsilon^2$. One must still estimate the signed pairing on this subspace. Discarding a term of order $b/m$ in its place would not be exponentially accurate as $L$ grows at fixed $m$.

The polynomial propagation step occurs in [KB190 §2](critic190.md), [SP185i §2](speed185i.md) and the conditional row calculation [GS135 §1](signed135.md). The random walk expansion is the Chebyshev argument of the Carne–Varopoulos bound, proved directly here. The point of (2)–(3) is the two-sided comparison at one artificial time for the actual signed pair, allowing deletion of the fast part before the square. It gives no lower bound on the gap of the updates, no physical rate for the slow part and no total continuum construction. [Finite test](cheb208b.py) uses a positive tilted binary circle and a failure of replacing the signed pair by a diagonal return.
