# RT139. A longer time in G4 and a sign exclusion at the finite calibration

21 December 2026 UTC. Working argument using [G4 §§1,4](four138.md), [G6 §§1,2,4](grid138.md), [NF138](match138.md), [AP138](application138.md) and [FD138](lifts138.md). Same-family exploration, independent verification open. Use isotropic pure Wilson SU(2) in four dimensions, probability Haar, plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$ at finite positive $\beta$, both spatial half weights, all time links, gauge projection and the true Perron divisor of each spatial box. No empirical running.

## 1. Rate from four finite estimates

Use even $n$, $8\mid M$, $8\le M\le n/32$, and the four sorted spatial triples from $\{n,4n\}$. Take $P_0$ to average the eight flat signs and write $\theta(t)=\operatorname{Tr}P_0 R^t-1$ on each box. Suppose at the same coupling
$$
                   \theta(M)\le z_*\quad\text{on all four},
           \qquad 0<z_*\le251/1000.                                      \tag{1}
$$
Set $K=21/2$, $s_0=\lfloor5n/8\rfloor$. For every cube of side $l\ge n$,
$$
 \boxed{\quad \|R_{l^3}(P_0-\Pi_\Omega)\|\le e^{-\gamma},\qquad
 \gamma=\frac{\log(1/z_*)}{M}-\frac{3\log(1.01K)}{s_0}
                   >\frac{41}{40M}.\quad}                               \tag{2}
$$
Here $\Pi_\Omega$ is the Perron projection. Keep the pressure and trace estimates of G4 §4 as well. For $z_*=1/4$ the coefficient $M\gamma$ tends to $\log4$ as $n/M\to\infty$. There is still a loss at fixed aspect.

The first use of G4 will give a rough bound on the crossed top, even at intermediate rectangles. To improve the rate we run a second induction at times $s_j=2^js_0$ and double to $x=2s_j$, which can exceed $N=2^jn$. When that happens, first extend at time $N$ on the same rectangles. This controls the omitted weights at time $x$ through their third powers.

## 2. Initialization and the intermediate rectangles

With two spectator sides fixed use the [crossed formula](critic137.md) in G6 §2,
$$
 z(y,a)=e^{y\kappa(a)}(1+\theta(y;a))
       =\tfrac14\sum_i e^{a\lambda_i(y)},\qquad
 \lambda_1(y)=\kappa(y)\ge\lambda_2(y)\ge\cdots .
$$
Here $a$ is the varying spatial length, $y$ is time and $\kappa$ is the nonnegative nonincreasing ordinary log top after subtracting its linear asymptote. Each term has weight $1/4$, including repetitions. The elementary powering used below is $\theta(v)\le\theta(u)^{v/u}$ for integer $v\ge u$, by summing powers on the fixed neutral complement.

For integer $8M\le u\le n/4$ put $d=z_*^{u/M}$. On endpoint boxes $\theta(u)\le d$. Use G4 (1) at $2u\le n/2$ with input $d^2$ to obtain $n\kappa(n)\le n\kappa(4u)\le(5/2)d^2$ for endpoint spectators. As in G4 §4, the log top cost of moving to the largest cube is at most
$(1+1/4+1/16)(5/2)d^2/4$.
Indeed each short side enlarged costs at most $u\kappa(n)$ divided by the volume growth from the preceding enlargements. Subtract the largest cube's ordinary log top per site times spacetime volume from the raw projected log partition. This is separately convex by the crossed formula, and the ordinary log top per site is decreasing in each side. Thus throughout $[n,4n]^3$ the excess at $u$ is at most
$$
    (1+d)\exp\{(1+1/4+1/16)(5/2)d^2/4\}-1\le1.01d .
$$

At $u=8M$ this gives $1.01 z_*^8<17^{-3}e^{-5/2}$. Hence the rest of G4 §4 goes through unchanged. In particular fix an order of extending the three sides at each $j$ from $[N,4N]$ to $[N,8N]$. Just before extending side number $r+1$, $r=0,1,2$, take the previous $r$ sides anywhere in $[N,8N]$ and the other spectators in $[N,4N]$. The original induction has endpoint bounds at $16M\,2^j$ with input at most $10^{-7}$ for **these** spectators. G4 (1) at that step gives
$$
    N\kappa(v)\le (5/2)10^{-7}\quad\text{for every }v\ge32M\,2^j .       \tag{3}
$$
The same order will be used in all extensions below.

At $u=\lfloor n/4\rfloor$ power to $s_0$ using $s_0/u\le3$. This starts the second induction
$$
    \theta(s_j)\le b_j\quad\text{on }[N,4N]^3,\qquad
    b_0=1.01^3 z_*^{s_0/M}<1.1\cdot10^{-12},\qquad b_{j+1}=K^3 b_j^2 .   \tag{4}
$$
In particular $b_j$ decreases.

## 3. Third and fourth moments of the same crossed list

At stage $r$ use $y=x$ or $N$. In both cases $32M\,2^j\le y\le5N/4$. Assume the two endpoint bounds $\theta(y;N),\theta(y;4N)\le\eta\le10^{-16}$. Write
$$
 v_i=e^{N\lambda_i(y)},\quad q=v_1,\quad U_k=z(y,kN)=\tfrac14\sum_i v_i^k,\quad
 L=\sum_{i>4}v_i,\quad A=U_4-1,\quad B=U_3-1 .
$$
Pad the list by zeros if necessary. By (3), $1\le q\le1.000001$, and using (3) also at $N$ gives $U_1\le1.000002$. All $U_k\ge1$. For $p_i=v_i/q$,
$$
 \sum p_i\le4(1.000002),\qquad
 \sum p_i(1-p_i)\le4(1.000002-q^{-2})<1.7\cdot10^{-5}.
$$
If $p_5\ge1/2$ the last sum is at least $(5-4(1.000002))/2$. Hence $L\le2q\sum p_i(1-p_i)<4\cdot10^{-5}$.

Define
$$
 D(v)=v^4-4v^3/3+1/3=(v-1)^2(3v^2+2v+1)/3,\qquad H=\sum_{i\le4}D(v_i).
$$
Monotonicity of $\kappa$ gives $A\le B+\eta(1+B)$. Charging the omitted third moment gives
$$
 0\le H\le4(A-4B/3)+4L^3/3\le4\eta+4L^3/3 .                         \tag{5}
$$
On $[0,1.000001]$ one has $(v^4-1)^2\le8.1D(v)$. The continuous ratio is $3(1+v+v^2+v^3)^2/(1+2v+3v^2)$, increasing since the derivative after removing positive factors has numerator $12v^2+16v^3+12v^4$. Apply $v^8-1=2(v^4-1)+(v^4-1)^2$ on the first four terms. Then
$$
 U_8-1\le 2A+8.1(A-4B/3+L^3/3)+L^8/4
            \le10.1\eta+2.7L^3+L^8/4,
$$
since $10.1(1+\eta)<10.8$. Thus **if** $L^3\le.09\eta$, then $U_8-1\le K\eta$. Also (5) gives $B\le(\eta+L^3/3)/(1/3-\eta)\le3.1\eta$, so $A\le4.2\eta$. Convex interpolation of $z$ between $4N$ and $8N$ gives $\theta(y;a)\le K\eta$ there. When the input holds throughout $[N,4N]$, this extends it to $[N,8N]$ with factor $K$.

## 4. Controlling the omitted third moment

For $y\le N$ one has $U_1\le q(1+\eta)$. Since $D(q)\ge2(q-1)^2$ and $D(v)\ge(v-1)^2/3$,
$$
 L\le3(q-1)+\sum_{i=2}^4(1-v_i)+4q\eta
     \le(3/\sqrt2+3)\sqrt H+4q\eta\le11\sqrt\eta .
$$
The last step uses (5), absorbing at most $6L^{3/2}$ by $L<4\cdot10^{-5}$. Thus $L^3\le.09\eta$ and (5) now gives $q-1\le1.42\sqrt\eta$.

At time $x$ start with $b^2$ by powering (4), where $b=b_j$. At stage $r$ use $h=K^r b^2$. For $x\le N$ the previous paragraph with $\eta=h$ suffices. Otherwise first extend at time $N$ on the same three stages from $b^{N/s_j}\le b^{8/5}$, since $s_j\le5N/8$. For that auxiliary extension the input at stage $r$ is at most $w^2$ with $w=K^{r/2}b^{4/5}<10^{-8}$. Thus for exactly the spectators required at stage $r$,
$$
                      e^{N\kappa(N)}-1\le1.42w .
$$
Now return to $y=x$, $\eta=h$. We have $U_1\le(1+h)(1+1.42w)^{5/4}\le1+1.8w$. By (5),
$$
 L\le4(U_1-1)+2\sqrt{3H}
    \le7.2w+7\sqrt h+4L^{3/2}\le7.7w ,
 \qquad L^3\le7.7^3 K b^{2/5}h<.09h .
$$
Here $\sqrt h/w=b^{1/5}<.005$ and $L<4\cdot10^{-5}$. All inputs in both extensions are below $10^{-16}$. Section 3 gives a cost of $K$ per side. Restrict $[N,8N]^3$ to $[2N,8N]^3$ to obtain (4) at $j+1$.

For $N\le l<2N$ bound the centered neutral norm by $b_j^{1/s_j}$ and use $b_j=K^{-3}(K^3b_0)^{2^j}$. This proves (2), including its last inequality since $s_0\ge20M$. The terminal time cannot be increased arbitrarily in this argument. The control of $L^3/h$ uses $3(4/5)>2$.

## 5. Strict failure of both projected scores at short physical time

Use the first finite crossing [CQ111 (5)](calibrate111.md) at ordinary side $m^{12}$, dyadic $m\to\infty$, with the motion $\delta/2$ and growth inputs of AP138. Take $M/m\to A_*>0$ and $n/m\to D_*<\infty$ with the integer and aspect constraints above. At each of the four spatial shapes use its own [FR138](finite138.md) finite records, independently averaging the eight signs on each arc before multiplication. Put $B_G=\sqrt G$ entrywise for their joint probability, $C=B_G^* B_G$, $p=\|C\|$, $D_G=\det(I-5C/4)$ and use the two scores $S_2=\operatorname{Tr}C^2$, $A_3=6e_3(C)$ of FD138, where $e_3$ is the third elementary symmetric function of the eigenvalues.

If (1) holds on a subsequence, the original G4 trace and pressure estimates still give all the comparisons of AP138 §1. Take space first at each cutoff as in NF138. The improved contraction (2) passes to the strictly buffered, bounded-raw-second-norm common refinement by NF138 §§2–3, including after any prior wait. In the comparison with the ordinary $m^{12}$ box one can keep the original slower comparison rate. Thus the centered edge $g$ there satisfies
$$
 \frac{\log(1/z_*)}{A_*}-\frac{24\log(1.01K)}{5D_*}
     \le g\le g_{\max}=-\tfrac14\log\frac{1-\sqrt{1-2\delta}}2 .        \tag{6}
$$
The upper uses only the nonzero bounded motion in AP138 (2). No equality of the two calibrations in [MP112](match112.md) is required.

In particular, for $A_*\le41/(40g_{\max})$, eventually some box has $\theta(M)>251/1000$. Otherwise (6) along a passing subsequence contradicts the strict constant in (2). On that box FD138 (2) gives $p\le P+o(1)$, $P=1000/1251$. This applies to the whole law including arbitrarily rare records. Since $\operatorname{Tr} C=1$, it follows that
$$
 \boxed{\begin{split}
 \liminf_m\max_{\rm four} D_G
 &\ge(1-5P/4)(1-5(1-P)/4)>1/2000,\\
 \limsup_m\min_{\rm four}(S_2+5A_3/13)
 &\le P^2+(1-P)^2<.6793 .
 \end{split}}                                                         \tag{7}
$$
Indeed for a cap $P'\in[1/2,4/5)$ on the largest eigenvalue the product is minimized at $(P',1-P')$. Transfer mass from a smaller entry to a larger one until it empties or the cap is reached, using concavity of $\log(1-5u/4)$. The score upper follows from FD138 §2 separately below $1/2$ and between $1/2$ and $P'$. Use $P'=P+o(1)$ from above.

A single neutral level of vanishing physical energy gives the determinant and score formulas on its box with $P=1/2$, hence determinant at least $9/64-o(1)$ regardless of overlap. The zero-deleted massless parity control of [GR137](grid137.md) has excess at least $e^{-4\pi M/n}$ on the smallest cube, giving $P=(1+e^{-\pi/8})^{-1}$ whenever the same reconstruction estimate holds. A hidden charged level alone need not contribute. The exclusion concerns a sufficient test. The sign at larger fixed times, the interacting continuum identification and totality outside the indicated completion remain open.

[Exact arithmetic checks](rate139.py) cover the constants, the moment polynomial, the role of the omitted tail and both scores. The source searches of G6 and FD138 apply to the crossed Wilson expansion and determinant, respectively. This argument uses their formulas and G4's initial estimate, with no further published theorem as input.

### Combining with the exact crossing

One may replace $g_{\max}$ in this section, including the short-time exclusion, by $-\log(z_\xi)/4$ where $z_\xi$ is the small root of [CC139 §4](crossing139.md) with $d=(2-\epsilon)\delta$. Indeed the extended seed (1) gives the very same G4 trace, pressure and cylinder estimates used there, including for rotated columns. This additional substitution uses CQ111's precise supremum, gate and smoothing. It is unnecessary for (7) with the displayed $g_{\max}$. By (1) the limiting bound $\limsup \max\theta(M)\le1/4$ already suffices, also when obtained through [LS139 (1)](localsigns139.md).
