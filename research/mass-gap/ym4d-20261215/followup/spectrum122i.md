# WS122i. The conditional square at twice the lag

21 December 2026 UTC. Working argument on the ordinary isotropic four-dimensional pure SU(2) Wilson law at any fixed $\beta>0$, half trace and probability Haar. Inputs are the plane and spatial cut hypotheses of [UP80 (2)](posterior80.md), [BE80 (3),(6)](boundary80.md) and [RA81 (1)–(5)](ratio81.md). No framework or empirical input. Independent checks open.

## 1. Estimate on the original experiment

Take any stationary infinite law under these hypotheses. On a spatial cube of side $L\ge4$, $V=L^3$, read all outgoing spatial links $x,y$ at times $0,j$. Give the whole spatial exterior $b$ of the **initial** cube. Write $\mu$ for its law, $q_b$ for the conditional joint density, $p_b,\tau_b$ for the actual conditional marginals. Put
$$
 U_b=q_b/\sqrt{p_b\tau_b},\qquad Z_b=\int U_b^2,\qquad
 Z_b^+=1+\chi^2(\text{joint}\Vert\text{product})
$$
where the last experiment retains the **whole** time-$j$ row and the same $x,b$. The product is formed after conditioning on $b$. Thus $\log Z_b$ and $\log Z_b^+$ are order-two divergences. Use the periodic spatial transfer $P$ divided by its Perron eigenvalue, $G_m=\log\operatorname{Tr}P^m$, nonzero eigenvalues $e^{-E_i}$ counted with multiplicities. Set
$$
 B=C_0\beta L^2,\qquad d_j=C_1\beta V\sqrt{j/L}\qquad(1\le j\le L)
$$
with sufficiently large absolute constants. For almost every starting exterior, simultaneously at these lags,
$$
 \boxed{\displaystyle
 Z_b\le Z_b^+\le e^{C jB}
   \sum_i\min\{1,e^{d_j-2j E_i}\}
 \le \exp\{C jB+G_{2k}+(k/j)d_j\}\quad (1\le k\le j).}           \tag{1}
$$
The integer $k$ can be chosen after the spectrum. The first sum charges at most one per level before the common wall factor. In particular for every $1\le k\le L$, **all** $j\ge\lceil(k^2 L)^{1/3}\rceil$, including arbitrarily late times,
$$
 \boxed{\displaystyle \log Z_b^+(j)\le G_{2k}+ C\beta V(k/L)^{2/3}.} \tag{2}
$$
The lag inside $Z_b^+$ is indicated explicitly here. At the original lag $j\le L$ the complementary estimate is $\log Z_b\ge G_{2j}-CjB-u$ except on exteriors of probability $\le e^{-u}$, $u\ge0$, by RA81. The estimates are for the square itself, before taking its logarithm or averaging over the exterior.

With $k=j$ the new upper requires no net or exceptional set and removes the logarithm under the root in BE80 (1) for this direction. With a shorter return the cost relative to **the same** $G_{2j}$ is
$$
 C jB+\min_{1\le k\le j}\{G_{2k}-G_{2j}+(k/j)d_j\}.               \tag{3}
$$
A shorter return can lose a real pressure difference. In (2) the comparison is explicitly to $G_{2k}$.

## 2. Proof and location of the excess mass

Use $A=P^j$, $f_b=\sqrt{p_b}$, $s=P^j f$, $r=M^j f$ for the exterior compression $M$ of UP80. The letters $s,r$ here denote functions of the interior argument and $b$. Write $W$ for multiplication on the interior by $w=r_b/s_b$. Comparisons from RA81 (2) give
$$
 e^{-3jB} A(x,y)^2 w(y)\le U_b(x,y)^2\le e^{3jB} A(x,y)^2 w(y),
 \qquad s_b\ge e^{-jB} P^{2j} r_b .                              \tag{4}
$$
The latter follows by applying $P^j$ to $f_b\ge e^{-jB} P^j r_b$. Two different bounds apply to the **same** multiplier.

* BE80 (3) gives $s_b\ge e^{-D}f_b$ and $r_b\le e^D f_b$, with $D=(2n+j)B+C\beta Vj/n$ for any integer $n\ge4$. This is just the positive direction of [OS80 (2)](step80.md) inserted on the interior before applying the exterior powers. Choose $n=\max(4,\lceil\sqrt{jL}\rceil)$. Thus $w\le e^{d_j}$ for an absolute $C_1$. No negative moment at an arbitrary exterior point is used.
* $P^j W P^j\le e^{jB}I$ as quadratic forms. Indeed $W^{1/2}P^{2j}W^{1/2}$ applied to $r_b/\sqrt w$ is bounded by $e^{jB}$ times that positive vector by (4). The symmetric Schur test follows by using $2ab\le a^2+b^2$ with the ratio of vector values in the two factors. Exchange the two factors of the resulting operator product to obtain the assertion. At fixed sizes the functions can use the positive versions of BE80. Equivalently the Schur test can be applied first on sets where the test vector and its reciprocal are bounded.

Now $e^{-3jB} Z_b\le\operatorname{Tr}(P^j W P^j)$. In the $i$th unit eigenvector the diagonal of this positive trace class operator is bounded by **both** $e^{jB}$ and $e^{d_j-2j E_i}$. Null vectors contribute zero. This avoids tracing the identity when the period in RA81 (8) equals twice the lag. More precisely, in the positive sum
$$
 \int (P^{2j})(y,y)\,w(y)\,dy
      =\sum_i e^{-2jE_i}\int |\phi_i(y)|^2w(y)\,dy,
$$
the part with $E_i>H$ is bounded by $e^{d_j-2(j-k)H+G_{2k}}$. Here $\phi_i$ are the unit eigenfunctions. This is a split of the positive comparison trace. No claim is made about a common eigenbasis for $U_b$ and $P$.

For the whole row, condition its exterior $c$ on $x,y,b$ and then on $y,b$ alone. Each law is within factors $e^{\pm 2jB}$ of the same measure proportional to $f_c(y)M^j(b,dc)$ by the unprojected UP80 comparison, as in [SQ81 §2](square81.md). Thus the conditional likelihood increases by a factor at most $e^{4jB}$ when $c$ is included. Integrate the likelihood against the true joint law to get $Z_b^+\le e^{4jB}Z_b$. The other direction is data processing. Finally $\min(1,e^z)\le e^{kz/j}$ gives (1).

The full rows form a Markov chain by the plane hypothesis (708) used in [RI79](collision79.md). Conditioning on the initial exterior leaves the forward transition unchanged. The likelihood at a later full row is the conditional expectation under the product experiment of the likelihood at the earlier full row, using the common transition on the row coordinate. Jensen gives monotonicity of $Z_b^+(j)$ for fixed $b$. Apply (1) at $\lceil(k^2 L)^{1/3}\rceil\in[k,L]$ to prove (2). This step would be unjustified on finite cubes alone.

## 3. A rate with the fast spectrum removed from the upper error

For instance if an applicable heat estimate gives $G_{2k}/V\le a_*+C_\beta k^{-p}$ through $k\le L$, with $p>0$, choose $k=\lceil L^{2/(3p+2)}\rceil$. For $j\ge\lceil(k^2L)^{1/3}\rceil$ the upper per base in (2) is $a_*+O_\beta(L^{-2p/(3p+2)})$. This example is conditional. With no assumed speed let $a(2k)$ be the pressure limit and $s_*=\lim_k a(2k)$ as in [EL79 (2)](likelihood79.md). Its spatial cut bound gives
$$
 \frac{\log Z_b^+(j)}{V}\le
  s_*+\inf_{1\le k\le L,\ k^2 L\le j^3}
     \{a(2k)-s_*+C\beta(k/L)^{2/3}\},
$$
when the set is nonempty. Neither dropping $s_*$ nor replacing the infimum by zero is justified. In particular a band of $\exp(sV)$ levels at $E_i\ll 1/j$ contributes at that rate even to the capped sum in (1). A single extra level at a vanishing energy is invisible after division by volume. No physical exponential estimate or calibration is obtained here.
