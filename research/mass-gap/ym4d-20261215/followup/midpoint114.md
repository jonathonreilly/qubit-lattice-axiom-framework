# OM114. The same ordinary circle for both the row information and the slow state

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family working proof on [TC114 (7)](tensor114.md) and [WH114 §§2–3](heat114.md). No empirical or framework premise, independent or formal check. The two upper and lower estimates needed at the physical scale remain open.

## 1. The cost of moving a midpoint prediction

Use the isotropic four-dimensional pure Wilson SU(2) measure, action per plaquette $\beta(1-\operatorname{ReTr}U_p/2)$, probability Haar. Spatial side $s$, temporal period $T=2n$ divisible by four, $T\ge8$. Include all temporal integrations, both magnetic halves and the actual top in the normalized transfer $R$. Put $K_a=R^a$, $Z_a=\operatorname{Tr}K_a$, and let $X_j$ be full spatial rows on this ordinary circle. For integer $1\le d\le T/4$, put
$$
 I=I(X_0;X_d),\qquad
 D=I(X_0;X_{n+1}\mid X_2).
$$
Use nats. In [TC114 §6](tensor114.md) notation for this circumference put $\ell_j=E\log K_j(X_0,X_j)$ and $e(t)=\ell_{T-t}-\ell_T$. Then
$$
 \boxed{\quad 0\le D=e(n+1)-e(n-1)-e(2)\le 16 I/T .\quad}        \tag{1}
$$
Indeed for $X=X_0$, $Y=X_2$, $Z=X_{n+1}$ the conditional likelihood ratio of $X,Z$ given $Y$ against their conditional product is
$$
           \frac{K_{n-1}(Z,X)K_T(Y,Y)}
                {K_{T-2}(Y,X)K_{n+1}(Y,Z)} .
$$
Take logarithms and expectations. The function $e$ is nonnegative, increasing in the weak sense and discretely convex by TC114. Thus $e(n+1)-e(n-1)\le2e(T-d)/(T-d-n+1)\le16I/T$ by the increasing slopes and $e(T-d)\le I$. The bound with denominator $T-d-n+1$ uses the **average** slope starting at $n-1$.

The off-center choice of $Z$ gives **one common** positive unit vector for the two conditional square roots given $X$ or $Y$:
$$
 v(x,z)=\frac{\sqrt{K_{n-1}(x,z)K_{n+1}(x,z)}}{\sqrt{K_T(x,x)}}.
$$
For $p(x)=K_T(x,x)/Z_T$, row Haar understood, one has
$$
 \operatorname{Var}_p v\ge 1-Z_T^{-1},\qquad
 E\|v(X_h)-v(X_0)\|^2\le 2hD,\quad h=2,4,\ldots,T-2 .              \tag{2}
$$
Indeed the squared norm of the mean is at most
$\langle K_{n-1}\sqrt p,K_{n+1}\sqrt p\rangle/Z_T\le 1/Z_T$
by Cauchy pointwise in $z$ and the operator norms. For lag two compare both vectors to the square root of the conditional density of $Z$ given $X,Y$. Integrated squared distances to the latter are at most $D$ each, by exchangeability and the bound of squared Hellinger distance without a half by relative entropy. The latter follows by Jensen on the log affinity. The squared triangle inequality gives $4D$. For larger lags the row correlation of the same vector is convex in integer lag. For a real scalar coordinate $f$ its expansion is
$$
 Z_T^{-1}\sum_{a,b}r_a^{T-h}r_b^h|\langle a| f |b\rangle|^2
$$
in a real eigenbasis of $R$, with $f$ acting by multiplication. Every summand is convex including at the ends, with $0^0=1$. Sum over finitely many coordinates then pass by bounded convergence. Hence the squared difference is concave and zero at lag zero. This proves (2) for the whole range. No entropy or energy is conditioned on a typical row before taking this average.

## 2. A static consequence under that very law

Use the WH114 weighted area $I_k(b)$ for the threshold of an average of $k$ translates at stride two of the same smooth gauge-invariant three-row reading. To distinguish area from information write it here as $\mathcal P_k(b)$. One may take
$$
 H=\max(1,TD/36),\qquad\text{or simply }H=1+I.
$$
Any larger $H$ works. For $1\le k\le T/(2^{18}H)$,
$$
 Z_T\ge3/2\quad\Longrightarrow\quad
 \mathcal P_k(1/256)\le500\sqrt{\frac{\beta H}{kT}} .                \tag{3}
$$
In fact (2) gives exactly the hypotheses used from WH114 (5), namely variance at least $1/3$ in the adverse case and squared differences at most $72hH/T$. The vector is invariant under row gauges. Project it onto finitely many real coordinates retaining variance $3/10$ or more. The Gaussian bridge smoothing in WH114 (3) applies on this same circle, with conditional variance at most $144H/T$ by using lag two. Averaging its $k$ translates gives squared gradient expectation at most $2880\beta H/(kT)$, since at most two of the measurements use any link. Its variance is at least $1/5$ by the squared approximation error $576kH/T$. The Gaussian projection, balanced threshold and coarea argument in WH114 §3 gives (3). Thus the required control of $G_{T/2}-G_T$ can be dispensed with entirely. No estimate of perimeter from below is supplied by this step.

## 3. One test and its failure cases

On the [original calibration](sources113-slow.md), $s=m^{12}$, spacing $1/m$, $S=s/m$, take $2d/m\sim C\log S$, $T=4\lfloor s/(4L)\rfloor$, $L\to\infty$. On one common sequence seek
$$
 L(1+I)\log S=o(S),\qquad
 \mathcal P_k(1/256)>500\sqrt{\frac{\beta(1+I)}{kT}}
 \quad\text{for some }1\le k\le T/[2^{18}(1+I)] .                  \tag{4}
$$
Both refer to that **single** probability law at $(s,s,s,T)$. The first ensures $d\ll T$ and $dI/T=o(1)$. The second gives $Z_T<3/2$ by (3), so $Z_{s/4}-1\le(1/2)^{s/(4T)}\to0$. [The array comparison](transfer114.md) then gives the unselected bounded result of round 113, including matching and the zero sector. If $I\le S^{\rho+o(1)}$ for $0\le\rho\le1$ the physical lower edge there is $(3-\rho)/C$, in particular $2/C$ under (4). There is no inference that $G_{2d}$ itself is small. Estimates at $I=o(S)$ with no logarithmic margin are available at the cost of supplementing the information on the $s$ circle by a separate late test as in TC114.

For the oscillator controls use the normalization and covariance of WH114 §4. At lag $d$ the correlation of frequency $\omega$ is
$$
 r=\frac{e^{-\omega d/m}+e^{-\omega(T-d)/m}}{1+e^{-\omega T/m}},
 \qquad I_\omega=-\tfrac12\log(1-r^2)
$$
by Gaussian integration. With mass $\mu>3/C$ and $L\log S=o(S)$, summing $O(e^{-2\omega d/m})$ by the geometric comparison there gives $I=o(1)$, and the largest window passes (4) by the covariance norm lower on area. Without mass and deleting the zero mode, order $(S/\log S)^3$ nonzero modes satisfy $\omega d/m\le1$, hence $r\ge1/(2e)$, so the **information** test itself fails. With one extra mode of energy $S^{-2}$ the early information increases by only $O(\log S)$ for $L=\log S$, since $1-r=(1-e^{-\omega d/m})(1-e^{-\omega(T-d)/m})/(1+e^{-\omega T/m})$. Its late trace diverges and therefore (3) precludes the perimeter lower at every allowed window. A power saving on the row information by itself cannot detect this extra sector.

**Decision.** For unselected bounded matching first test (4), with $H$ from the actual conditional information in (1) if useful. Seek upper estimates on the two-prefix responses of TC114 (8) under this same law. For a late obstruction, a small boundary inside the indicated class refutes the proposed area lower at that window, while the sufficient condition requires one passing window. The independent volume-first alternative is [SA114](rectangles114.md) and [MC114 §3a](match114.md). [Finite checks](midpoint114.py) · [output](MIDPOINT114.txt). These are algebra controls only. No interacting continuum identification.
