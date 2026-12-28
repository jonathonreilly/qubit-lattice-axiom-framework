# CC246. Nonlinear readings of overlapping Wilson face sums

28 December 2026 UTC. Working argument on the unselected four-dimensional pure SU(2) Wilson law of [CC243](critic243.md), with its axial and diagonal reflections and cone when used below. Probability Haar, cost $H_p=\beta(1-\operatorname{Tr}U_p/2)$ on each elementary square counted once, both spatial halves, integrated time links, each transfer divided by its own Perron value. Take stationary time and then a local spatial limit through sides divisible by eight at each coupling. The finite-set Gibbs specification passes to this limit by testing bounded continuous functions first. Use the elementary moments of [ST227 (2)](tilt227.md). Same-family reasoning without independent or formal verification.

## 1. A criterion at fixed count

Let $d$ be the signed lattice curl on real one-forms and $P$ the orthogonal projection onto the closure of its range on the infinite lattice. At nonzero frequency $d$ is exterior multiplication by the vector of forward differences. Its image has dimension three and $dd^*$ is the scalar Laplacian times $P$. Thus $P_{pp}=1/2$ by translation, axis symmetry and integration. Use three independent centered Gaussian fields of covariance $P$, with $G_p\in\mathbb R^3$. Put
$$
 h_p=H_p-EH_p,\qquad h_p^0=(|G_p|^2-3/2)/2,\qquad
 K^0_{pq}=E h_p^0 h_q^0=\tfrac32 P_{pq}^2 .
$$
The last identity pairs the four Gaussian factors. The row sums are $3/4$. The reference field is quadratic, generally non-Gaussian.

Fix $k$. Along any sequence $\beta\to\infty$ take **any** $k$ finite real face arrays as rows of $w$, with $ww^t=I_k$. Put $W=wh$, $W^0=wh^0$. Let $Y$ be all links at lattice distance at least $t$ from the support faces, $t\to\infty$ arbitrarily slowly. Then
$$
 \limsup\big(E|W|^2-E|W^0|^2\big)\le0
 \quad\Longrightarrow\quad
 d_{\rm TV}\big(\mathcal L(W,Y),\mathcal L(W^0)\otimes\mathcal L(Y)\big)
                   \longrightarrow0.                                      \tag{1}
$$
The excess always has nonnegative lower limit. Here $d_{\rm TV}$ is the supremum over events. There is no restriction on signs, overlaps, locations or sizes of supports. For arbitrary measurements take a Euclidean orthonormal basis of their coefficient span first, then restore them by a deterministic map. Test the excess on that basis, including directions obtained by near cancellation.

For future arrays, every measurable $|f_\beta|\le1$ and integer $t\to\infty$ satisfy
$$
 \big\|R^t[f_\beta(W)-E f_\beta(W)]\big\|^2=o(1)                       \tag{2}
$$
under (1), with $R$ the reflected unit transfer. The opposite factor in the pairing is measurable in $Y$ after moving the gap of $2t$ steps to that side. Total variation bounds the covariance by a constant times the error in (1). The same conclusion holds under uniform integrability of $|f_\beta(W)|^2$ by clipping and reflected contraction. This kills the static part too. Products of finitely many bounded readings are covered if their combined coefficient span meets the test. Neither a growing count nor a relative estimate for a vanishing norm is claimed.

## 2. Capture rough coefficients by compact curls

Use the geometry and fixed-block differentiation of [NC20 (3)–(6)](matching20.md). Tile by disjoint blocks of $b^4$ vertices, $b\ge8$ fixed until after the large-coupling limit. Active links have both endpoints in the interior. Every face touching one is in that block. Take $P_b$ the projection onto the direct sum of the curls of active links. The scalar rank per block is $3b^4+O(b^3)$ by NC20's count of compact curl-free links as gradients. Write $\circ$ for entrywise product. Then
$$
 0\le K^0-K_b=\tfrac32(P-P_b)\circ(P+P_b)
             \le 3\operatorname{diag}(P-P_b),\qquad K_b=\tfrac32 P_b\circ P_b .
                                                                    \tag{3}
$$
Entrywise products preserve positivity by restriction of tensor products to equal indices. Use $P_b\le P$ and $P+P_b\le2I$. A uniform grid shift gives expected diagonal deficit $O(1/b)$ on every face by the rank count and nonnegativity, summing the six orientations per cell first. Fix a shift with $\operatorname{tr} w(K^0-K_b)w^t\le Ck/b$. This prices arbitrary weights even at seams.

In each block touching the support use an orthonormal curl basis $u_a=dq_a$ including three colors, with $q_a$ supported on active links. Write $\lambda=\sqrt\beta$, $F_p=\lambda\operatorname{Im}Q_p$ for the face in the coordinate-ordered tree frame and $X_a=\langle u_a,F\rangle$. For the left derivative $D_a$ in that frame use $\mathcal L_a=D_a/\lambda$ and $Y_a=\lambda^{-1} D_a\sum_p H_p$, differentiating only touching terms. With $\mathcal C$ the complement of the active links of the blocks used, NC20 gives
$$
 E[Y_a T\mid\mathcal C]=E[\mathcal L_a T\mid\mathcal C],\qquad
 Y_a=X_a+O_b(\lambda^{-1}),\quad
 \mathcal L_a F_p=u_a(p)+O_b(\lambda^{-1}),\quad
 \mathcal L_a H_p=u_a(p)\cdot F_p+O_b(\lambda^{-1}).
$$
Errors hold in every fixed finite moment norm for faces in the block. The tail frame of a differentiated link does not use that link, giving zero Haar divergence. Framed links differ from identity by $O_b(\lambda^{-1})$ by decomposing fixed loops into faces and applying ST227. Their derivative at identity is $q_a$ plus a vertex gradient from the paths, killed by curl. For the trace derivative transport each generator to the face base, losing $O_b(\lambda^{-1})$ times $|F_p|$ relative to identity transports. These are individual-face versions of NC20 (5). Thus $E X_a F_p=u_a(p)+O_b(\lambda^{-1})$ by the first identity. Conditional moments of $X$ of every fixed order converge in mean absolute error to the standard normal ones. Apply the first identity to monomials, using $\mathcal L_a X_c=\delta_{ac}+O_b(\lambda^{-1})$, Hölder and induction as in NC20 (6).

For one row $v$ restricted to faces in the block put $T_{ac}=\sum_p v_p u_a(p)\cdot u_c(p)$ and use the score
$$
 Z_B(v)=\tfrac12\sum_{a,c}T_{ac}(Y_a X_c-\mathcal L_a X_c).
$$
Its conditional mean is exactly zero. Its Gaussian counterpart is $Z_B^0(v)=(N^t TN-\operatorname{tr}T)/2$ for standard normals $N$. At fixed $b$,
$$
 E Z_B(v)^2=\tfrac12\operatorname{tr}T^2+O_b(\lambda^{-1})\|v\|_2^2,\qquad
 E[(vh) Z_B(v)]=\tfrac12\operatorname{tr}T^2+O_b(\lambda^{-1})\|v\|_2^2.
$$
The first uses moments through order four. For the second, integration by parts leaves $\frac12\sum T_{ac} E[X_c\mathcal L_a(vh)]$. Other faces contribute zero even for an unrestricted full row. The common leading term is $vK_b v^t$.

Write $Z$ for the vector of score sums. The blocks are conditionally independent given $\mathcal C$ since no plaquette meets two active sets. Thus
$$
 E|W-Z|^2=E|W|^2-\operatorname{tr}wK_bw^t+O_b(k/\lambda).             \tag{4}
$$
This proves the lower-limit assertion by (3). Under (1)'s premise the upper limit in (4) is $O(k/b)$. Use the projection of $G$ onto $P_b$ in each color to realize all the $Z_B^0$ independently. Their sum $Z^0$ is the conditional mean of $W^0$ given that projection, by the independent orthogonal complement. Hence $E|W^0-Z^0|^2\le Ck/b$.

For each fixed $\xi\in\mathbb R^k$, the difference of conditional characteristic functions of $Z$ and $Z^0$ tends to zero in first norm. Indeed on one block set $r=\|w_B\|_F\le\sqrt k$ using the Frobenius norm of its coefficient matrix. Skip $r=0$. On the unit matrix sphere the score with coefficients $w_B/r$ converges conditionally to its quadratic counterpart in the sense of weak convergence in probability, by the normal moment recursion for $X$ and the score approximation. To detail the moment step, from any subsequence extract one on which every conditional moment of $X$ converges almost surely, using a product space if needed. Second moments give tightness, higher moments permit passage of every moment, and the Gaussian moments determine the law by the convergent exponential series. The score approximation tends to zero in conditional first norm in probability. Uniform fourth moments give integrated tail control. Test the scalar $x=\xi^t Z_B(w_B/r)$ against
$$
             (e^{irx}-1-irx)/r^2 ,
$$
extended by $-x^2/2$ at zero. The test grows at most quadratically, and compactness of the coefficient sphere and $[0,\sqrt k]$ gives uniform $o_b(1)$ integrated error by subsequence extraction. Exact centering restores a factor $r^2$. Telescope the conditional products using $\sum_B r^2\le k$. This avoids multiplying a per-block probability error by the number of blocks.

For fixed $b$ and large $t$, $Y$ is contained in $\mathcal C$ since only blocks touching the support were activated. By (4), conditional contraction, and then $b\to\infty$,
$$
 E\big|E[e^{i\xi^t W}\mid Y]-E e^{i\xi^t W^0}\big|\longrightarrow0 . \tag{5}
$$

## 3. Uniform regularization in the measured coordinates

We justify the passage from (5) to arbitrary discontinuous tests. For Wilson use derivatives $\partial_i=\beta^{-1/2}D_i$ on the links in the support faces, one per left quaternion direction, freezing $Y$. For the Gaussian comparison write $G=G'+\sigma dZ'$ colorwise with $Z'$ independent standard normal links independent of $G'$, taking $\sigma=1/4$. This is possible since $dd^*\le16P$. Use derivatives in these $Z'$ coordinates. Write $X$ for either measured vector and $J_{ij}=\partial_i X_j$, $\Gamma=J^tJ$. In both cases
$$
 E\|J\|_F^2+\|\partial J\|_F^2\le Ck,\qquad
 E\left|\left(\sum_i\partial_i^*\partial_i X_j\right)_{j=1}^k\right|^2\le Ck . \tag{6}
$$
Here the second derivative bound is deterministic. Each single-face first derivative has bounded fourth moment by ST227 or Gaussian moments. Its second derivatives are bounded by the scaled trace formula or the quadratic expression. Use bounded incidences. The adjoint terms on a single link have second norm bounded by a constant times the sum of absolute incident coefficients, since the adjoint adds only the scaled action derivative or the standard normal coordinate. Terms with disjoint link neighborhoods are orthogonal by integrating the outer derivative against the other term. This proves the last bound without a count of links.

We claim, uniformly in the orthonormal arrays for fixed $k$,
$$
 \lim_{\delta\downarrow0}\limsup_{\beta\to\infty}
                  \Pr\{\lambda_{\min}(\Gamma)\le\delta\}=0 .        \tag{7}
$$
For the Gaussian side this includes arbitrary sequences of arrays. Two local facts suffice.

* For a deterministic unit $a$, put $v=a^t w$. Choose an edge $e$ of face $p$ and its opposite edge $f$. Conditional on all other links, the three derivatives at $e$ of $a^tX$ have probability at most $C r$ to have length $\le r|v_p|$ when $v_p\ne0$. Only the $p$ term varies with $f$. On Wilson it is, up to a sign, $v_p\sqrt\beta$ times three orthogonal coordinates of an orthogonal image of $U_f$. Its conditional spherical density before projection is proportional to $\exp(\ell n\cdot U_f)$, $0\le\ell\le6\beta$. In the original four coordinates choose one direction in the tested three-space perpendicular to $n$. Its scalar density at $s$ is proportional to $\sinh(\ell\sqrt{1-s^2})/\ell$ by slicing $S^3$. The normalizer is at least $c e^\ell(1+\ell)^{-3/2}$ by a cap at $n$, so the density is $\le C\sqrt{1+\ell}$, using continuity at zero. On the Gaussian side variation in the opposite link is a signed $\sigma^2 v_p Z'_f$ plus a fixed shift. Color faces into a fixed number $D$ of classes with pairwise base distances greater than ten within each class. In one class these tests are conditionally independent given the other links (and $G'$). No other chosen opposite link enters a tested neighborhood.
* For any fixed number of distinct faces, the derivative matrix on their **individual** readings has smallest singular value bounded away from zero in probability, uniformly in placement. Order their bases lexicographically. At each base $x$, the derivatives on an outgoing edge see the at most three faces there containing that edge and faces at earlier bases only. The three-vectors of those current faces are in general linear position uniformly in probability. For each, vary its opposite link leaving the others fixed. In Wilson the conditional density of the scaled three-vector restricted to $\operatorname{Re}U_p\ge1/2$ is bounded by an absolute constant since the spherical density is $\le C\beta^{3/2}$ and the chart Jacobian costs $O(\beta^{-3/2})$. The excluded probability tends to zero by ST227. For the Gaussian vector the conditional density bound is immediate. In a fixed large ball a shrinking neighborhood of the span of at most two other columns has vanishing volume. The tail is small by (6). Thus these local systems have bounded left inverses outside events of arbitrarily small probability. Solve successively for the coefficients at each base, subtracting earlier contributions. There are only a bounded number of steps and all involved columns are tight. This proves the finite assertion.

We must rule out a random bad direction even when some coefficients concentrate. Along any subsequence sort the column vectors of $w$ by decreasing length, padding with zero columns, and extract limits $u_i$ for each index. Put $A=I-\sum_i u_i u_i^t\ge0$. Take a further subsequence with $\Gamma$ converging in law to $\Gamma_*$ by (6). We exclude all unit null vectors of $\Gamma_*$.

1. On the compact set $a^t A a\ge\eta>0$, for every fixed $N$ the tail after $N$ has squared scalar coefficient mass at least $\eta/2$ eventually, uniformly. In one separated class it has at least $\eta/(2D)$. The first local fact gives success probability at least $1/2$ for length $\ge c|v_p|$. The conditional variance of the sum of success indicators weighted by $v_p^2$ is $\le k/N$ by sorting. Thus $\Pr\{|Ja|^2<c'\eta\}\le C k/(N\eta^2)$. On $\|J\|\le M$ use a fixed sufficiently fine net of this compact set. Send $N$ to infinity after taking the subsequential limit, then $M\to\infty$.
2. For fixed $N,\eta>0$ take unit vectors with at least $D(k+1)$ indices $i\le N$ satisfying $|a^t u_i|\ge\eta$. For each such direction at least $k+1$ separated tests have coefficient magnitude at least $\eta/2$ eventually. On $\|J\|\le M$ a net of mesh $r/M$ in this compact set bounds the probability of any $|Ja|<r$ by $C_k(M/r)^k(Cr/\eta)^{k+1}$. Send $r\downarrow0$ and then $M\to\infty$. This covers every direction with infinitely many nonzero limiting coefficients by a countable union.
3. On the fixed subspace $\ker A\cap\bigcap_{i>N}u_i^\perp$, the first $N$ coefficient columns asymptotically give an isometry of directions. The omitted gradient map there tends to zero in mean squared Frobenius norm by the first bound of (6) applied to an orthonormal basis of the subspace with its tail coefficients. The second local fact on the first $N$ therefore excludes null directions there. Take all integers $N$.

In each step probabilities transfer to the limit on open events where the minimum quadratic form on the fixed compact set is strictly below the indicated threshold. Take positive rational $\eta$. These cases exhaust the sphere and prove (7).

Use a smooth matrix cutoff $\chi$ equal to one on $\delta I\le\Gamma\le MI$ supported in $\delta I/2<\Gamma<2MI$. The columns of $J\Gamma^{-1}\chi$ have adjoint divergences bounded in first norm by $C_{k,\delta,M}$ by (6). Indeed the product rule differentiates either $J$, giving the last quantity of (6) times a bounded matrix, or the smooth truncated inverse, costing $C_{k,\delta,M}\|J\|_F^2\|\partial J\|_F$. Multiplying by $J^t$ gives $\chi I$ on the measured coordinates. Integrating by parts along a segment of translations $z$ of the reading thus bounds change of expectation for any smooth unit-bounded test of the reading and exterior by
$$
      2\Pr\{\chi\ne1\}+C_{k,\delta,M}|z| .
$$
Exterior coordinates are never differentiated. Approximation gives the same total variation estimate. By (6)–(7) convolution in the reading alone with centered normals of covariance $\tau^2 I$ has arbitrarily small upper-limit cost as $\tau\downarrow0$. For fixed $\tau>0$, Fourier inversion in (5) with the integrable Gaussian factor gives vanishing expected uniform density error. Integrate first on bounded balls, then use the bounded second moments from (1)'s premise for the tails. Removing the convolution proves (1).

## 4. When the excess vanishes

Add [DA33 (1)](divergence33.md) and [CC243 §§2–3](critic243.md) on their stated inputs. The premise of (1) holds in each of the following regimes, with the extra hypotheses indicated.

* **Arbitrary supports.** Use [SD244 §5](scalar244.md)'s pressure bound with $\limsup\kappa(\beta)\le c_*=9/2$. This includes the common offsets on the logarithmic-density-one sets of [CA245 §1](calibration245.md), simultaneously for every fixed $k$ and all coefficient arrays. A strictly positive convergent buffered return over an entire continuous tuning tending to infinity is impossible as well, by taking pressure-good couplings as there.
* **Prescribed tuning without pressure saturation.** With the exponential bound of SD244 §4 and $\epsilon$ there, require $\epsilon\|v\|_1\to0$ for every row $v$ of the orthonormal basis. In particular at every tuning a union of at most $\beta^{21/10-\delta}$ elementary squares suffices for fixed $\delta>0$.
* **Bounded physical boxes.** Take supports of side $Lm$ for fixed $L$ at inverse spacing $m\to\infty$. With [CC245 §§1–3](critic245.md)'s notation it suffices that $D(1/m)\to c_*$ and $A m^4\to0$. The latter may be dropped if every row has coefficient sum zero. The relative drop alone does not imply the required absolute bound.

Here is a common proof. Denote the six-face raw matrix density off the origin by $D_h(q)$ and its reference by $D_0(q)$, with $q$ the four angles. The reference is continuous by the absolute row sums. By DA33 the covariance measures converge weakly entrywise, since every fixed Fourier coefficient converges and total masses are bounded. Thus $D_h\to D_0$ uniformly off each fixed neighborhood of zero by CC243 §2's common Hölder modulus. Near zero write $B=M^*D_h M$ for the cube density in CC243 §3, $B^0=M^*D_0 M$, and $S=\mathbf1^*B\mathbf1$. Here $M$ is the diagonal face averaging multiplier, smooth and invertible near zero. The scalar atom is $A$, and the traceless compression has no atom. Write $Q$ for projection perpendicular to $\mathbf1$. We have $\mathbf1^*B^0(0)\mathbf1=c_*$ by the row sums.

For small fixed $r$, at $0<|q|_\infty\le r$ the matrix $B(q)-B(r\mathbf1_4)$ is positive by coordinate monotonicity and its $Q$ compression is $O(r)$ by CC243 §3. The reference shortfall is uniformly $o_{r\downarrow0}(1)$ by continuity. For the polynomial of one row $v$ put $a=M^{-1}v$ near zero and $u=\mathbf1^*a/6$. By positive-form Cauchy the full shortfall against $a$ costs at most twice the sum of the traceless cost $Cr\|a\|_2^2$ and the scalar cost. It therefore suffices to bound
$$
 A|u(0)|^2+\int_{0<|q|_\infty\le r/2}|u(q)|^2\big(S(q)-D(r)\big)\,dq
                                                            \tag{8}
$$
by a quantity tending to zero as first the sequence runs and then $r\downarrow0$. Here $D(r)=S(r\mathbf1_4)$ tends at each fixed $r$ to the corresponding reference value and that tends to $c_*$ as $r\downarrow0$. Angles carry normalized Haar measure.

In the first regime $A=0$ eventually and $S\le\kappa$ by SD244. In the second, multiply $u$ by a real even smooth cutoff equal to one on the inner box and zero outside radius $r$. The resulting Fourier coefficients are real since $M(-q)=\overline{M(q)}$ and $v$ has real coefficients, with second norm bounded uniformly and first norm $\le C_r\|v\|_1$ by summable convolution. Apply SD244 §4's scalar variance upper, with finite truncation then absolute summability. Subtract $D(r)$ times the squared coefficient norm and use positivity on the cutoff support. This bounds (8) by $C|c_*-D(r)|+o(1)$.

In the third regime $\|u\|_\infty\le C_L m^2$ near zero by counting sites. The atom costs $O_L(A m^4)$ or vanishes exactly. With $d_0=1/m$, we have $D(2d_0)\to c_*$ by monotonicity and the fixed-$r$ comparison. The oscillation bound of CC245 §3 therefore gives $D(\gamma d_0)\to c_*$ at every fixed $\gamma>0$. For $|q|_\infty\ge\alpha d_0$, fixed $0<\alpha<1$, use
$$
 S(q)\le S(\alpha d_0,0,0,0)\le D(\gamma\alpha d_0)/(1-C\gamma^2)
$$
for small fixed $\gamma$ by SD244 §2. This bounds the upper limit of the supremum by $c_*$ on sending $\gamma\downarrow0$. Within $\alpha d_0$ use CC245 (3)'s bound $S(q)\le C(m|q|_\infty)^{-2}$. Integration costs $O_L(\alpha^2)$. Sending $\alpha\downarrow0$ proves the third case.

There is a wider offset option on a separate input. With [HS203 (7)](outside203.md), including [SQ160i (2)](pressure160i.md), the first regime applies on the same type of sets as CA245 for **every** $0\le a<1/4$ there. Indeed $\kappa\le\beta^2 B_0$ for the discrete liminf in [TP202 §3](phase202.md). Apply CA245's dyadic harmonic averaging to the positive excess only, with decay exponent $\min(1/2-\eta,1/4-a-\eta)>0$ for sufficiently small $\eta$. No pointwise derivative of a pressure remainder is taken.

## 5. Controls, sources and decision

[NC20](matching20.md) used smooth dense profiles and bounded continuous functions. [HS203](outside203.md) permits growing counts for disjoint block actions with an explicit rate. At fixed count the present argument covers overlapping supports, arbitrary signs, the full frequency range and arbitrary bounded measurable tests. Searches of main and open PRs for “Wilson action nonlinear plaquette” and “Malliavin Wilson action” found no corresponding result.

The regularization step draws on Vlad Bally, Lucia Caramellino and Guillaume Poly, [Lemma 3.1, (3.6)–(3.8)](https://arxiv.org/pdf/1907.12328#page=9). They cut away small Malliavin determinant, Taylor expand a smooth test against a kernel with vanishing moments and integrate derivatives by parts on the retained set. Lucia Caramellino, Giacomo Giorgio and Maurizia Rossi, [JFA 286 (2024), Assumption 2.3 and §§3.1–3.2](https://doi.org/10.1016/j.jfa.2023.110239), apply related regularization to normalized nonlinear statistics of random hyperspherical harmonics with nonzero second Hermite coefficient and all-order Gaussian Sobolev controls including the absolute-coefficient series. Their proof combines bounds on the mean and variance of derivative energy to compare it with 2 and uses uniform derivative moments to upgrade a distributional comparison. Our gradient matrix need not approach a constant. Section 3 proves the one-derivative cutoff estimate directly in the two laws, including the frozen exterior. Neither external theorem is used as a Wilson estimate.

A weak conditional approximation by itself misses a hidden bit. If $B$ is a fair bit and $N$ an independent standard normal, $j^{-1}(\lfloor jN\rfloor+B/2)$ differs from $N$ by at most $1/j$, yet a discontinuous reading recovers $B$ exactly. This violates the translation regularity in §3. Conversely an independent hidden bit invisible to all the readings preserves their TV comparisons. It can be static or have physical energy tending to zero. In [GA30](activation30.md) a two-state level of energy $L^{-2}$ increases log heat by at most $\log 2$ but its centered survival ratio after any wait tends to one over each fixed physical increment. An independent massless Bose field with nonzero modes $2\pi j/L$ preserves the measured data and costs at least $c(L/\log L)^3$ log heat at period $C\log L$ by counting modes of energy at most $1/(C\log L)$. These are tests of the inference outside Wilson theory.

**Decision.** On the indicated schedules exclude the entire bounded finite-count class as a nonconstant buffered match, including nonlinear functions of readings at several times. At a prescribed exceptional tuning estimate the absolute scalar excess in (8) and static term, or exhibit a family violating the variance test. A violation alone gives no gap. Keep growing families and genuinely nonlinear local inputs. Neither the full after-wait contraction nor GA30.5, a simple unselected vacuum or an interacting match follows. [Finite diagnostics](critic246.py) test the curl projection, the weighted score, directional rank and hidden controls.
