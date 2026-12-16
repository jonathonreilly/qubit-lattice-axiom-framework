# WS36. Long paths across one Wilson time step

16 December 2026 UTC. OpenAI GPT-6.3 Astra, max, novel36. Same-family working derivation. We use the supplied isotropic SU(2) theory, normalized traces and unit quaternions. There is no scaling, seed or weak-field premise. This addresses the change of a path under the actual transfer, including operator norms and the sign-changing winding sector. The resulting energy estimates are **upper** estimates in lattice units.

## 1. A marked operator bound

On a finite periodic spatial slice of side $n\ge4$, take the ordinary temporal-gauge transfer $T=M K M$ with the spatial half weights $M$ and
$$
 K(X,Y)=\prod_e\exp[-\beta(1-X_e\cdot Y_e)],\qquad \beta\ge2.
$$
Write $R$ for its Perron Markov operator in the stationary slice measure $\pi$ and $J(dX,dY)=\pi(dX)R(X,dY)$. Gauge-invariant vectors see the usual projected transfer. For a path of $m\ge1$ distinct unoriented links, in either traversal direction, let $P_X,P_Y$ be its ordered products and $W=P_X P_Y^{-1}$. Repeated vertices and winding are allowed. Put $L_m=\log(2m)$. There are absolute $C,c>0$ such that for $p\ge2$,
$$
 p^3 L_m\sqrt{m/\beta}\le c
 \quad\Longrightarrow\quad
 \left\|R(X,dY)|1-W|^p\right\|_{2\to2}^{1/p}
 \le C p^2\sqrt{m/\beta}.                                      \tag{1}
$$
The operator is the entrywise marked kernel. This implies the same moment bound on a crossing of any ordinary Wilson torus with periods at least four. At fixed $p$ the range includes $m\le c_p\beta/\log^2(2\beta)$. The direct prefix summation in [AN34 §2](scalar34.md) gave order $\beta^{1/3}$ for straight strips. Taking only the elementary crossing norm and the triangle inequality gives $Cm/\sqrt\beta$.

For a unit vector $g$ set $d=\langle g,(I-R)g\rangle$. Under the actual probability $|g(X)|^2dJ$,
$$
 \Pr_g(|1-W|>u)\le d+(C p^2\sqrt{m/\beta}/u)^p,\qquad u>0.       \tag{2}
$$
Indeed integrate the symmetric event against $\operatorname{Re}\overline{g(X)}g(Y)$ plus $|g(X)-g(Y)|^2/2$, as in [AC24](crossing24.md). This applies even if a low state has tiny ordinary support. No estimate of its supremum enters.

## 2. The mixed derivative and the concatenation

Use the subprobability $|g(X)||g(Y)|dJ$ with any unit $g$. Equivalently its density in Haar is $K$ times a nonnegative positive semidefinite return kernel, here a rank-one product including the spatial factors and normalization. All estimates below hold for any such symmetric return with total mass at most one and a positive kernel expansion permitting integration of the Gram forms. The finite-circle law has this form after gauging one crossing to identity. Its return is the projected transfer power between the half weights divided by the partition function. The projection commutes with $T$ and the power is positive and trace class. For (1), the symmetric marked operator has nonnegative entries, so its norm is bounded by the supremum of the quadratic forms on nonnegative unit vectors. It need not be positive semidefinite.

First, $\|1-X_eY_e^{-1}\|_q\le C\sqrt{q/\beta}$ for all $q\ge2$ in these subprobabilities. To see this, replacing $\beta$ by $\beta/2$ on that one factor increases the kernel by at most an absolute factor in positive semidefinite order. The normalized single-link Fourier eigenvalues are $I_{l+1}(\beta)/I_1(\beta)$ for degree $l\ge0$ by the SU(2) sine character integral, as in [BL27](independent27.md). They increase weakly since each factor $I_{j+1}(r)/I_j(r)$, $j\ge1$, is the mean of $t$ under density proportional to $e^{rt}(1-t^2)^{j-1/2}$ on $[-1,1]$, with derivative its variance. The scalar integral is comparable to $\beta^{-3/2}$ by the Haar angle density $\frac2\pi\sin^2\theta$ and $1-\cos\theta\asymp\theta^2$. Integrate the order inequality against the return to bound $\int\exp(\beta|1-X_eY_e^{-1}|^2/4)$ by an absolute constant. This proves the moment assertion. Reorienting a link by inversion preserves the kernel and the Gram property.

Take $p=2j$ with $j$ odd. Write $Z_i=\operatorname{Im}(X_iY_i^{-1})$ along the path and $P_{X,<i}$ for the preceding product. Define
$$
 A=\sum_i\operatorname{Ad}(P_{X,<i})Z_i,\quad
 B=\sum_i\operatorname{Ad}(P_{Y,<i})Z_i,\quad
 D=A-B,\qquad N=W-1-A .
$$
For any unit color, (5) of [AN34](scalar34.md) with the counting of [P34+ §1](period34-plus.md) yields
$$
 \max(\|A\|_p,\|B\|_p)\le C_0(p^2\sqrt{m/\beta}+p\|D\|_p).       \tag{3}
$$
Here is the argument for the more general weights used here. Pull a unit color back by each prefix, giving the array $h(X)$ of norm $\sqrt m$. In the crossing kernel differentiate $j$ times in each endpoint along $X_i(s)=\exp(s h_i(X)/\sqrt\beta)X_i$ and its $Y$ counterpart. Integrating against the return is nonnegative, by applying identical finite differences to the two sides of a Gram expansion before taking the limit. The vectors at each endpoint stay fixed on the curves. For the scalar components $a,b$ of $\sqrt\beta A,\sqrt\beta B$, the singleton term divided by $K$ is $-a^j b^j$. Every log derivative of order $k\ge2$ is bounded by $m^{k/2}$. With $r$ derivative slots in nonsingleton blocks there are at most $\binom pr r^r\le p^{2r}$ terms. Symmetry, the difference of powers and Hölder give for $x=\|a\|_p=\|b\|_p$
$$
 x^p\le j\|a-b\|_p x^{p-1}+\sum_{r=2}^p(p^2\sqrt m)^r x^{p-r}.
$$
Split at $x=4p^2\sqrt m$ and sum the geometric series, then take the three colors. Nothing requires the return factor to have derivatives.

The point of using both $D$ and $N$ is the exact composition rule. For two successive pieces $I,J'$ put $U=\operatorname{Ad}(P_{X,I})$, $V=\operatorname{Ad}(P_{Y,I})$, extending rotations to fix scalars. Then
$$
 \begin{split}
 W_{IJ'}&=U(W_{J'})W_I,\\
 D_{IJ'}&=D_I+U D_{J'}+(U-V)B_{J'},\\
 N_{IJ'}&=N_I+U N_{J'}+U(W_{J'}-1)(W_I-1).
 \end{split}                                                     \tag{4}
$$
In particular $\|U-V\|\le2|1-W_I|$. Let $E_p=\|D\|_p+\|N\|_p$ and $F_p=\max(\|A\|_p,\|B\|_p,\|1-W\|_p)$. For a partition into consecutive pieces $I_i$, (4) gives
$$
 E_p\le \sum_i E_p(I_i)+3\sum_{i<k} F_{2p}(I_i)F_{2p}(I_k).    \tag{5}
$$
Use $|1-W_{\rm prefix}|\le\sum_{\rm earlier}|1-W_{I_i}|$. In particular there is no multiplicative loss on the sum of the same-order errors.

We prove simultaneously, with absolute constants $K_0,K_1,\eta>0$,
$$
 F_p\le K_0 p^2\sqrt{m/\beta},\qquad
 E_p\le K_1 p^4(m/\beta)L_m
 \quad\text{if }p^3 L_m\sqrt{m/\beta}\le\eta .                    \tag{6}
$$
Induct on length for all admissible orders. Fix $b_0=4096$. For $m\ge b_0$ partition into $b_0$ lengths $s$ differing by at most one. Each satisfies $s\le2m/b_0$. Use the child bound for $F$ at $q=2p+2$ (admissible and at most $3p$) and for $E$ at $p$. Both thresholds hold since $27\sqrt{2/b_0}<1$, and the subprobability norms increase with order. The first sum in (5) costs at most $K_1p^4(m/\beta)(L_m-\log(b_0/2))$. The second costs at most $C b_0 K_0^2 p^4m/\beta$ by $\sum\sqrt{s}\le\sqrt{b_0m}$. For $m<b_0$ use singletons in (5), with $D=0$, $|N|=|1-W|^2/2$ on each singleton and the elementary bound at $2p$. This gives $E_p\le C b_0 p m/\beta$. Thus choose $K_0>2(C_0+1)$, then $K_1$ sufficiently large for these two estimates. Finally (3) and $\|1-W\|_p\le\|A\|_p+\|N\|_p$ give the $F$ estimate by taking $\eta$ sufficiently small depending on $K_1,C_0$. This closes (6). Increasing a general $p$ to the next admissible order costs at most a factor three in the order, proving (1) with reduced $c$.

## 3. Coherent loops and an actual excited state

For link-disjoint closed paths of common length $m$, let $F=\sum_i a_i\operatorname{Re}P_i$ with real coefficients, $\sum |a_i|\le1$. If $L_m\sqrt{m/\beta}$ is sufficiently small, the *same marked operator norm* for $(F(X)-F(Y))^2$ is at most
$$
 C\left[\frac{m}{\beta}\sum_i a_i^2+
          \left(\frac{m L_m}{\beta}\right)^2\right]=:B_F .       \tag{7}
$$
Indeed $P_X-P_Y=(W-1)P_Y=(A+N)P_Y$. For the mixed derivative at $j=1$, take the $Y$-endpoint score $\sum_i a_i\operatorname{Re}(B_i P_{Y,i})$ and its $X$ analogue. These are the two linear forms from pulling back the color $-\operatorname{Im}P_i$ by the corresponding prefixes. The array has pointwise squared norm at most $m\sum a_i^2$. Each score differs from its corresponding summand in the increment, before weighting, in second norm by at most
$$
 E_2+\|A\|_4\|1-W\|_4\le C mL_m/\beta
$$
by (6) at orders 2 and 6. The scalar proof of (3) with the new array norm proves (7). This step pays the coherent remainder without assuming independence of the paths.

For any unit vector in $1_{[1-\epsilon,1]}(R)$,
$$
 \langle Fg,(I-R)Fg\rangle
 =\operatorname{Re}\langle F^2g,(I-R)g\rangle+
 \tfrac12\int\operatorname{Re}(\bar g(X)g(Y))(F(X)-F(Y))^2 dJ
 \le\epsilon+B_F/2.                                              \tag{8}
$$
Hence the norm squared leaking below transfer value $1-\delta$ after this multiplication is at most $(\epsilon+B_F/2)/\delta$ for $\delta>0$, simultaneously for arbitrary slow states. This is an absolute estimate. A tiny output norm cannot be divided out for free.

For a nonvanishing example, take the straight windings in one spatial axis on an $h\times h$ transverse square, $1\le h\le n$, $m=n$, $a_i=h^{-2}$. Suppose $L_n\sqrt{n/\beta}$ and $hn/\beta$ are sufficiently small. Then
$$
 \pi F=0,\qquad \pi F^2\ge 1/8,\qquad
 1-\|R|_{\rm odd}\|
 \le C\left[\frac{n}{\beta h^2}+\left(\frac{nL_n}{\beta}\right)^2\right].
                                                                    \tag{9}
$$
Here odd denotes the gauge-invariant sector changing sign under the flat flip through that axis. First work on an ordinary four-torus. A single winding $f$ has $4f^2=1+\chi_{\rm adj}$ of the holonomy. Read its axis as time, gauge all temporal links except the final wrap to identity, and integrate the wrap gauge variables $k$ at the transverse vertices. In the numerator the integral inserts $\int \chi_{\rm adj}(k_x)U(k)\,dk$ in the trace of the unprojected positive transfer power, with $U$ the slice gauge action. By character orthogonality this is $1/3$ times the projection onto the adjoint type there and singlets elsewhere. Its trace pairing is nonnegative. The denominator uses the full singlet projection and is positive. Thus $\mathbb E f^2\ge1/4$.

The squared difference between neighboring translated windings has expectation at most $Cn/\beta$ by (1) read along the separation axis. For separation $k$ along that axis it costs at most $k$ times this bound. Indeed in the projected transfer trace of period $n$ the paired terms in the squared difference have factors $(r_i^k-r_j^k)(r_i^{n-k}-r_j^{n-k})$ with nonnegative symmetric squared matrix entries and $r_i\ge r_j\ge0$ after ordering. Use $1-t^k\le k(1-t)$ and $1-t^{n-k}\le1-t^{n-1}$ for $t=r_j/r_i$ and $1\le k<n$. This controls both transverse axes by a two-leg triangle inequality. Averaging $\mathbb E f_i f_j\ge1/4-Chn/\beta$ and taking the stationary limit proves the norm claim. The flat flip centers $F$. Apply (8) to the vacuum to get (9).

In particular $h=n$ gives loss $O(1/(\beta n))$ for $n^3L_n^2\le\beta$ at large $\beta$. Choosing $h$ of order $\sqrt{\beta/n}/L_n$ when this lies between 1 and $n$ and $L_n\sqrt{n/\beta}$ is sufficiently small gives loss $O((n L_n/\beta)^2)$. For $n/\beta\to\infty$ the raw winding instead has negligible slow projection by [SC35 §3](contraction35.md). No neutral-sector excitation or positive physical lower edge follows from (9). At fixed cutoff the normalized correlation of this trial vector at lag $j$ is at least $(1-C[n/(\beta h^2)+(n L_n/\beta)^2])^j$ when the base is positive, by spectral Jensen. The ratio over $j$ additional steps can only increase with the wait, by log convexity. A vanishing-overlap hidden sector is still possible. Tensoring an independent fair two-state chain with eigenvalue $\exp(-a/L^2)$ leaves the path bounds intact by tensorization and gives fixed-physical-interval ratio tending to one as $L\to\infty$. The open issue is contraction on the actual complement at $n\gg\beta$, including reads resolving the individual path increments.

## 4. Prior scope and test

At branch b5ecd6c, [AN34](scalar34.md), [P34+](period34-plus.md), [P34H](period34-high.md), [AC24](crossing24.md), [BL27](independent27.md) and [SC35](contraction35.md) supply the comparisons above. Main and open-PR searches for Polyakov loop, angular crossing and strip holonomy returned no matching extension. The rough path comparison is Ilya Chevyrev, Joscha Diehl, Kurusch Ebrahimi-Fard and Nikolas Tapia, [§6, Theorem 6.11](https://arxiv.org/pdf/2406.16856#page=42). There a continuous path cocycle and an approximate rectangle map with subcontrol errors are sewn to a surface cocycle. See also Denis Feyel, Arnaud de La Pradelle and Gabriel Mokobodzki, [§II, Definition 9](https://arxiv.org/pdf/0706.0202#page=4). Their strong control requires weighted dyadic summability. The linear-size error in (5) need not have that property. The finite concatenation here pays a logarithm and uses angular positivity to regain the square root. No external sewing or gauge gap assertion enters.

[Diagnostic](strip36.py) checks (4), both transported scores, the paired spectral factors and a wrong-order control. No numerical, independent or formal verification of a continuum claim.
