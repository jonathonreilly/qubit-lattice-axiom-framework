# AN104. Removing a spatial annulus from the actual random mask

20 December 2026 UTC. Same-family working proof using the finite displays and notation of [OA104](other104.md). This estimates a change of the conditioning set in [CP103 (9)](caps103.md), with the **same** retention probability on both sides of the missing region. The far exterior is still supplied. No empirical input or independent verification.

## 1. A square sum

Let $Q_j$ be concentric ternary spatial cubes, $|Q_j|=b^j$, $b=27$, through any $M$ with $3^M\le L$. There is no relation to the period $B$ here. Use either $D=G$ (the opposite Gaussian seam) or $D$ empty. For $n<m$ write $U=Q_n$, $W=Q_m\setminus Q_n$, $O=Q_m^c$. For each tested outgoing edge $e$ of $U$ use the independent retention mask $Y(q)$ of the other readings as in CP103. Define
$$
 a_{nm}(D)= b^{-n}\sum_{e\in U}\int_0^1
 I(Z_e;Y_W(q)\mid D,Y_{U\setminus e}(q),Y_O(q))\,dq .
$$
Sums count three oriented readings per base, and only the tested edge lacks its flag. With $C=6\log(1+\beta)$ and $A=b/(b-1)$,
$$
 \boxed{\displaystyle
 \sum_{m=1}^M \max_{0\le n<m} b^{n-m} a_{nm}(D)^2\le 4 A C^2 .}       \tag{1}
$$
In particular the integrated change in $I(Z_e;G\mid Y)$ when deleting this annulus is controlled even with absolute values **inside** the edge sum and integral. Its corresponding square sum is at most $16 A C^2$, by chain rule and (1) with and without $G$.

## 2. First increase the exterior retention

For the same tested edges and averaging factor $b^{-n}$ write $f(q,r)$ for the sum of the entropies of $Z_e$ minus its noise entropy given $D,Y_{U\setminus e}(q),Y_O(r)$. Write $g(q,r)$ for the same sum also given $Y_W(q)$. Both are coordinatewise nonincreasing by independent thinning and belong to $[0,C]$. Put $v(q)=f(q,q)$ and $a=a_{nm}(D)$. At $q\le r$,
$$
 f(q,q)-g(q,q)\le f(q,r)-g(q,r)+ v(q)-v(r).                        \tag{2}
$$
Indeed increasing the exterior retention lowers the subtracted entropy and $f(q,r)\ge v(r)$. In the first difference on the right increase also the annulus retention in the subtracted term to $r$. Then
$$
 \int_0^r [f(q,r)-g(q,r)]\,dq
 \le b^{-n} I(Y_U(r);Y_W(r)\mid D,Y_O(r))=:J_{nm}(r).            \tag{3}
$$
To see this, the information between a randomly disclosed $Y_U(q)$ and the **fixed** $Y_W(r)$ given $D,Y_O(r)$ is a polynomial in the independent disclosure probabilities. Its derivative on the diagonal is the sum of the gains upon toggling one edge, with all other inside edges held at probability $q$. The flags are independent. Thus the enlarged integrand is precisely the normalized derivative and the information starts at zero. No derivative of an infinite conditional law occurs.

For $0<\delta\le1$ integrate (2) over $0\le q\le1-\delta$ and $q\le r\le q+\delta$. The omitted $q$ interval costs at most $C\delta^2$ after multiplying $a$ by $\delta$. For each shift $u\in[0,\delta]$, the integral of $v(q)-v(q+u)$ on the retained interval is at most $Cu$ by telescoping. Use (3) on the remaining nonnegative term. This gives
$$
 \delta a\le\int_0^1 J_{nm}(r)\,dr+2C\delta^2,
 \qquad a^2\le 8C\int_0^1 J_{nm}(r)\,dr                            \tag{4}
$$
by choosing $\delta=a/(4C)$ for $a>0$. The choice can depend on both scales because it has disappeared from the right side.

## 3. One budget for every scale at fixed retention

Now mask **all** readings at $r$ and write $Y=Y(r)$. Let
$$
 c_j=b^{-j} H(Y_{Q_j}\mid D,Y_{Q_j^c})-
       3\{H_{\rm bin}(r)+r H(N_e)\},
$$
with dummy outcome plus Lebesgue reference, $N_e$ standard four-dimensional Gaussian. Independent flags, the unused noise floor and the Gaussian capacity give $0\le c_j\le r C$. Stationarity and conditioning every child on all the others give $\Delta_j=c_j-c_{j-1}\ge0$. In the conditional entropy of $Q_m$, put $U$ first and condition every subsequent sibling cube also on the unread sites. The first term exceeds its fully conditioned version by exactly $b^nJ_{nm}(r)$. Subtracting the sibling terms as in OA104 (4) gives
$$
 b^{n-m}J_{nm}(r)\le\sum_{p=n+1}^m b^{p-m}\Delta_p.
$$
Extend the sum to $p=1$, maximize once per outer scale and sum the geometric series. At most $A(c_M-c_0)\le A r C$ is spent. Integrating (4) proves (1).

## 4. A fixed missing edge

For $m\ge n+3$, center $Q_{m-1}\setminus Q_{n+1}$ at **the tested base itself**. Integrate the gain in (1) with this annulus deleted from the full mask, summing only over the three tested orientations at that base, with no average over locations. The result is at most $a_{nm}(D)$. Indeed for any location $x\in Q_n$,
$$
 x+(Q_{m-1}\setminus Q_{n+1})\subset Q_m\setminus Q_n .
$$
The smaller deletion raises the entropy by no more since the initial full mask is identical. Stationarity identifies the smaller-deletion cost at every $x$. Average the upper over $Q_n$. This proves the fixed-base version, including the absolute change bound by the same chain rule.

## 5. What the estimate misses

For fixed $k\ge1$ the number of indices $m$ with $a_{m-k,m}(G)\ge\epsilon$ is at most $4AC^2 b^k/\epsilon^2$, uniformly in both periods. With $k=\max(1,\lceil\log_b m\rceil)$ such indices have bounded harmonic sum. The result persists for simultaneous subsequential scalar limits. Even at a fixed missing edge this controls a **deleted middle annulus while keeping the outer readings**. It cannot be summed as the cost of deleting all outer readings in CP103 (9). In particular a distant region can be redundant while the rest of the exterior is present. The same limitation affects exact log heat, and there is no implication for the [GA30](activation30.md) physical rate or the whole normalized complement after arbitrary waits.

The geometric comparison with the annular entropy calculation of Liu and van Luijk is recorded in OA104 §4. The proof here uses the independent disclosure derivative of [RT102 §3](tail102.md) with two separate probabilities and only finite classical laws.
