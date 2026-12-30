# LV286. A single positive neutral trace in a long direction

30 December 2026 UTC. Working variant of [SV286](vacuum286.md) on its ordinary Wilson laws, running conventions and geometric inputs, using [CP142 §2](period142.md), [OW256 §1](oriented256.md) and the even cell pressure arguments of [VP263](vac263.md) and [VI263](vac263extra.md). [Exact checks](vacuum286long.py). Same family, no independent verification.

## 1. One normalized rectangle

On a dyadic side $n$ use ordinary cubic Perron root $\lambda_n$ with both spatial half actions and time-link integrations. On the rectangle $(t,n,n,n)$ choose **one of the long axes** $i$ as time. Write $C_t^{(i)}$ for the raw partition averaged over its eight electric twists. Equivalently it is the ordinary neutral trace at time $n$ with spatial sides $t,n,n$. Its divisor below remains the ordinary **cubic** power, including the relative pressure of different spatial shapes.

For $a=13/64$, $t=an$, a single test suffices. On the isotropic pure SU(2) Wilson law at any common coupling $\beta>0$, for fixed $1<K<2$ and all sufficiently large $n$,
$$
  \boxed{\displaystyle
       C_t^{(i)}/\lambda_n^t\le K\quad\Longrightarrow\quad
       \operatorname{Var}_\mu(\Pi f)
           \le C_K(\ell/n)^2\operatorname{Var}_\mu f .}                 \tag{1}
$$
Here $\mu$ is any stationary infinite-lattice Gibbs law, $\Pi$ conditions on joint translation invariants, and the raw second-norm reading $f$ fits an even dyadic $\ell$-cube with $\ell\le n$. The implications at $m=o(n)$ are those of SV286 (1), including the unselected buffered vacuum. OW256 and [LV257](critic257.md) permit later periods on a finite window of sizes. This version uses just one size at the shorter period.

To check the ordinary inputs, the unsubtracted untwisted term of the positive average gives $Z_t=\operatorname{Tr}R^t\le 8K$ for the cubic ordinary transfer $R$ in its own Perron units. In the short time reading, CP142 §2 gives
$$
   C_l^{(i)}/\lambda_n^l=\tfrac14\sum_j r_j^l,\qquad 0\le r_j\le1,
$$
for $l=t,n$, the same list at both periods. Two twists give four magnetic backgrounds and the remaining electric average gives the even projection in direction $i$. CR141 §1 gives the magnetic norm bounds. Consequently at $l=n$ the ordinary neutral trace in cubic Perron units is at most $K$ by rotation. Thus $r_{\rm N}^n\le K-1$ on the cubic neutral complement. No ordinary charged contraction is assumed.

## 2. Two positive penalties

Assume the bounded-test estimate in SV286 §2 fails. Repeat its construction with $L=128$, $w=n/L$, $k=t/w=26$. The median step now has empty-interval factor at most $(K-1)^{1/8}$ since the neutral estimate is at $n$. The ordinary half-period heat is at most $8K$. We obtain an interior cell event $U$, invariant under signed cell permutations, with
$$
             \Pr_{n,\mathrm{st}}(U)=o(1),\qquad \nu(U^c)=o(1)
$$
for the ordinary stationary $n$ cylinder and a stationary Gibbs law $\nu$, respectively. In SV286 §2 any threshold in $[v,2v]$ works here. There is no adjacent-disagreement step.

For fixed $h>0$ use $G=\exp(-hN_U)$ and $B=\exp(-h(N-N_U))$ on the $N=kL^3$ cells. Repeat the same weights on rectangular tori with even cell counts. Let $P_X(d_1,d_2,d_3)$ be the ordinary infinite-time log pressure per site with weight $X=G,B$, and $P_{X,\infty}$ its bulk value. In every axis the one-slab operator is self-adjoint and has a strictly positive kernel. Reflection of the entire penalty and strict margins ensure commutation with spatial flips and the usual half-weight split. The simple positive top is neutral. Even powers give monotone ordinary pressure, convex in each reciprocal length, by the integer multiplicities of the absolute spectral list. Sending one length to infinity preserves these properties for the others. Moreover $P_{G,\infty}\le P_\infty$ by domination.

Write $P_n=n^{-3}\log\lambda_n$, $C_n=n^4(P_n-P_\infty)\to C$ on a subsequence as in SV286 §2. Testing the ordinary stationary vector over one $w$-slab and using the finite-window Gibbs entropy comparison in VI263 (2) gives, respectively,
$$
     n^4(P_G(n,n,n)-P_n)=o(1),\qquad
     n^4(P_{B,\infty}-P_\infty)\ge -hL^4\nu(U^c)=o(1).               \tag{2}
$$
Indeed the first slab norm in ordinary units is in $[1-hL^3\Pr_{n,\mathrm{st}}(U),1]$. For the second, restricting $\nu$ to a period $M$ divisible by $2w$ costs $O(\beta M^3)$ in entropy against the ordinary torus and expected penalty $h(M/w)^4\nu(U^c)$. Send $M$ to infinity first at fixed cutoff.

The key is to read the weighted trace **only in its reference direction**. It contains the neutral top with coefficient one. Thus for $X=G,B$,
$$
       C_t^{(i)}(X)\ge \exp\{t n^3 P_X(t,n,n)\}.                    \tag{3}
$$
There is no assertion that the crossed list divided by four is monotone in reciprocal length. After the reference length goes to infinity the pressure is the ordinary Perron pressure, and all remaining monotonicity arguments concern ordinary operators. Also
$$
       G+B \le 1+e^{-hN}
$$
pointwise since $(1-G)(1-B)\ge0$. Every raw twisted weight in the reference average is positive. Combining (2)–(3), $P_B(t,n,n)\ge P_{B,\infty}$ and (1)'s premise gives
$$
 \exp\{a n^4(P_G(t,n,n)-P_n)\}
          + e^{-a C-o(1)}\le (1+e^{-hN})K .                         \tag{4}
$$

## 3. Three ordinary secants

Put $Q_j=P_G(\infty^j,n^{3-j})$ for $0\le j\le3$, where the notation lists repeated lengths. Set $P_*=P_G(t,n,n)$ and $d_j=n^4(Q_0-Q_j)$. Then $d_0=0$, $d_3\ge C_n-o(1)$ by (2). Shortening one remaining side to $t$ or extending it to infinity gives
$$
       Q_j\le aP_*+(1-a)Q_{j+1},\qquad
       P_*-Q_{j+1}\le (P_*-Q_j)/(1-a) .
$$
Indeed the shortened ordinary pressure with some other spatial sides infinite is at most $P_*$ by monotonicity and symmetry. Iterate three times to find
$$
       d_3\le [(1-a)^{-3}-1]\, n^4(P_*-Q_0).
$$
Set $b=(1-a)^{-3}-1=64^3/51^3-1\in(0,1)$. Therefore (4) implies, after the cutoff limit at fixed $h$ and then $h\to\infty$,
$$
                      K\ge e^{aC/b}+e^{-aC}\ge2 .                  \tag{5}
$$
Here $C\ge0$. This contradiction gives the bounded-test estimate. SV286 §5 then gives (1) unchanged.

More generally any fixed dyadic $0<a\le1-2^{-1/3}$ works, choosing a sufficiently large fixed power of two $L$ with $aL$ even and $w=n/L\le n/128$. For fixed dyadic $1-2^{-1/3}<a\le1/2$ one has $b>1$, and this proof gives the smaller sufficient threshold $K<(1+b)b^{-b/(1+b)}$ by minimizing the right side of (5) for $C\ge0$. The upper limit $1/2$ retains the ordinary half-period heat bound. At $a=1/2$ this recovers the numerical threshold $8/7^{7/8}$ of VP263 for **one long orientation**, still with the cubic ordinary divisor.

A static neutral copy doubles the normalized trace, failing the strict test. The algebraic twist table of SV286 §5 has long average one and ordinary trace near eight. An arbitrary crossed list with one entry equal to one and all others zero has sum divided by four equal to $1/4$ in every power. Its log divided by the period increases as the period increases. It fails the required ordinary spectator monotonicity and need not come from a Wilson rectangle. This is why (3) precedes the three secants. Neither a measured neutral heat divided by its own rectangular Perron power nor a bound at a shrinking physical period substitutes for the stated test.

## 4. A later single period with the same threshold two

The same conclusion holds at $a=29/128$, $L=256$, $k=58$. Keep the two positive penalties. At fixed $h$ put $\lambda_G=\exp(n^3 Q_0)$ and $x_n=C_t^{(i)}(G)/\lambda_G^t-1\ge0$ by (3) and $P_*\ge Q_0$. Equation (2) and the estimate of the $B$ term in (4) give $\limsup x_n\le(1+e^{-hN})K-1-e^{-a C}$. In the crossed time reading use the $G$-weighted slab transfers. The same flips commute, and their magnetic norms are at most the ordinary $G$-weighted norm by even-length twist deletion as in SV286 §4. Consequently the $k$-th powers of the absolute ratios on the crossed list give numbers $0\le y_j\le1$ with
$$
       \sum_j y_j=4(1+x_n),\qquad
       \frac{C_{2t}^{(i)}(G)}{\lambda_G^{2t}}
            =\tfrac14\sum_j y_j^2\le 1+4x_n^2 .
$$
For $4x_n<1$, maximizing the square sum fills four entries to one and at most one fractional entry. This follows by moving mass to the larger of two fractional entries until one hits an endpoint, then truncating for summable lists. For $4x_n\ge1$ use $y_j^2\le y_j$.

Apply (3) at both periods to bound the shortened ordinary pressures in the secants. Use the three choices $a,a,a$ or $2a,a,a$ in that order. Passing first to the cutoff limit then $h\to\infty$, put $x=K-1-e^{-aC}\in[0,1)$. Thus
$$
 -\log(1-x)< a C \le
 \min\{ b\log(1+x),\, A\log(1+4x^2)+B\log(1+x)\},
 \quad A=\frac a{(1-2a)(1-a)^2},\quad B=(1-a)^{-2}-1 ,
$$
with $b=(1-a)^{-3}-1$. Set $H_d(x)=1-d+(1+d)x/2-dx^2/3$. The left minus the first upper is at least $xH_b(x)$, and left minus the second at least $x(H_B(x)-4Ax)$ using the first two terms of $-\log(1-x)$, the first three for $\log(1+x)$ and $\log(1+4x^2)\le4x^2$. At $x=13/80$ both parentheses are strictly positive by substitution. The first increases on $[0,1]$ and the second decreases there. This contradicts strictness throughout. The fractional crossed multiplicity costs the factor four inside the quadratic correction.

**Decision.** Seek the positive upper (1) on one auxiliary rectangle on the same trajectory as [GA30.5](activation30.md). This removes the window of sizes at the indicated aspect. The required compact upper, the independent early-time estimate, total interacting identification and a physical gap are open.
