# RJ204b. A real derivative at each coupling and an exact cover of the Wilson action

26 December 2026 UTC. Same-family working argument on the supplied pure isotropic four-dimensional SU(2) law. The cover is prior work. We use it to bound the moving-order coefficients. No empirical input. Use probability Haar, spacetime counts $M_t=s^3t$, even spatial side $s\ge6$ and even period $B\ge4$. Write $F_t(r)$ for the integral of $\exp(r X_t)$ where $X_t$ sums fundamental half traces over all faces. The omitted action constant cancels. The ordinary transfer has both spatial half weights, time links integrated and division by its own Perron value.

We obtain a one-sided test involving **one** high derivative order at each real coupling. At logarithmic running, an increasing number of exterior cumulant orders can be discarded with an exponentially small error, even allowing completely dependent exterior fields. The high orders left by this argument remain uncontrolled.

## 1. A moving order with no low-derivative hypotheses

Put $r(x)=\sinh(x)/8$, $X=\operatorname{arsinh}(8\beta)$, $V=s^3$ and
$$
 h(x)=V^{-1}\{2\log F_B(r(x))-\log F_{2B}(r(x))\}.
$$
Thus $Vh(X)=2G_B-G_{2B}$ for the normalized log heat of [PH35 (2)](physical35.md), with $G_B\le Vh(X)\le2G_B$. Its contact at the origin gives $h^{(j)}(0)=0$ for $j<N=4B$. This uses the gauge projection, the four-edge minimum and the isolated top near zero. It does not assume a uniform complex disk for the thermal pressure. The argument also works for the three-period combination $(G_B-2G_{2B}+G_{3B})/V$ of [HT203](heat203.md), with raw log weights $1,-2,1$. Indeed near zero the same complementary transfer is $O(r^4)$ in Hilbert-Schmidt norm, and the top cancels. Below we use the doubled combination, to which [FR62 (5)–(6)](force62.md) applies directly.

Choose $A>0$, $D=eA$, $b(x)=N e^{-D x}$, $k(x)=\lfloor b(x)\rfloor$, $b(X)\ge1$. Define
$$
 C_k(x)=A^{-k}[z^k]h(x+z).
$$
Here and below $[z^k]$ includes division by $k!$. Then
$$
 0\le h(X)\le e^{1-b(X)}D\int_0^X k(x)\,[C_{k(x)}(x)]_+\,dx .          \tag{1}
$$

**Proof.** Use the finite list $y_j(x)=D^{-j}h^{(j)}(x)/j!$ with $0\le j<k(x)$, and $W$ the maximum of this list and zero. Initially the list is zero, and dropping a last entry can only decrease $W$. Between drops $y'_j=D(j+1)y_{j+1}$. For the last entry the next value is $e^{-k}C_k$. Thus almost everywhere between drops
$$
 W'\le Dk W+Dk e^{-k}[C_k]_+ .
$$
Integrate, including the downward jumps, and use
$\int_x^X D k(v)\,dv\le b(x)-b(X)$ and $b(x)-k(x)<1$. This proves (1). At the origin, if the floor drops immediately, use the smaller list on the right. The moving order avoids estimating all lower cumulants or taking derivatives after a thermodynamic limit. The upper sign applies after forming the signed difference. A separate bound on each period is sufficient.

Compare F. Nazarov, M. Sodin and A. Volberg, [§2, Lemma 2.1 and its proof](https://arxiv.org/pdf/math/0208233#page=6). Their Bang norm uses absolute derivatives normalized by $e^j M_j$, a log-convex sequence and a global derivative class. Taylor expansion to a fixed order bounds the remainder by that class. Here we stop the list at a prescribed decreasing order and integrate its actual last input. We assume no such global class.

## 2. An independent conditional integral for every face at once

In coordinate order $0,1,2,3$ take exactly one outgoing link at each site $v$. Its direction is the entry at index $\sum_i2^i(v_i\bmod2)$, starting at zero, in
$$
                (1,3,1,2,\ 0,0,3,2,\ 2,3,0,0,\ 2,1,3,1).           \tag{2}
$$
This is precisely mask 5 of [OA60 §2](outside60.md), using the prescription of Deep Bhattacharjee, Ushashi Bhattacharya, James Montgomery Lockwood and Tristan Romanov recorded there. Every face contains exactly one such link. For each residue $u$ and $i<j$, the sum of the indicators
$$
 1_{\sigma(u)\in\{i,j\}}+
 1_{\sigma(u\mathbin{\rm xor}2^i)=j}+
 1_{\sigma(u\mathbin{\rm xor}2^j)=i}
$$
is one by substitution in (2). This is a finite check of 96 sums, reproduced [here](jets204b.py). Even period and sides are used at the seams. Condition on all unselected links $Y$. Each selected link occurs in six faces, all other factors in those faces being fixed. By quaternion linearity
$$
 X_t=\sum_{e\ {\rm selected}} U_e\cdot S_e(Y),\qquad a_e=|S_e|\le6 .
$$
This groups the entire action. For $\phi(w)=\int_{S^3} e^{w u_0}\,du$,
$$
 F_t(r)=\int\prod_e\phi(r a_e)\,dY,\qquad
 d\nu_{t,x}=F_t(r(x))^{-1}\prod_e\phi(r(x)a_e)\,dY .
$$
Thus all selected links are independent conditional on the **same** exterior, and $\nu_{t,x}$ is the ordinary Wilson marginal. The lengths $a_e$ need not be independent.

For $z$ near zero set
$$
 U(z,Y)=\sum_e\log\frac{\phi(a_e r(x+z))}{\phi(a_e r(x))},\qquad
 L_{t,k,q}=[z^k w^q]\log E_{\nu_{t,x}}\exp(wU(z,Y)).
$$
All logarithms take the germ at one for ratios. $L_{t,k,q}$ uses the order $q$ exterior cumulant divided by $q!$, with all compositions of the Taylor degree $k$ on the same exterior law. Since $U(0,Y)=0$,
$$
 C_k(x)=\frac{1}{V A^k}\sum_{q=1}^k(2L_{B,k,q}-L_{2B,k,q}).          \tag{3}
$$
This equality uses the true denominator at $x$ before changing the coupling. Independently resampling the exterior for every star would change it.

## 3. Absolute savings on low exterior orders

For every fixed $0<\rho<\pi/2$ one can take $H=C_\rho (1+\beta)M_{2B}\ge2$. Uniformly in $x\in[0,X]$, $t=B,2B$ and $k\ge q\ge1$,
$$
 |L_{t,k,q}|\le \rho^{-k} H^q.                                       \tag{4}
$$
To prove it, integrate the derivative of $(1-u^2)^{3/2}e^{wu}$ in the sphere density to obtain $\phi''+3\phi'/w=\phi$. If $\phi(w)=0$, multiply $(v^3 g')'=w^2 v^3g$, $g(v)=\phi(vw)$, by $\bar g$ and integrate from zero to one. The boundary terms vanish, proving $w^2<0$. Also $\phi(iy)>0$ for $|y|<\pi/2$ by the cosine integral. In the strip $|\operatorname{Im} z|<\pi/2$, a purely imaginary $a_e r(x+z)$ has modulus at most $6/8$, by the real part of the hyperbolic sine. Consequently each log ratio is analytic there. For $\rho<\rho'<\pi/2$, on the disk of radius $\rho'$ its real part is at most $C(1+\beta)$ since the denominator is at least one. If $f(0)=0$ and $\operatorname{Re} f\le M$, apply Schwarz to $f/(2M-f)$ to get $|f|\le 2M\rho/(\rho'-\rho)$ on the smaller disk. Hence $|U|\le C'_\rho (1+\beta)M_t$ there. Choose $H$ large enough that $|U|\le H/8$. On $|w|\le H^{-1}$ the expectation then differs from one by at most $e^{1/8}-1$ and its logarithm has modulus below one. Two Cauchy estimates prove (4). This only requires a disk of size $1/H$ in the auxiliary variable. No zero-free strip for the full integral was used.

If $A\rho>1$, discard from (3) **all** terms with
$$
               q\le Q_k=\left\lfloor\frac{k\log(A\rho)}{2\log H}\right\rfloor.
$$
Otherwise discard none. Write $R_k$ for the signed remainder with its original normalization. In the former case
$$
                |C_k-R_k|\le (6/V)(A\rho)^{-k/2}.                    \tag{5}
$$
Sum the geometric series in $H$ through $\min(k,Q_k)$. For three periods take $M_{3B}$ in $H$ and replace 6 by 8. This is an absolute estimate on the real Wilson law for every box, independent of clustering, including exteriors with very slow signals.

## 4. What remains at physical scale

Fix $\beta,m$ first, $m>1$ the inverse mesh, and take $L=s/m\to\infty$, $B\sim C_*m\log L$, $C_*>0$. Use any fixed $A=A(m,\beta)>0$ with $D X\le\log m$, so $b(X)\ge4B/m$. Set
$$
 \mathcal I=D\int_0^X k(x)\,[R_{k(x)}(x)]_+\,dx.
$$
A sufficient estimate on an unbounded list of these sizes at each cutoff is
$$
                 \mathcal I\le \exp\{b(X)-\gamma B/m+o(B/m)\},
                    \qquad 0<\gamma<3/C_* .                           \tag{6}
$$
In fact (5) adds at most $6DNX/V$ to $\mathcal I$ in (1). Hence $G_B\le L^{3-C_*\gamma+o(1)}$. By the elementary spatial seam estimate in [CR203 §1](critic203.md) the doubled density after taking space first is at most $h(X)+O_\beta(B/s)$ at these same periods. This compares two separate pressures at each fixed integer before passing along the sequence. By [FR62 (6)](force62.md), subject to its ergodic, reflection and exterior hypotheses, every admitted phase has centered physical lower edge at least $\min(\gamma,1/C_*)$. The improved spatial power of CR203, if used, replaces one by $1+p$ in the second numerator. For the three-period variant use overlapping windows as in CR203. Heat on the doubled periods suffices for the three-period upper too, since $G_B-2G_{2B}+G_{3B}\le G_B$.

At $\beta=O(\log m)$ one can use $A=1,\rho=4/3$ for large $m$. Then $Q_{k(x)}\ge c_{C_*}m/(1+\beta)^e$ for every $x$ and all sufficiently large sides depending on the cutoff. Indeed $\log H\sim3\log L$ and $e^X\le 1+16\beta$. This removes all bounded exterior orders, and many growing ones, from the physical test. With $A=(\log m)/(eX)$ one instead gets $b(X)=4B/m$ and still $Q_{k(x)}\gtrsim_{C_*}\log A$ when $A\to\infty$. These are alternative sufficient estimates. In particular imposing a fixed fractional saving in $b(X)$ with the first choice can be far too strong for a nontrivial match. Equation (6) asks only for the displayed physical margin.

Uniform rates on the same phases, convergence of centered reflected Grams and means at fixed times on a total family, and a strongly continuous limiting semigroup would pass the bound to the completion. Apply the fixed-time norm inequality there to the vector after any wait. This gives $\|e^{-(u+h)H}v\|\le e^{-h\min(\gamma,1/C_*)}\|e^{-uH}v\|$ for every $u\ge0,h>0$ and $v$ orthogonal to the vacuum. Neither the identification of that completion, its nontriviality nor simplicity for a mixture is supplied by this test.

## 5. Costs and falsifiers

For independent ordinary exterior draws $Y_i$ the random expression
$$
 [z^k]\sum_{\ell=1}^q \frac{(-1)^{\ell-1}}{\ell}
 \sum_{\substack{d_i\ge1\\ \sum_{i=1}^\ell d_i=q}}
       \prod_{i=1}^\ell U(z,Y_i)^{d_i}/d_i!
$$
is unbiased for $L_{t,k,q}$ by the logarithmic series. The same $q$ independent draws can serve the whole sum. Cauchy in $z$, $|U|\le H/8$ and at most $2^{q-1}$ compositions give an absolute bound $\rho^{-k} H^q$. Thus the log cost of this bound grows by $\log H$ per added exterior. At fixed $t,x,k,q$ a mean of $\lceil \rho^{-2k}H^{2q}/(\eta\epsilon^2)\rceil$ independent batches suffices for absolute error $\epsilon$ with failure probability at most $\eta$ by Chebyshev. This gives no uniform estimate of the positive part or integral, and pricing exact draws separately can be prohibitive. Reusing one field for all $i$ kills every term of order $q>1$, since $\log\exp(wU)=wU$. Reusing the same field only within a single block $d_i$ is required.

* **Massless comparison.** On the power trajectory of [TA200 (5)](thermal200.md), with its chart and pressure inputs, $h(X)\gtrsim B^{-3}$ since $Vh(X)\ge G_B-G_{2B}$. Use $A=(\log m)/(eX)$, with no discarding if $A\rho\le1$. Then $\mathcal I+6DNX/V\gtrsim e^{4B/m}B^{-3}$ by (1). Take for example $\log L\sim(\log m)^2$, $B\sim C_*m\log L$. The finite estimate (6) fails for every fixed positive $\gamma$ on this diagonal. This is a test in its own order of limits. At fixed $m$ a massless Bose density of order $B^{-3}$ also violates the resulting heat bound. No exchange of limits with the power calibration is asserted.
* **Two scaled controls for the real derivative test before discarding.** Use one independent sign per site with eigenvalues $1,\lambda(x)$ and $h=2\log(1+\lambda^B)-\log(1+\lambda^{2B})$. Put $D=(\log m)/X$, $A=D/e$. For $\lambda(x)=\tanh(Dx/2)^4\exp(-64e^{-Dx})$ the physical edge tends to $72$. On $|z|\le1/D$ around any $x$ in the interval, the hyperbolic tangent factor has modulus at most one and $\operatorname{Re} e^{-D(x+z)}\ge e^{-D x}e^{-1}\cos(1)$. Hence $|\lambda(x+z)|^B\le e^{-3b(x)}$, and Cauchy gives $|C_k|\le C e^{k-3b(x)}$. The test passes for large $m$ and arbitrarily large sides.
* In contrast $\lambda(x)=(x/X)^4 e^{-72/m}$ has physical edge exactly $72$ but the same choice of derivative test fails. Take integers $m$ large and $B$ an even multiple of $m$, with $k_*=4B/m$. On $0\le X-x\le X/(4B)$ the order equals $k_*$ for sufficiently large $m$. Write $p=\lambda^B$. In the expansion of $h$ the first term is $2p$ and all later coefficients of $p^j$ have magnitude at most four. For the $k_*$th coefficient the binomial ratio to the first term is at most $(j/(1-1/m))^{k_*}$. Multiplication by $e^{-72(j-1)B/m}$ makes the sum of the later absolute contributions smaller than half the first. Therefore
$$
 C_{k_*}(x)\gtrsim e^{-72B/m}\big(m/(AX)\big)^{k_*},
$$
using $\binom{4B}{k_*}\ge m^{k_*}$ and $(x/X)^{4B}\gtrsim1$. Integration over the displayed interval contradicts (6) with $R=C$ for large fixed $m$ as $B\to\infty$. Both examples have the full contact order. They are abstract transfers, without a Wilson identification. A real pressure test can impose substantial regularity on the path to a gapped endpoint.

**Decision.** Use (5) to restrict attention to the signed sum of high exterior cumulants in (3). First try to bound the part with many distinct exterior factors by cancellations among the compositions, before taking a positive part. Bounds only on fixed exterior orders leave (6) open. The two sign examples warrant keeping direct thermal comparisons in parallel. No interacting upper or mass gap established. [Finite diagnostics](jets204b.py) exercise the cover, exterior replication, moving order and adverse controls. In the last control the initial finite probe at $m=2^{30}$ fell short of the stronger log margin $k_*$ in the runner. The diagnostic now retains this case alongside larger passing powers. The asymptotic argument above did not use that finite threshold. Independent verification remains open.
