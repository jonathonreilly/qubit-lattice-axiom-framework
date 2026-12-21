# GR137. Four projected boxes at one period

21 December 2026 UTC. Working proof on [CR137 (3)–(4)](critic137.md), its pressure limits and the two-arc projected law of [NP137](project137.md). Same isotropic four-dimensional Wilson SU(2), probability Haar, face cost $\beta(1-\operatorname{ReTr}U_p/2)$, $0<\beta<\infty$. Use the full transfer with both spatial halves, all temporal integrations, gauge projection and the box's own Perron divisor. No physical seed or independent check.

## 1. Test and result

Fix even $n$, $8\mid M$, $8\le M\le n/32$. At the **same coupling and period** take spatial sides
$$
             (kn,bn,cn),\qquad
                       k,b,c\in\{1,32\},                              \tag{1}
$$
up to permutation. There are four such triples. On each put $J=P_0 R^{M/2}$ with $P_0$ the eight-flip projection. Use $P(x,y)=J(x,y)^2/Z_0$ with $Z_0=\operatorname{Tr}J^2$. Use the two **projected** marginals and the complete signed test $C_P=E_P[1\wedge\sum_i v_i]$ of NP137 §1. The order can differ between boxes. Include every link in the test. If on all four boxes
$$
                              C_P\le1/31,                            \tag{2}
$$
then, with $N=2^j n$, $j\ge0$, and the notation of CR137,
$$
 \|R_{L^3}(P_0-\Pi_\Omega)\|\le e^{-1/(4M)}\quad(L\ge n),\qquad
           a(N)\le C N^{-3} e^{-N/(8M)} .                            \tag{3}
$$
The proof of (3) only needs $\theta(M;B)\le1/4$ on (1). The ordinary pressure includes the charged levels. As in CR137 §4, [DB130 (3)](doubling130.md) on its phase, information and tail inputs gives physical rate at least $m/(8M)$ at each such cutoff. For $M/m\to A>0$ this gives $1/(8A)$ on the indicated centered common fixed-time Gram completion, including norm loss after arbitrary prior waits. Space goes first for each period at fixed cutoff. The rate excludes a second invariant there. The one-box route of CR137 requires a much smaller aspect but only one seed. The four estimates, interacting identification and totality in a larger reconstruction are open.

## 2. A bounded potential for the clipped loss

Let $a>0$ solve $e^a=1+2a$, so $a>5/4$, and take
$$
      B=(1-e^{-a})^{-1}=1+1/(2a)<7/5,\qquad b(z)=B(1-e^{-az}).
$$
Then $b(1)=1$, $0\le b\le B$ and $b(z)\le\sqrt z$ by maximizing $b(z)/\sqrt z$ at one. For $x=az$ and $r\ge0$ the tangent loss divided by $B$ satisfies
$$
 D=e^{-rx}-[1+(1-r)x]e^{-x}
    \le (r-1)^2/(1+r).                                              \tag{4}
$$
Indeed $D/(r-1)^2=x^2\int_0^1(1-s)e^{-x(1+(r-1)s)}ds$ by Taylor, with the continuous convention at one.

* For $r\le1/8$, $x\le7/2$, the integral with its prefactor is at most $1-(1+x)e^{-x}\le8/9$. For $r\le1/8$, $x\ge7/2$, use $D\le e^{-rx}$ and $\log(1+r)-2\log(1-r)\le r+2r/(1-r)\le7r/2$.
* For $r\ge1/8$, use $y^2e^{-y}\le4/e^2$ inside the integral. The ratio $(1+r)D/(r-1)^2$ is at most $4G(r)/e^2$, where
$$
 G(r)=(1+r)(r-1-\log r)/(r-1)^2
     =\int_0^1\frac{s(1+r)}{1+(r-1)s}\,ds .
$$
For $r\ge1$, $G\le1$ by $\log r\ge2(r-1)/(1+r)$. For $1/8\le r\le1$ the derivative integrates $s(1-2s)/(1+(r-1)s)^2$, nonpositive in sum by pairing $s$ and $1-s$. Thus $G\le G(1/8)<1.78<e^2/4$.

Use $z=H_{<i}/P_{<i}$ for the preceding likelihood of the product $H$ against $P$, $r=h_i/f_i$ for the link ratio. Its conditional mean is one. Thus the linear tangent term cancels, so (4) bounds the conditional drop of $b$ by $d v_i$, $d=2B$. Apply NP137 §2's weight $S(c)$ with this $d,B$ to the predictable clipped total $c$. Since $b\ge0$, the terminal weighted value is at most $b$. This yields
$$
         1-Z_0^{-1/2}\le1-\int\sqrt{PH}\le d C_P/(1-e^{-2}).
$$
Here the affinity upper uses the pointwise nonnegative operator kernel $J$ of norm one. The coefficient is below $3.24$ and $(1-3.24/31)^2>4/5$, proving the neutral seed on each box. These steps work unchanged on rectangles.

## 3. Interpolating the whole starting range

**Two-length slope estimate.** With the current two spectators fixed, let $4\le x\le N$ be integers. If $\theta(x;N)$ and $\theta(x;32N)$ are both at most $h\le10^{-5}$, then
$$
                              N\kappa(x)\le\sqrt h .                \tag{5}
$$
In CR137 (3)'s notation put $\alpha=N\kappa(x)$, $q=e^\alpha$, $X_i=e^{N\lambda_i(x)}$, $p_i=X_i/q$ and $U_k=z(x,kN)=\frac14\sum_i X_i^k$. The top is $X_1=q$. All $U_k$ for integer $1\le k\le32$ are at least one by positivity, and at most $q(1+h)$ by the two endpoint bounds and convexity. In particular $e^{32\alpha}/4\le q(1+h)$ so $\alpha<1/20$. As in CR137,
$$
   \sum_i p_i\le4(1+h),\qquad
   \sum_i p_i(1-p_i)\le8\alpha+4h
$$
using only $U_2\ge1$ at the second length. If $p_5\ge1/2$, the second sum is at least $(5-4(1+h))/2$, impossible. Thus for $i>4$ the $X_i$ are at most $0.53$ and their total is at most $17(\alpha+h)$. The part $V$ of $U_{31}$ beyond the first four is at most
$$
             0.53^{29}\,17^2(\alpha+h)^2/4
                          \le 0.001(\alpha^2+h^2).
$$
Now $U_{32}\le(1+h)U_{31}$ since $U_{31}\ge e^{x\kappa(31N)}\ge e^{x\kappa(32N)}$. No upper bound on the neutral excess at $31N$ has been assumed. For $X\ge0$, $X^{32}\ge1+(32/31)(X^{31}-1)$, with excess at least $16\alpha^2$ for $X=q$ by integrating $32e^{31v}(e^v-1)$ from zero to $\alpha$. Sum on the first four slots, padding with zeros if needed, to get
$$
 1+\tfrac{32}{31}(U_{31}-1-V)+4\alpha^2
      \le U_{32}\le(1+h)U_{31}.
$$
Using $1\le U_{31}\le1.07$ gives (5).

Take $t=8M\le n/4$ and $h=4^{-8}$. On (1), $\theta(t)\le h$ by powering on the same boxes. At time $2t$ use (5) with input $h^2$, obtaining $n\kappa(2t)\le h$ for each pair of endpoint spectators. Write $p(B)$ for the ordinary log top per spatial vertex, $p_*=p((32n)^3)$. On an endpoint box of volume $V$ extend each short side to $32n$ in turn. Each change decreases $p$ by at most $\kappa(n)$ divided by the **current** volume. As $\kappa(n)\le\kappa(2t)$, this gives
$$
       0\le tV(p(B)-p_*)\le (t/n)h\sum_{i=0}^2 32^{-i}\le 8h/31 .
$$
The function $\log W_0(t;B)-t V p_*$, using the raw neutral partition sum, is separately convex in the three sides by the crossed positive expansion. The subtracted term is separately linear. Thus its maximum is bounded by the endpoint maximum $\log(1+h)+8h/31$. By monotonicity $p(B)\ge p_*$ throughout, so $\theta(t;B)\le2h$ on $[n,32n]^3$. This uses no input on intermediate lengths.

## 4. Enlargement with small constants

At $N=2^j n$, $t_j=2^j 8M$, let $\epsilon$ bound the excess at $t_j$ throughout $[N,32N]^3$. Set $x=2t_j$. Enlarge each side separately from $[N,32N]$ to $[N,64N]$ as in CR137 §4. Suppose the old bound at $x$ for the current spectators is $h\le2^{-22}$. Applying (5) at $x,2x$ gives $N\kappa(x)\le\sqrt h$ and $N\kappa(2x)\le h$. Thus $1\le z(x,y)\le1+F$ throughout the old interval, $F=(1+h)e^{h/2}-1\le1.51h$.

Use step $d=31N/2$, $z_i=z(x,N+id)$, $A_i=z_i-1$. For $j'=4,5$ the second differences through index $j'-2$ are at most $1.024(A_0-2A_1+A_2)$, since $e^{3d\kappa(x)}\le e^{93/4096}<1.024$. Summing the second differences gives
$$
 A_{j'}\le(1-j')A_0+j'A_1+
       1.024\binom{j'}2(A_0-2A_1+A_2)
 \le [1-j'+1.024 j'(j'-1)]F .
$$
The last inequality uses the signs of the three coefficients, maximizing at $A_0=A_2=F$, $A_1=0$. The point $64N$ has grid index $4+2/31$. Convex interpolation gives $z(x,64N)-1\le10F$, hence the same throughout the extension. Thus one side costs at most $16h$.

Start each step with $h=\epsilon^2$. Over three sides the recurrence is $\epsilon_{j+1}=16^3\epsilon_j^2$ with $\epsilon_0=2\cdot4^{-8}=2^{-15}$. The largest input for any one side is $16^2\epsilon_0^2=2^{-22}$ as required. Thus $\epsilon_j=16^{-3}8^{-2^j}$. For $N\le L<2N$ take the $t_j$-th root, using $\log8>2$. For the pressure, raise the neutral bound to time $N$, then apply the slope bound with $x=N$ to get $N\kappa(N)\le\epsilon_j^{N/(2t_j)}\le e^{-N/(8M)}$ for spectators in $[N,2N]$. The telescoping in CR137 §4 proves (3).

A neutral binary level of physical energy tending to zero violates the seed at bounded $M/m$. The zero-deleted massless parity control of CR137 has a retained excitation of weight at least $e^{-4\pi M/n}>1/4$ already on the smallest cube. Seven nontrivial character directions in the regular sign representation alone can pass. These are controls on the implications. [Rational checks](grid137.py) verify the constants, interpolation weights, and box count. The source search and projection conventions are as in CR137 and NP137.
