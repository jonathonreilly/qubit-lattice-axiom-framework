# WI243. A lower bound in the full stationary Wilson inverse

28 December 2026 UTC. Section 5 strengthens the first estimate to $2\beta J\ge1+c\beta^{-2/3}$ on the whole slow band.

Use [PB241 §§1–3,7](pin241.md) and [GI242 §1](inverse242.md) on the supplied isotropic Wilson SU(2) model, with the two free Perron ends, the actual divisor $\lambda^N$, the logarithmic schedule and one centered real invariant eigenunit with $0<E\le1/m$. We claim an absolute $c>0$ eventually gives
$$
                 2\beta J \ge 1+c\beta^{-5/6}.
$$
The proof concerns the full round-link gradient metric, including all horizontal and vertical directions. The old estimate on $q$ is unnecessary.

## 1. What near equality costs

Set $D=\beta/C_r$, $\delta=\beta^{-1}+(2\beta J-1)_+$, and suppose $\delta\le c_0 h/\beta$ with $h=\lfloor c_1\beta^{1/6}\rfloor$, where $c_0,c_1>0$ will be absolute small constants. All implicit constants below are absolute and independent of $h$. Write $p=\partial_W u$, $M=\partial_W^2 u$, $U=\sum_i u((X_i+X_{i+1})/2)$ as in GI242. Set $d_0(X)=E[\Pi_Xp\mid X]$. By PB241 (3) and GI242's exact energy formula,
$$
 SD(1-O(\delta))\le V/J\le \mathcal D(U)
 = S(E|\Pi_Xp|^2+\|d_0\|^2)/2+(N/2)E|\Pi_Xp|^2
 \le (S+N/2)D.
$$
Here $\mathcal D$ uses all row weights $W_i$. The last bound uses PB241 (4)–(5), which give $E|p|^2+(8\beta)^{-1}E\|M\|_{\rm HS}^2\le D$. Thus
$$
 \|d_0\|^2=D(1+O(\delta)),\quad E|p-d_0(X)|^2\lesssim\delta D,\quad
 E\|M\|_{\rm HS}^2\lesssim\beta\delta D,\quad
 \mathcal D(U-J^{-1}A^{-1}H)\lesssim S\delta D.                 \tag{1}
$$
The last assertion uses $\langle H,U\rangle=V$. By symmetry $Y$ may replace $X$ in the second assertion.

Here is a useful weighted temporal defect bound. For any component or vector $a(X)$ and any link $l$,
$$
 E[(1-X_l\cdot Y_l)|a(X)|^2]
 \le (2/\beta)E|a|^2+E|a(X)-a(Y)|^2.                            \tag{2}
$$
Indeed the same left side with $a(X)\cdot a(Y)$ instead of $|a(X)|^2$ is at most the first term on the right. The kernel
$[2/\beta-|x-y|^2/2]\exp(-\beta |x-y|^2/2)$ on the unit sphere is positive semidefinite, by differentiating $\beta^2\exp(-\beta|x-y|^2/2)$ in ambient dimension four and observing its Fourier multiplier has nonnegative derivative. Multiply with the remaining positive semidefinite temporal factors and restore the same spatial and Perron factors at both ends. Use stationarity and Cauchy for $E[a(X)\cdot a(Y)]$. Reversibility gives (2) on adding half the weighted squared difference.

Orient disjoint stars outwards at the selected parity, as in GI242. Project $d_0$ onto the orthogonal complement of the three star rotations at each selected center to get $d$. Namely subtract the mean of the six left imaginary components on each star. This projection preserves equivariance under the full common spatial gauge group. It costs $E|d-d_0|^2\lesssim\delta D$. Indeed $p$ is orthogonal to common rotations at $X+Y$, hence $\sum_l\operatorname{Im}(p_l(\bar X_l+\bar Y_l))=0$ at each star. Apply (2) to $d_0$ componentwise using (1), and replace $d_0$ by $p$ with the error from (1). It follows that $d$ still obeys the first two assertions of (1).

Let $w_i=i(N-i)$ including zero at the ends. By (1) the field $(w_i d(X_i)/W_i)_i$ is within squared weighted distance $O(S\delta D)$ of $\nabla U$ by the half-derivative formula and $N/S=O(\delta)$. Thus every smooth $F$ orthogonal to $H$ satisfies
$$
 \left|E\sum_i w_i d(X_i)\cdot\nabla_i F\right|^2
                        \lesssim S\delta D\,\mathcal D(F).        \tag{3}
$$

For a window $[j,k]$, $k=j+h$, define on each star $A_{il}=d_l(X_i)\bar X_{il}$. Define $\widehat A$ by taking $\operatorname{Im}(p_l(X_{j-1},X_j)\bar X_{jl})$ and subtracting the six-link average. Its dependence on the preceding bond is deliberate. In all estimates of such arrays, sum over stars and the six links where applicable before taking the expectation. Then
$$
 E|\widehat A-A_j|^2\lesssim\delta D,\qquad
 E\|\nabla\widehat A\|_{\rm HS}^2\lesssim\beta\delta D .          \tag{4}
$$
The first inequality uses (1) and the second uses its Hessian bound, including the derivative on the factor $\bar X_{jl}$.

## 2. A centered test with two geometric endpoints

Take every sliding window in the middle third. Work in raw outgoing link frames and suppress the star. Put
$$
 \kappa_i Q_i=\sum_l X_{i+1,l}\bar X_{il},\quad |Q_i|=1,\quad
 B_j=1,\quad B_{i+1}=Q_iB_i,\quad
 t_{il}=\bar B_{i+1}X_{i+1,l}\bar X_{il}B_i,\quad
 U_l=\bar B_k X_{kl}\bar X_{jl}=t_{k-1,l}\cdots t_{jl}.
$$
Only use these formulas on the support of a cutoff $\chi=\zeta^2$, with $\zeta$ a smooth function of $b/\eta$, $b=\sum_{i=j}^{k-1}(6-\kappa_i)$, $\eta=h^{-4}$. Use $0\le\zeta\le1$, one through $1/2$ and zero from $1$ on. The tests extend by zero. On the support,
$$
 \sum_{i,l}|t_{il}-1|^2=2b,\qquad |U_l-1|\lesssim\sqrt{h\eta}.
$$
Use the imaginary vectors
$$
 Y_*=\operatorname{Im}B_k,\qquad
 \xi=-\tfrac13\sum_l \widehat A_l\times \operatorname{Im}U_l,\qquad
 F_j=\sum_{\rm stars}\chi\,\xi\cdot Y_*,\qquad
 Z_j=E\sum_{\rm stars}\chi|\xi|^2.
$$
Condition on the full representative path of [EP242 §1](endpoint242.md) and the raw past through $j$. Then $\chi,\xi$ are fixed. Indeed under changes at the chosen centers the raw $B_i$ transforms by a left spin at time $i$ and inverse right spin at time $j$. The past fixes the latter spin and $\widehat A$. Each $Y_*$ is EP242's product in the frame conjugated by that fixed spin. The $Y_*$ are independent across stars, centered, and on each retained star
$$
 E[|Y_*|^2\mid\text{conditioning}]\le2(1-\prod_i z_i)\lesssim h/\beta, \tag{5}
$$
where $z_i$ are the mean real parts in EP242 and $\kappa_i\ge5$. Consequently $F_j\perp H$.

For use below put $T_i=\sum_l |A_{il}|^2$, $\widehat T=\sum_l|\widehat A_l|^2$ and $b_i^0=\sum_l(1-X_{il}\cdot X_{i+1,l})\ge6-\kappa_i$. For any $a$ in the window, with a sum over stars,
$$
 E\sum b_i^0(T_a+\widehat T)\lesssim h\delta D,\qquad
 E\sum b_i^0(T_i+T_{i+1})\lesssim\delta D .                      \tag{6}
$$
For the second use (2) on the components of $d$ at this star, with either orientation of time. For the first replace $d(X_a)$ by $d(X_i)$ in a squared norm using the boundedness of $b_i^0$. The cost follows from $E|d(X_a)-d(X_i)|^2\lesssim h\delta D$ by (1) and $1-t^n\le n(1-t)$ on the spectrum of the reversible chain. For $\widehat T$ also use (4). To discard the cut part use $1-\chi\lesssim\sum_i\min(1,b_i^0/\eta)$. In each term replace $\widehat A$ by $A_i$ before paying $1/\eta$. Indeed $E|A_i-\widehat A|^2\lesssim h\delta D$ by (4) and the lag inequality applied to $A$ itself, whose one-step squared difference is $O(\delta D)$ by (1) and the second bound of (6). Thus $E\sum(1-\chi)\widehat T\lesssim (h^2\delta+h\delta/\eta) D$ with $h\delta/\eta\le c_0 c_1^6$.

### The endpoint vector has a forced size

For each neighbor $l$ and each of three orthonormal imaginary generators $e$, rotate that neighbor on row $i$ at speed $\alpha_i e$, with $\alpha_i=0$ through $j$, $(i-j)/h$ in the window and $1$ from $k$ on. Write $D_e$ for that derivative, with $l$ implicit, and $\mathfrak p$ for the path density. This preserves product Haar. Only the temporal bonds of the six links incident to that neighbor in the window contribute to the log derivative, and $-D_e^2\log\mathfrak p\le 6\beta/h$ pointwise. Hence
$$
 E[\widehat T(D_e\log\mathfrak p)^2]\le(6\beta/h)E\widehat T
$$
by integration by parts since $\widehat T$ depends only on the past.

Set $u_l=X_{jl}e\bar X_{jl}$, $L_l=\widehat A_l\times u_l$. On the support,
$$
 D_e\operatorname{Im} U_r=(1/6-1_{r=l})u_l+O(\sqrt{h\eta}),\qquad
 D_e\xi=L_l/3+O(\sqrt{h\eta\,\widehat T}).
$$
Indeed $D_eQ_i=-\Pi_{Q_i}(X_{i+1,l}e\bar X_{il})/(h\kappa_i)$ from the difference of the speeds. Conjugating the factors into the transported frames gives $\bar B_{i+1}(D_e Q_i) B_i=-u_l/(6h)+O(\sqrt{h\eta}/h)$ because $\bar B_i X_{il}\bar X_{jl}$ is within $O(\sqrt{h\eta})$ of one. Sum to differentiate $B_k$, then differentiate the endpoint $X_{kr}$. Use $\sum_r\widehat A_r=0$. Also $|D_e\zeta|\lesssim(h\eta)^{-1/2}$ since $|D_e\kappa_i|\lesssim\sqrt{6-\kappa_i}/h$ by the same relative speed and tangency.

Thus $E\sum\chi L_l\cdot D_e\xi\gtrsim D$ after summing stars, neighbors and generators because $\sum_{l,e}|L_l|^2=2\widehat T$, (4), (6) and small $c_0,c_1$. Integrate by parts onto $\chi\mathfrak p$ since $D_e L_l=0$. Cauchy and the preceding bounds give
$$
 D^2\lesssim Z_j D(\beta/h+1/(h\eta)),\qquad
                     Z_j\gtrsim h D/\beta .                       \tag{7}
$$

## 3. Pairing with the actual stationary score

Apply full integration by parts on the left of (3) with $F_j$. The row divergences, spatial actions and Perron terms are invariant at the chosen centers, so give zero. The remaining terms have a minus sign and are the temporal score of the field $d$. Contributions from outside the window vanish by conditional centering and independence of the increments in EP242. In particular the past bond used by $\widehat A$ causes no extra score. The conditional product formula [EP242 (3)](endpoint242.md), applied at each star, gives exactly
$$
 E\sum_i w_i d(X_i)\cdot\nabla_i F_j
   =-w_j E\sum_{\rm stars} \chi(\prod_i z_i)\,\xi\cdot M_j ,
$$
where $C_{il}=\bar B_i A_{il}B_i$ and
$$
 M_j=\sum_{i=j}^{k-1}\frac1{\kappa_i}\operatorname{Im}\sum_l
 \left[\frac{w_i}{w_j} C_{il}\bar t_{il}
     -\frac{w_{i+1}}{w_j}\bar t_{il} C_{i+1,l}\right].
$$
This follows also directly by inserting $d(X_i)=A_i X_i$ into GI242's quaternion expression for the linear coefficients. Both $M_j$ and $\xi$ depend only on the conditioning data. The centered scalar term gives no imaginary pairing.

We claim
$$
                 E\sum\chi |M_j-\xi|^2
               \lesssim (h^4\eta\delta+h^3/N^2)D .                 \tag{8}
$$
Here and below the outer sum is over stars. On the retained stars $\sum_l C_{il}=0$, so subtract 1 from each $\bar t_{il}$. Replacing $w_i/w_j,w_{i+1}/w_j$ by one and $1/\kappa_i$ by $1/6$ costs at most $O((h/N+\eta)^2 h^2\delta D)$ in squared norm by Cauchy and the second bound of (6), which is covered by (8) since $h\delta\le1$.

Replace every $C_{il}$ by $\widehat A_l$. For each $i$,
$$
 E\sum\chi\sum_l |C_{il}-\widehat A_l|^2\lesssim h^3\delta D .
$$
Indeed $E|A_i-\widehat A|^2\lesssim h\delta D$ by (4) and the lag inequality of (6) applied to $A$ itself, whose one-step loss is $O(\delta D)$ by (1) and the second bound of (6). The twist costs at most a constant times $E\sum\chi |B_i-1|^2 T_i$. Use $|Q_a-1|^2\lesssim b_a^0$ and $|B_i-1|^2\lesssim h\sum_{a=j}^{k-1} b_a^0$ with (6). By Cauchy with $\sum_{i,l}|t_{il}-1|^2\le2\eta$, replacing the fields thus costs $O(h^4\eta\delta D)$.

The remaining commutator equals $-\tfrac13\sum_l\widehat A_l\times\sum_i\operatorname{Im}t_{il}$. Replacing each sum by $\operatorname{Im}U_l$ incurs an error of absolute size at most $O(h b\sqrt{\widehat T})$ by telescoping the products of units and bounding all second-order errors by $(\sum_{i,l}|t_{il}-1|)^2$. Its squared norm is at most $O(h^2\eta E\sum b\widehat T)=O(h^4\eta\delta D)$ by (6). This proves (8).

Since $h^4\eta\delta\le c_0 h/\beta$ and $h^3/N^2=o(h/\beta)$, take $c_0$ sufficiently small. Equations (5), (7), (8) and Cauchy give a common sign and size
$$
        -E\sum_i w_i d(X_i)\cdot\nabla_i F_j\gtrsim N^2 Z_j.       \tag{9}
$$

## 4. Full derivatives and sliding windows

Let $F=\sum_j F_j$. We claim
$$
                       \mathcal D(F)\lesssim N^2\sum_j Z_j .       \tag{10}
$$
Use $W_i\le N^2$ and first bound ordinary squared gradients for each window, splitting at the differentiated factor.

* Differentiating $Y_*$ or $U_l$ on its endpoint rows costs $O(Z_j+hD/\beta)$ for the full star sum. Indeed their local derivatives are bounded absolutely by $\kappa_i\ge5$ and the product rule for unit factors. Only the $U_l$ terms require (5) with the coefficient $\widehat T$.
* The same two factors differentiated at an interior row cost $O(\eta (Z_j+hD/\beta))$ summed over interior rows. At row $i$ only $Q_i Q_{i-1}$ is differentiated. Its squared differential is $O((6-\kappa_i)+(6-\kappa_{i-1}))$. To see this, replace the adjacent stars by $Q_i X_i$ and $\bar Q_{i-1} X_i$, respectively, leaving the current star unchanged. The sum of squared displacements is twice the stated defect. At the replacement, a variation $\dot X_{il}$ contributes $-Q_i\dot X_{il}\bar X_{il}/6$ and $\dot X_{il}\bar X_{il} Q_{i-1}/6$ on the two factors, canceling exactly. The differentials are uniformly Lipschitz near these aligned triples. Sum over $i$ and use (5). In both bullets star derivatives are disjoint when holding $\widehat A$ fixed.
* Differentiating the cutoff costs $O(h Z_j/(\beta\eta))$. Indeed $\sum_i|\nabla_i b|^2\lesssim b$ because at each end the tangent derivative of each $\kappa_i$ is bounded by a constant times $\sqrt{6-\kappa_i}$ by the same alignment comparison. Thus $\sum_i|\nabla_i\chi|^2\lesssim \chi/\eta$. Use (5).
* The derivative of $\widehat A$ is supported at $j-1,j$ and need not be local in space. Condition as in (5). All its coefficients except $Y_*$ are fixed and the cross terms between stars vanish by conditional independence and centering. The expected cost is at most
$$
 K (h/\beta) h\eta\, E\|\nabla\widehat A\|_{\rm HS}^2
             \lesssim (h/\beta) h\eta\beta\delta D
$$
by (4) and the bound on $U_l-1$.

When adding the windows each row occurs at most three times as an endpoint or preceding row, and at most $h+1$ times for the interior and cutoff terms. Apply Cauchy with these multiplicities, using (7), $h\eta\lesssim1$, $h^2/(\beta\eta)\lesssim1$ and $h\eta\beta\delta\lesssim1$. This proves (10).

Finally insert (9) and (10) into (3) to obtain $N^2\sum_j Z_j\lesssim S\delta D$. There are order $N$ windows, so (7) gives $\delta\gtrsim h/\beta$, contradicting the assumption for sufficiently small $c_0$. All constants in (7)–(10) can be chosen uniformly for small $c_0,c_1$. This proves the claim.

## 5. A longer window in the full inverse

We now get, for an absolute $c>0$ and all sufficiently large parameters,
$$
                  \boxed{2\beta J\ge 1+c\beta^{-2/3}.}             \tag{11}
$$
The same bound holds on **all real unit combinations** in $0<E\le 1/m$. Keep the logarithmic schedule. In §§1–4 take
$$
 D=2\beta\int\sinh E\,d\|f_E\|^2,\qquad
 h=\lfloor\beta^{1/3}\rfloor,\qquad
 \tau^2=h/\beta,\qquad \eta=64h/\beta.
$$
Assume $\delta\le c_0 h/\beta$ for a small absolute $c_0\le1$. Section 1 is unchanged. Indeed the orthogonal spectral components in PB241 (3) add, giving $V\ge SD(1-O(1/\beta))/(2\beta)$, and its (4)–(5) give the same bound by $D$ for the common midpoint test. All uses of orthogonality to $H$ below require only its invariance under the chosen row rotations. Here are the changes needed in §§2–4.

### Keep the conditional law and pay for cutting a rare window

Let $\mathcal B=\{b\ge\eta/2\}$ for **one star at a time**. Then
$$
                   E\sum_{\rm stars}1_{\mathcal B}\widehat T
                 \lesssim (h\delta+e^{-h})D.                       \tag{12}
$$
For $a_i=\sqrt{T_i}$ on this star, $a_j^2\le 2a_j a_k+(a_j-a_k)^2$. The difference costs $O(h\delta D)$ after summing by (6)'s lag argument. Replacing $\widehat A$ by $A_j$ in the upper costs $O(\delta D)$ and a constant factor. For the product use
$$
 E[a_j a_k\,e^{\beta b/2}]
 \le E[a_j a_k\,e^{(\beta/2)\sum_i b_i^0}]
 \le 2^{12h} E[a_j^2].
$$
The modified one-step kernel has the same spatial factors and original Perron divisor, with the temporal Gaussian parameter halved on just six links. In positive semidefinite order it is between zero and $2^{12}$ times the original. The ambient four-dimensional Gaussian Fourier multipliers have ratio $4\exp(-|\omega|^2/(2\beta))\le4$ per changed link. Take products before restricting to unit spheres and multiplying by the one-end factors. This gives the **norm** bound $2^{12}$ and hence the displayed power bound without requiring commutation. The first inequality used nonnegative ends. The cutoff pays $e^{-\beta\eta/4}=e^{-16h}$, proving (12).

### Clip the test but retain a linear pairing

Replace $\xi$ only in the definition of $F_j$ by
$$
 P=\xi\big(1+|\xi|^2/(\tau^2\widehat T)\big)^{-1/2},
 \qquad Z_j=E\sum\chi\,\xi\cdot P .
$$
Use zero if $\widehat T=0$. Thus $|P|^2\le\min(\tau^2\widehat T,\xi\cdot P)$. This is a local notation for a vector, unrelated to the transfer. At fixed $\widehat A$ the Jacobian in $\xi$ is positive semidefinite, of norm at most one and bounded below by $2^{-3/2}I$ if $|\xi|\le\tau\sqrt{\widehat T}$. At fixed $\xi$ differentiation in the clipping radius has norm at most one. The resulting map in $\widehat A$ has derivative bounded by $C\sqrt{h\eta}+\tau$ since $\xi$ is linear with coefficient of size $O(\sqrt{h\eta})$. These Lipschitz estimates extend across zero, for example by replacing $\widehat T$ in the denominator by $\widehat T+\epsilon^2$ and taking the weak gradient limit at each fixed finite lattice. The vanishing function on $\widehat T=0$ has zero weak derivatives almost everywhere on that set. All pairings follow by smooth approximation or integration of Lipschitz tests in (3).

We still have (7) with this $Z_j$. If $Z_j\ge c_2 \tau^2 D$ there is nothing to prove. Otherwise the $\chi\widehat T$ mass of the region $|\xi|>\tau\sqrt{\widehat T}$ is at most $\sqrt2 c_2 D$, by the definition of $Z_j$. By (4) and (12) the remaining mass is bounded below by $cD$ for $c_2$ small. The neighbor rotation in §2 fixes the radius, so $D_eP=(\partial_\xi P)D_e\xi$. The main term $L_l\cdot(\partial_\xi P)L_l/3$ is nonnegative everywhere and controls $|L_l|^2$ on that remaining mass. The total error is $O(\sqrt{h\eta}D)=o(D)$. Thus integrating against the same $L_l$ proves (7) as before, using $|P|^2\le\xi\cdot P$ and $1/\eta\le\beta$.

### Bound the two errors on the same windows

Write $U_{il}=\bar B_i X_{il}\bar X_{jl}$. For every $j\le i\le k$,
$$
 E\sum_{\rm stars}\chi\sum_l\big(
     |C_{il}-\widehat A_l|^2+\widehat T |U_{il}-1|^2\big)
       \lesssim h\delta D .                                       \tag{13}
$$
Indeed $E|A_i-\widehat A|^2\lesssim h\delta D$ by (4), (6) and the lag estimate. For the conjugation error use $|B_i-1|^2 T_i$. Conditional on representatives and the past, $T_i$ is fixed and $E[|B_i-1|^2\mid\cdot]\lesssim h/\beta$ on retained stars by (5) for the prefix. This also handles the left factor $\bar B_i$ of $U_{il}$ paired with $\widehat T$. For the remaining raw difference replace $\widehat T$ by $2T_j$ plus the squared error from (4) with factor two. Use
$$
 |X_{il}-X_{jl}|^2 T_j\le
 2|X_{il}a_i-X_{jl}a_j|^2+2|a_i-a_j|^2 .
$$
Both row functions on the right have one-step squared loss $O(\delta D)$ after summing by (1) and (6). The reversible lag bound proves (13). In particular no supremum over the side appears.

The improved (8) is
$$
       E\sum\chi|M_j-\xi|^2\lesssim(h^2\eta\delta+h^3/N^2)D.         \tag{14}
$$
Keep the coefficient estimate in §3. Use (13) for the field replacements, multiplying their total squared cost by $O(\eta)$ by Cauchy. For the product error telescope exactly in each link,
$$
 U_{kl}-1-\sum_i(t_{il}-1)=\sum_i(t_{il}-1)(U_{il}-1).
$$
Use Cauchy, $\sum|t_{il}-1|^2\le2\eta$ and the second part of (13) to get the same cost. Since $h^2\eta\delta\le64 c_0 h/\beta$, choose $c_0$ small. In the exact pairing of §3 use $P\cdot M_j$ in place of $\xi\cdot M_j$. The leading term $\xi\cdot P$ is nonnegative and $|P|^2\le\xi\cdot P$, so (14) and (7) prove (9) with the new $Z_j$.

In §4 the endpoint and interior bounds hold unchanged by the clip derivative, $|P|^2\le\xi\cdot P$ and (5). The derivative of $\widehat A$ now costs at most $C(h/\beta)(h\eta+\tau^2)\beta\delta D$ using the conditional centering across stars as before. This is $O(Z_j)$ because $h\eta\beta\delta\le 64c_0$. For the cutoff derivative use **both** the clip and (12). Before the overlap count its cost is at most
$$
             C\,\frac h{\beta\eta}\,\tau^2 (h\delta+e^{-h})D.
$$
Indeed $\nabla\chi$ is supported on $\mathcal B$, and (5) and $|P|^2\le\tau^2\widehat T$ apply there when the derivative is nonzero. Multiplying by $h+1$ for the sliding windows gives $O(Z_j)$ since $h^2(h\delta+e^{-h})/(\beta\eta)$ stays bounded. The interior price $O(h\eta)$ stays bounded as well. Thus (10) holds and (3) again forces $\delta\gtrsim h/\beta$. All lower constants can be fixed before choosing $c_0$, giving (11).

## 6. What the improvement buys

On a single eigenunit with $\beta q/C_r\le1+O(1/\beta)$, [PB241 (9)](pin241.md) and [GI242 §1](inverse242.md) now give
$$
        \langle R,A^{-1}R\rangle/V\ge c'\beta^{-5/3}.
$$
Indeed the one-row part divided by $V$ is at most $q V(1+O(\beta^{-2}))/S$, and $V\le S/(2C_r)$ by the Dirichlet inverse formula. This concerns the actual unrestricted residual. No assumption about a one-parity divergence, causal velocity or star-wise test for the inverse is needed. The proof uses a parity only to construct a test in its full form domain.

**Decision.** Seek $2\beta J\le 1+o(\beta^{-2/3})$ on the slowest invariant unit **if** $0<E_{\min}\le 1/m$ at $\beta\asymp\log m$, $N=1+\lfloor m/\sqrt\beta\rfloor$. This would exclude the band and force the squared norm ratio over $m$ time steps to be at most $e^{-2}$ for every surviving centered vector after any prior wait. The physical conclusion still needs a total unselected strongly continuous matched limit with the finite vacuum constants identified. A lower on $J$ alone gives no spectral exclusion. The upper might itself fail. Keep the complete source in PB241 (7) or (9), and charge the row and residual together. A flat linear Gaussian mode has no transverse rotations and has $2\beta J=1+O(1/\beta)$ even with a vanishing physical edge on this schedule. It violates (11). For the collapsing Wilson scaling of PB241 §5 the short-window hypotheses here are absent. The massless Bose gas still fails [GA30.5](activation30.md#limits-and-discrimination). The interacting construction, vacuum uniqueness and general Yang–Mills problem remain open.

### Common tests, replication and sources

In independent replication each path has its own Perron factor $\lambda^{-N}$ and its own endpoint spins. The log price in (12) is at most $12h\log 2$ per copy before the threshold credit. Multiplying independent tests multiplies the bounds. Copying one observed stretch $d$ times would tilt its action by $d\beta/2$ on the same six links, already removing the entire temporal Gaussian there at $d=2$. There is no such saving for reused data. In (5) independent draws of the angular increments at **fixed** representatives and past can estimate the conditional expectation. For example $K$ fresh draws of $F_j$ have conditional sample-mean variance at most $C(h/\beta)\sum_{\rm stars}\chi^2|P|^2/K$. This estimates the centered conditional quantity, with no assertion about sampling representative paths or the inverse. More generally an exact fresh path estimator for a bounded score read $|G|\le B$ of mean of magnitude at least $b_0>0$ needs at most $\lceil B^2/(\epsilon^2 b_0^2\zeta)\rceil$ independent paths by Chebyshev for relative error $\epsilon$ and failure probability $\zeta$. There is no uniform efficiency claim. The sliding windows are dependent and use a deterministic overlap count.

Following the [OpenAI reading record](reading-openai.md), consulted the [original build texts](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints). Euclidean intro.tex 50–126 distinguishes a common label from independent wires and tests sums. Arithmetic main.tex 2051–2138 repeats every pair of probes on one placement and charges their value in both accounts. Adelic main.tex 380–470 bounds summed expected losses by one height over compatible places. Simultaneous main.tex 929–1002 computes a shifted exterior degree at two endpoints, balances the midpoint and halves the off-diagonal weight. Dedekind main.tex 6060–6140 selects a minimizing clause after lowering and a maximizing facet before, then keeps one characteristic-zero sector. The concrete use of simultaneous tests here is (13)–(14). The same retained paths must support both errors. Moving each path to a frame favorable only for its own error would break the product identity. No integral coefficients, valuations or height bounds for this Wilson law are assumed.

Separately consulted [Levent Alpöge's original outline](https://alpo.ge/remark.pdf), pp. 1 and 4, items 8–10, 12, 14–16. The iterated theta chain seeks multiplicity while paying norm and level costs and retaining a common Bessel period for character averaging. Here the gain in (7) and the cost of each repeated test in (10) must be measured against one density. For the distinct December Alpöge–Anonymous–Claude work see [the earlier record](reading-alpoge.md), [archive index](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [verification report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Used selected lines 25–122 where available in the [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). M71675 specifies number-field, prime-ideal and metric conditions, M56340 a conditional square-scale estimate, M62381 the rounding and loss budget, M98999 a displacement and tail split, and M13249 the joining implications. The split in (12) needs an actual weighted tail and the clip. No arithmetic premise, archive comparison or Lean verification is used.

Main and open-PR searches for Wilson gauge path twists, Wilson inverse endpoint score and Wilson midpoint covariance returned no matching derivation. Searches for gauge path transport and endpoint integration by parts likewise located no matching estimate in the returned summaries. Compare [EP242](endpoint242.md) for the one-parity restriction. [Finite checks](inverse243.py) test the quaternion ordering, derivatives, clipping, scales and flat control. Same-family working argument without independent or formal verification.
