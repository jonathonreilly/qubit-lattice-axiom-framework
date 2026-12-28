# CC247. A growing number of overlapping Wilson action measurements

28 December 2026 UTC. Research only, same-family reasoning. Use the unselected stationary pure Wilson SU(2) law of [CC246](critic246.md), with time infinite before the local spatial limit through sides divisible by eight. Probability Haar, both spatial halves, time links integrated, actual Perron division. The basic estimate needs only the finite-set Gibbs specification and uniform fixed-order moments of $H_p=\beta(1-\operatorname{Tr}U_p/2)$, counting each positive elementary spacetime face once, as in [ST227 (2)](tilt227.md). The applications in §5 add reflection, cone and local estimates explicitly. No empirical premise or framework axiom.

## 1. Result and choice of test

Let $w$ be a real $k$-row array of finite support with $ww^t=I_k$. Write $w_p$ for a column,
$$
 W=w(H-EH),\quad a=\max_p|w_p|,\quad
 \Sigma=wK^0w^t,\quad
 \Delta=(E|W|^2-\operatorname{tr}\Sigma)_+ .
$$
Here $K^0_{pq}=3P_{pq}^2/2$ with $P$ the scalar orthogonal projection onto the closure of the range of lattice curl on the infinite lattice. Let $Y$ be all links at lattice distance at least $t$ from the support. For an integer $b\ge8$ with $10 b\le t$, $e=b^4/\sqrt\beta\le1$ and $0<\tau\le1/2$,
$$
\begin{split}
 d_{\rm TV}\big(\mathcal L(W,Y),N(0,\Sigma)\otimes\mathcal L(Y)\big)
 \le C\big[&
 \sqrt{\Delta+k/b+ke}+ka^2 + k^{5/2}\tau\\
 &+(k/b+ke+\sqrt{k}\,a)\log(2/\tau)\big].
                                                        \tag{1}
\end{split}
$$
Total variation is the supremum over events. All constants are absolute given the moment bounds. First take an orthonormal basis of the *combined* coefficient span of the measurements. Both $a$ and $\Delta$ are invariant under this choice. The measurements may overlap completely. Tiny coefficients in the original list can conceal a concentrated direction revealed by cancellation.

In particular put $b=\lfloor\beta^{1/10}\rfloor$, $\tau=\beta^{-1}$. If $k\le\beta^\gamma$, $0<\gamma<1/10$, $\sqrt k\,a\log\beta\to0$ and $\Delta\to0$, every uniformly bounded measurable function of the measurements decouples from the entire exterior at distance at least $10b$. For future supports, $|f|\le1$, reflection positivity as in CC246 and any wait of at least $10 b$,
$$
 \|R^{\rm wait}[f(W)-Ef(W)]\|^2\le C\,\text{right side of (1)}.       \tag{2}
$$
Move twice the wait onto the reflected copy. It is measurable in $Y$ and total variation controls the covariance. Uniformly integrable squares work by clipping and reflected contraction. Thus at $\beta\asymp\log m$ every fixed positive physical buffer suffices, including measurements supported on a growing number of time slices. Equations (1)–(2) include nonlinear cutoffs, maxima and tests varying with the cutoff. They give no relative estimate on events of vanishing probability.

## 2. Quantitative compact curls

Tile by closed cubes of side $b$ with integer corners, using a common shift. In a cube vary all positive links except those lying in a boundary face. Every face touching a varied link is in that cube and touches no varied link of another cube. Assign each such face to that cube. Leave completely frozen faces unassigned. Use only cubes assigned a support face, with $\mathcal C$ the complement of all their varied links. It contains $Y$. The cubes' varied links are conditionally independent given $\mathcal C$.

The active curl $d$ acts by extending by zero. On one cube choose orthonormal columns $U$ spanning its image and lifts $Q$ with $dQ=U$, $\|Q\|_{\rm op}\le Cb$. To see this, in each coordinate let $D$ be forward difference from the $b-1$ interior vertices with zero endpoints to $b$ edges. On links $d^*d+\nabla\nabla^*$ has diagonal blocks $DD^*$ in the longitudinal slot plus $D^*D$ in each transverse slot, with mixed terms canceling by commutation of distinct tensor slots. Here $\nabla$ is from vertices zero on the boundary. The transverse terms dominate $b^{-2}I$ by telescoping from an endpoint and Cauchy. Thus the kernel of $d$ consists exactly of gradients and the inverse on their orthogonal complement has the stated bound. The single-color rank is $4b(b-1)^3-(b-1)^4=3b^4+O(b^3)$. Tensor $U,Q$ with the identity on the three colors when used below.

Let $P_b$ be the scalar direct sum of the curl projections on the entire grid and $K_b=3(P_b\circ P_b)/2$ with entrywise product. As in CC246 (3), $0\le K^0-K_b\le3\operatorname{diag}(P-P_b)$ by tensor compression. The rank count and $P_{pp}=1/2$ give mean diagonal deficit $O(1/b)$ under a uniform shift. Fix a shift giving
$$
 \|\Sigma-wK_bw^t\|_{\rm HS}\le\operatorname{tr}(\Sigma-wK_bw^t)\le Ck/b .
                                                               \tag{3}
$$
Also $cI\le\Sigma\le CI$. The upper follows by absolute row sums. For a finite scalar face array $v$, $v^t K^0v=3\|P\operatorname{diag}(v)P\|_{\rm HS}^2/2$. Multiplying the inner matrix by the full lattice curl adjoint and curl costs bounded operator norms and gives $d^*\operatorname{diag}(v)d$. Its entries for a pair of opposite links of $p$ are $\pm v_p$ since these links have no other common elementary square. This gives the lower.

Here are simultaneous estimates for growing cubes. Use the coordinate-ordered monotone tree from the lower corner as in [NC20 (4)–(5)](matching20.md). Write $G_x$ for its path product, $V_{xy}=G_x U_{xy}G_y^{-1}$ for a framed link (the subscripted $U_{xy}$ is a gauge variable), $F_p=\lambda\operatorname{Im}(G_x U_pG_x^{-1})$ at face base $x$, $\lambda=\sqrt\beta$. In direction $q$ use left infinitesimal generator $G_x^{-1}q_{xy}G_x/\lambda$ at each active link. Write $L$ for the vector of these derivatives in columns of $Q$, $J_Z$ for the Jacobian of a vector $Z$ with directions in columns. Set
$$
 X=U^t F,\qquad S=L\sum_p H_p .
$$
Only touching faces enter. The tail path does not use its differentiated link so the generators have zero Haar divergence. For smooth tests $g$,
$$
 E[Sg\mid\mathcal C]=E[Lg\mid\mathcal C],\qquad
 \|S-X\|_{p}+\|\,|J_F-U|_{\rm HS}\,\|_p\le C_p e .             \tag{4}
$$
Moment norms use the unconditional law, Euclidean norm on vectors and any fixed finite order $p\ge2$.

Indeed $\|F_p\|_r\le C_r$ and $\|1-V_{xy}\|_r\le C_r b/\lambda$ by sorting one added edge past at most $4b$ edges, using unitary invariance of distance and $|1-U_p|^2=2H_p/\beta$. Before multiplication by $Q$, each touching generator in the trace derivative gives its signed $F_p$ up to a transport error of norm $O_r(b/\lambda)$, by Hölder on $F_p$ and a bounded number of framed link errors. There are bounded incidences per link. Taking a vector norm over $O(b^4)$ links and then multiplying by $Q^t$ gives $O_r(e)$. For the derivative of $F$, varying the four face factors similarly differs from signed curl by $O_r(b/\lambda)$ per nonzero entry. Differentiating the frame at the base adds a commutator, with at most $4b$ links per face and coefficients bounded by $C|F_p|/\lambda$. The Hilbert–Schmidt error before $Q$ is therefore $O_r((b^3+b^{5/2})/\lambda)$. This proves (4), including $J_X-I=U^t(J_F-U)$.

For any deterministic unit $h$, $\|h^tX\|_r\le C_r$. For even $r\ge2$, apply (4) to $(h^tX)^{r-1}$ in direction $h$. With $z=\|h^tX\|_r$ this gives $z^r\le C_r e z^{r-1}+C_r(1+e)z^{r-2}$. Consequently $\|T X\|_r\le C_r |T|_{\rm HS}$ for each deterministic matrix $T$ by summing squared row estimates.

## 3. A second integration by parts controls the matrix variance

In a single cube let $D_i$ be diagonal multiplication by row $i$ of $w$ on the assigned faces, repeated on colors. Write $u_i$ for the second norm of that row restriction and
$$
 T_i=U^tD_iU,\quad M_j=U^tD_jF,\quad
 Z_i=\tfrac12(S^t T_i X-\operatorname{tr}(T_i J_X)),\quad
 A_{ij}=\tfrac12 (T_i X)^t L W_j.
$$
Here $Z_i,A_{ij}$ refer to this cube until summed. We have
$$
 |T_i|_{\rm HS}\le\sqrt3 u_i,\quad \sum_i T_i^2\le a^2I,\quad
 \|M_j\|_r\le C_r u_j,\quad
 \|L W_j-M_j\|_r+\|\,|J_{M_j}-T_j|_{\rm HS}\,\|_r\le C_r e u_j.
$$
For the last line use the trace derivative in (4) with the coefficients inserted before summing, and $J_{M_j}=U^t D_j J_F$. The matrix inequality uses $UU^t\le I$ and $\sum_i D_i^2\le a^2 I$.

The variable $Z_i$ has zero conditional mean. Integration by parts against a smooth function of $W$ gives the coefficient $A_{ij}$ multiplying its $j$th derivative. For $B_{ij}=\operatorname{tr}(T_iT_j)/2$,
$$
 |E A_{ij}-B_{ij}|\le C e u_i u_j,\qquad
 |E Z_i^2-B_{ii}|\le C e u_i^2 .                                  \tag{5}
$$
Indeed replace $LW_j$ by $M_j$, then $X$ in $X^t T_i M_j$ by $S$ and integrate to obtain $E\operatorname{tr}(T_i J_{M_j})$. Each error has the indicated bound. For the second statement put $Q_i=(X^t T_i X-\operatorname{tr}T_i)/2$. Then $\|Z_i-Q_i\|_2\le C e u_i$ by (4) and the directional moment bound. Also
$$
 E Z_i Q_i=\tfrac12 E (T_i X)^t J_X^t T_i X
           =\tfrac12 E|T_i X|^2+O(eu_i^2)
           =B_{ii}+O(eu_i^2).
$$
The last equality replaces one $X$ by $S$ and integrates against $T_i^2 X$. This first gives $\|Z_i\|_2\le C u_i$ by Cauchy, then (5).

Bounding fluctuations by each cube's squared coefficient mass would cost $C\sum_{\rm cubes}(\sum_i u_i^2)^2\le C k b^4 a^2$ in the variance. Instead set $V=T_i M_j$ and $D=X^tV-\operatorname{tr}(T_iT_j)$. Replacing the first $X$ by $S$ in $E D^2$ and differentiating $VD$ gives exactly
$$
 E D^2= E\big[((X-S)^tV+\operatorname{tr}(T_i(J_{M_j}-T_j)))D\big]
       +E V^t(J_X^t V+J_{M_j}^t T_i X).
$$
The first bracket before $D$ has second norm $\le C e u_i u_j$. In the second expectation replace $J_X,J_{M_j}$ by $I,T_j$. The resulting vector error paired with $V$ has second norm $\le C e u_i u_j$ before pairing, by Hölder. Absorbing half the left side yields
$$
 E D^2\le C\big(e^2u_i^2u_j^2+E|T_iM_j|^2+E|T_j T_i X|^2\big).
$$
Since $2A_{ij}-X^tT_i M_j$ has second norm $\le C e u_i u_j$, summing the last estimate over $i,j$ costs at most $C(e^2(\sum u_i^2)^2+a^2\sum u_i^2)$. For the conditional bias repeat the first proof in (5) conditionally, keeping absolute values inside the outer expectation. In fact
$\|E[A_{ij}\mid\mathcal C]-B_{ij}\|_2\le C e u_i u_j$
by conditional contraction and the same fourth moments.

Now sum $Z,A$ over cubes. The deterministic $B$ sum is $wK_b w^t$ by the three colors and the two curl projections. Conditional independence adds the mean squared centered matrix errors. Conditional biases add in norm. As $\sum_{\rm cubes}\sum_i u_i^2\le k$, (3) gives
$$
 E|A-\Sigma|_{\rm HS}\le C(k/b+ke+\sqrt k\,a),\qquad
 E|W-Z|^2\le\Delta+C(k/b+ke).                                    \tag{6}
$$
For the second inequality use conditional orthogonality of the scores, (5) and $E W_i Z_i=E A_{ii}$ for the sums. Unassigned faces enter $W$ but never its derivatives. No conditioning on favorable exteriors has occurred.

## 4. Total variation, including every discontinuous reading

Let $J$ have columns the gradients of $W_i$ on links of the support faces, using left quaternion derivatives divided by $\lambda$. Put $\Gamma=J^tJ$. For an absolute $c>0$,
$$
 \Pr(\Gamma\not\ge cI)\le C k a^2.                                \tag{7}
$$
For every support face $p$ select one edge $l$ and its opposite $l'$. Let $J_l$ consist of the three rows at $l$. Color faces into a bounded number of classes, bases separated by more than ten within each class. Conditional on all links except the chosen opposite links in one class, the $J_l$ there are independent. Each depends on its own opposite link only through the term for $p$, a signed orthogonal projection of a rotated unit quaternion times $\lambda w_p^t$. The conditional law at $l'$ has density proportional to $\exp(h n\cdot U_{l'})$ with $0\le h\le6\beta$. In any coordinate perpendicular to $n$ the unscaled density is $\le C\sqrt{1+h}$ by the spherical slice and cap calculation of [HF246 (5)](flight246.md). One of these directions lies in the tested three-plane. After scaling this coordinate by $\lambda$ its density is bounded, hence the variance is bounded below by testing a short interval at its mean. Thus
$E[J_l^tJ_l\mid\text{other links}]\ge c_0 w_p w_p^t$.
The mean squared Hilbert–Schmidt fluctuation of the sum in that class costs at most $\sum E|J_l|_{\rm HS}^4\le C k a^2$, by bounded incidences and fourth moments of the individual face derivatives. Add the classes, use $\sum w_p w_p^t=I$, and count a selected link at most six times. Markov's inequality proves (7).

For precision, $E|J|_{\rm HS}^2\le Ck$, $|\partial J|_{\rm HS}\le C\sqrt k$ deterministically, and $E|\partial^*J|^2\le Ck$ with divergence taken columnwise. These are [CC246 (6)](critic246.md), whose proof sums one-row bounds. Each scaled second derivative is bounded per incident pair. Each individual divergence term has bounded second norm times the sum of the absolute incident coefficients, by the scaled action derivative and fourth moments. Divergences on disjoint neighborhoods are orthogonal by integration by parts.

Take smooth scalar $\rho$ equal to one below $c/2$, zero above $c$, in $[0,1]$, and $\chi$ a smooth function of $\operatorname{tr}\rho(\Gamma)$ equal to one at zero and vanishing above $1/2$. Use $L_0=Jg(\Gamma)\chi$ with $g$ smooth bounded, equal to $1/s$ above $c/2$ with bounded derivative. Then $J^tL_0=\chi I$. The divergence vector of $L_0$ has first norm $\le Ck^2$. Indeed matrix differentiation of $g$ multiplies entries in a diagonal basis by divided differences bounded by $\sup|g'|$ (first for polynomials, then by approximation with derivatives on the spectral interval). The trace cutoff adds at most $C\sqrt k$ times the Hilbert–Schmidt derivative of $\Gamma$. The product rule costs
$C E|\partial^*J|+ C\sqrt k E[|J|_{\rm HS}^2|\partial J|_{\rm HS}]$.
Integrate by parts against a unit-bounded smooth test along the segment $W+sz$ keeping $Y$ frozen. The change costs $Cka^2+Ck^2|z|$, using (7) for the discarded part. Approximation gives the same bound for measurable tests.

Let $G\sim N(0,\Sigma)$ independent. For a smooth unit-bounded test $f$ interpolate at $sW+uG$, $u=\sqrt{1+\tau^2-s^2}$, $0\le s\le1$, keeping $Y$ fixed. Differentiate the expectation. Integrating the Gaussian derivative, then using the scores on the $Z$ part of $W$, gives
$$
 E[(W-Z)^t\nabla f]+s E[(A-\Sigma):\nabla^2 f].
$$
At fixed $W,Y,A,Z$ the Gaussian-averaged gradient has norm $\le C/u$, and the Gaussian-averaged Hessian has Hilbert–Schmidt norm $\le C/u^2$. Pair with a unit vector or a Hilbert–Schmidt unit matrix and integrate by parts in $G$. The centered Gaussian quadratic has bounded second moment by fourth-moment pairing and $\Sigma\ge cI$. Integrating in $s$ costs $O(1)$ and $O(\log(2/\tau))$ respectively. At $s=1$ remove the noise $\tau G$ by the translation bound. At $s=0$ the change from $G$ costs at most $Ck\tau^2$ by differentiating the Gaussian density in its scalar variance. Apply (6) and approximate bounded tests in the two laws by convolution in the measured variable or by bounded smooth cylinder tests using regularity of Borel probability. This proves (1).

## 5. When the total excess vanishes

Take the inputs of [DA33.1](divergence33.md) and [CC243 §§2–3](critic243.md) including their reflection, symmetry and cone hypotheses. Write $D$ for the raw six-orientation face covariance density away from zero, $D^0$ for the density of $K^0$, and $B=M^*DM$, $B^0=M^*D^0M$ for the unit-cube densities, where $M$ is diagonal with entries $\prod_{j\notin A}(1+e^{iq_j})/2$ for orientation $A$. Use normalized Haar angles, $|q|=\max_i|q_i|$ in principal coordinates. Only a zero atom is allowed. Write $Q_0$ for projection off $\mathbf1=(1,\ldots,1)^t$, $S=\mathbf1^*B\mathbf1$ and $c_*=9/2$. Set
$$
 d_\beta=\beta^{-1/10},\qquad n=\lfloor\beta^{1/8}\rfloor,\qquad r=n^{-1/2}.
$$

**Pointwise comparison.** At every tuning, for $|q|\ge r$,
$$
                    |D(q)-D^0(q)|_{\rm op}\le C d_\beta .           \tag{8}
$$
Indeed (6)'s second bound before taking the positive part gives $D-D^0\ge-Cd_\beta I$ everywhere off zero. Use a single real row at $b=\lfloor\beta^{1/10}\rfloor$, its nonnegative squared residual, then split complex rows and test by translation polynomials concentrated at the frequency. This direction needs no diffuseness or pressure. The same lower holds for $B-B^0$.

The reference $D^0$ has bounded continuous second derivatives. The projection symbol from exterior multiplication by the forward differences has first derivatives $O(1/|q|)$ off zero. These are weak derivatives by cutting out a shrinking ball, and are square integrable in four dimensions. Parseval gives finite sums of $|x|^2|P_{A0,Cx}|^2$ over displacements $x$, proving the claim by absolute convergence. The cube reference $B^0$ is even in each angle by reflection of the real curl projection, since orientation signs disappear on entrywise squaring and the cube averages reflect around a common midplane. Thus $B^0(q)=B^0(0)+O(|q|^2)$, and $\mathbf1^* B^0(0)\mathbf1=c_*$ by row sums.

Convolve the full covariance measures, including atoms, with the tensor product of four nonnegative Fejér kernels of degree $n-1$. For $D-D^0$ or $B-B^0$ the resulting uniform error from zero is at most $C n^4\beta^{-5/8}\log^C(2\beta)=O(d_\beta)$ by DA33.1. All needed lags, including the cube offsets, are within its radius. On any rectangle of coordinate lengths $1/n$ within coordinate distance $1/n$ of the convolution center the kernel has mass at least an absolute constant. Since negative errors everywhere cost $O(d_\beta)$, any lower bound on the excess throughout such a rectangle in a fixed unit direction is at most $C d_\beta$.

First consider $|q|$ above a small fixed constant. Here the modulus in [CC243 §2](critic243.md) can be increased to $C|h|^{4/5}$. On a patch $|q_i|>c>0$, all derivatives through order four in any single transverse angle are uniformly bounded. In the conditional lag series in that angle, the tangent contains $q_i$, so its marginal is bounded and the cone bounds the ratio by $1-c'$ with $c'>0$. In the $i$ direction the derivative is at most $C(1+1/|p|)$, with $p$ the other angles, by CC243 §2. For an increment $h$ in $q_i$, put $u=|h|^{1/5}$. If $|p|\ge u$, use the derivative bound. Otherwise evaluate the increment at transverse displacements $2u,4u,6u,8u$ in one fixed transverse direction. All four are $O(|h|/u)$. Extrapolate to zero with coefficients $4,-6,4,-1$ respectively, with error $O(u^4)$ by the bounded fourth derivative. These line estimates follow on local mollifications of radius less than $u/4$ and then by continuity. Thus on the rectangle the change costs $O(n^{-4/5})=O(d_\beta)$ and the preceding convolution argument gives the upper bound.

For $r\le |q|$ below that fixed constant, use the cube density. In each angle with $|q_i|\ge1/n$ take the interval of length $1/n$ toward zero. For each smaller angle use absolute angles $[0,1/n]$ with the same sign. On this rectangle
$$
                      B(s)\ge (1-C/(nr)^2)B(q).
$$
To verify it, insert the small angles first, keeping a maximal angle fixed. In each such insertion the tangent has magnitude at least $r$. For any cube combination the conditional kernel is the nonnegative constant at $\pi$ plus the positive integral in [SD244 (2)](scalar244.md), by the same even-mark reflection as CC243 §3. Its relative loss from zero to $1/n$ is at most $C/(nr)^2$ since $1-z\ge cr$. Decrease the large angles last by coordinate monotonicity. The reference changes by $O(1/n)$. The rectangle bound on the excess now gives $(1-C/(nr)^2)B(q)\le B^0(q)+O(d_\beta) I$. Here $(nr)^{-2}=1/n$ and $M^{-1}$ is uniformly bounded. This proves (8).

**Inside the remaining cube.** Write $q_*=r\mathbf1_4$. For $0<|q|\le r$ the matrix $B(q)-B(q_*)$ is positive, and its $Q_0$ compression is $O(r^{7/4})=O(d_\beta)$ by CC243 §3, taking exponent $2-1/4$. Also $B(q_*)=B^0(q)+O(d_\beta)$ by (8) and reference evenness. For the Fourier coefficient polynomial $v$ of a unit row put $u=\mathbf1^* M^{-1}v/6$ near zero. Positive-form Cauchy on the scalar and $Q_0$ parts shows that its variance excess is at most
$$
 C d_\beta+C\left[A|u(0)|^2+
   \int_{0<|q|\le r/2}|u|^2(S(q)-S(q_*))\,dq\right],               \tag{9}
$$
where $A$ is the scalar atom. For the annulus between $r/2$ and $r$ use (8) with $r/2$, its proof unchanged up to constants. The atom on $Q_0$ vanishes by CC243. This gives three applications.

* If $\mathbf1^* M^{-1}v=0$ near zero for each row, (9) is $O(d_\beta)$ at **every tuning** for arbitrary supports. This includes sums of traceless cube marks, with no bound needed on an inverse away from the small cube.
* On [SD244 §5](scalar244.md)'s pressure input with $\kappa$ finite the atom vanishes and $S\le\kappa$. Thus $\Delta\le C k(d_\beta+(\kappa-c_*)_+)$. The schedule must make this tend to zero. For example on any $[B,2B]$ with $B\to\infty$, the subset of asymptotic relative measure one with $(\kappa-c_*)_+\le B^{-1/10}$ suffices, by SD244 (5) with its extra inputs. No estimate at the exceptional tunings follows from averaging.
* On the exponential estimate of [SD244 §4](scalar244.md) write $\epsilon=C\beta^{-21/20}\log^C(2\beta)$. At **every tuning**, if the union has at most $N$ faces and $\epsilon\sqrt N=o(1)$, then
$$
             \Delta\le C k\big[d_\beta+(\epsilon\sqrt N)^{1/2}\big].
$$
Indeed multiply $u$ by a smooth even cutoff $\phi(q/r)$ equal to one on $|q|\le r/2$, supported on $|q|\le r$, valued in $[0,1]$. The cutoff times each entry of $M^{-1}$ has Fourier coefficients bounded by $C r^4(1+r|x|)^{-6}$ by rescaling and six integrations by parts. Thus the resulting coefficients have bounded second norm and first norm $O(\sqrt N)$, uniformly as the cube shrinks. They are real by conjugate symmetry. Apply the two exponential bounds there with scalar tilt $s=(\epsilon\sqrt N)^{1/2}$ and average, using $\cosh x\ge1+x^2/2$. The variance is at most $c_*\|\phi u\|_2^2+O(\beta^{-1}+s)$, since the term $\epsilon s\sqrt N$ costs $s$ after division by $s^2$. Use finite truncations and then absolute summability at each coupling. Subtract $S(q_*)\|\phi u\|_2^2$, where $S(q_*)=c_*+O(d_\beta)$, and use scalar monotonicity on the support to bound (9). In particular $N\le\beta^{21/10-\delta}$ allows every $0<\gamma<\min(1/10,\delta/4)$ in §1 for fixed $0<\delta<21/10$.

The coefficient diffuseness condition in §1 still applies to all three conclusions. For example on $N$ different elementary faces, any $k$ orthonormal rows of the discrete real Fourier basis have $a\le\sqrt{2k/N}$. One can take $N$ of order $\beta^2$ and $k$ of order $\beta^{1/50}$ with complete overlap at every tuning under the third input, for example using real cosine rows at odd $N$.

## 6. Falsification and source checks

**Concentration and rank.** A single face in the quadratic reference of CC246 has law $\chi^2_3/4-3/4$, supported above $-3/4$, with variance $3/8$. Total variation from the centered normal of that variance is bounded below by its mass below $-3/4$. The variance test alone cannot give the Gaussian conclusion here. Two normalized averages differing only by the omission of one face have individually small coefficients yet their span contains this direction. This is why the maximum is computed after orthonormalizing. Conversely a small per-row error is insufficient for growing count. In a comparison let $W_i=N_i+B/\sqrt k$ with independent standard normals and one fair exterior sign $B$. The per-row variance excess tends to zero while the sum divided by $\sqrt k$ detects $B$ with probability $\Pr(N_1\le1)$. The total excess is one.

**What could distinguish the edge.** Append to an independent fast observed field a stationary fair sign with one-step conditional mean $e^{-g/m}$ times its starting value. The measured data are identical for $g=1$, $g=1/m$ and $g=0$. For $g>0$ the sign has a simple stationary eigenvalue and all centered survivors in its span retain fraction $e^{-2g\lfloor m\rfloor/m}$ in squared norm over the next $\lfloor m\rfloor$ steps after any wait. For $g=0$ there is another static direction. Thus an all-waits bound on the sign separates these examples. Vanishing of the measured functions and positive loss on phase modulations as in HF246 allow all three. These are controls of the inference outside Wilson theory. In the actual law (2) forces every centered normalized reading in this class with uniformly integrable squares to have vanishing overlap with the entire fixed physical energy band. Indeed the transfer on that band is bounded below by $e^{-L\,\mathrm{wait}/m}$ through physical energy $L$, and the chosen wait can be $o(m)$.

**Sources and checks on method.** Main and open-PR searches for Wilson plaquette total variation, Wilson curl Stein kernel and Wilson conditional decoupling returned no direct version of (1). Compare CC246, NC20 and [HS203](outside203.md), the latter giving a stronger count in its special disjoint-block setting. In CC246 the fixed-direction small-ball calculation survives the squared tilt of a neighboring row in HF246 because the opposite link is still integrated in the interior. The phase test there does not control the unmodulated unit. The compactness proof of CC246 (7) alone supplies no dimension rate. Equation (7) here uses conditional dispersion and a direct matrix second moment.

Xiao Fang and Yuta Koike, [§§2.2–2.3, especially (2.10)](https://arxiv.org/pdf/2001.10917v2#page=14), pair a smoothed Hessian with a Stein-kernel discrepancy in a hyperrectangle bound. Their proof in §2.3 uses the exact kernel identity before bounding the second derivatives. Our identity has the additional vector error $W-Z$ and uses a Gaussian second-moment pairing in Hilbert–Schmidt norm. The Gaussian smoothing estimate and its removal were proved directly above.

A caution from inspecting the correlated Wishart calculation of Ronan Herry, Dominique Malicet and Guillaume Poly, [arXiv version 3, §2.5, p. 18](https://arxiv.org/pdf/2303.02628v3#page=18). A lower $\Gamma\ge A>0$ gives $(\det\Gamma)^{-q}\le(\det A)^{-q}$ for $q>0$. A bound on the left alone therefore does not give the desired bound on the right. Even $\Gamma=I$, $A=\operatorname{diag}(s,1,\ldots,1)$ with $s\downarrow0$ demonstrates the issue with that implication. This observation concerns the displayed comparison only. The conditional variance argument in (7) bounds the lower tail of the needed matrix itself.

For clarity one can repair the inference in the **centered Gaussian, fixed column count** setting separately. Suppose $B_n$ has jointly centered Gaussian entries, $p$ columns fixed, and $B_n^tB_n\to\Sigma_*>0$ in probability. For any unit $v$, $|B_n v|^2$ has law $\sum_j\ell_j Z_j^2$ with independent standard normals, $\ell_j\ge0$. Uniformly over $v$ the sum of weights is bounded above, eventually bounded below by $c>0$, and their maximum tends to zero. Indeed convergence of the matrices gives concentration at the corresponding bounded positive target even for varying $v$. The second moment is at most three times the squared mean, so Cauchy on the event above half the mean first gives bounded means by tightness. Jensen with normalized weights bounds every fixed moment, hence the variance $2\sum\ell_j^2$ vanishes. For any small fixed $d>0$ the eventual Laplace transform is bounded by $(1+2td)^{-c/(2d)}$ for $t\ge0$ by concavity of $\log(1+2t\ell)$ on $[0,d]$. At $t=1/x$ this gives $\Pr(|B_nv|^2\le x)\le C_d x^{c/(2d)}$ on $0<x<1$. On $\|B_n\|\le x^{-1/2}$ a sphere net of mesh $x$ and size $(3/x)^p$ sees a value $\le4x$ if the minimum squared singular value is $\le x$. The complementary probability has arbitrary fixed power decay by the column moments. Choose $d$ small for each desired inverse moment and integrate the resulting tail. This proves eventual bounded inverse determinant moments there. It gives no Wilson estimate and the net loses growing dimension.

**Decision.** Under the stated inputs exclude the diffuse growing families of §§1 and 5 as nonconstant buffered measurements. At an exceptional coupling estimate the absolute integrated excess and atom in (9) for the orthonormalized family, or exhibit a surviving direction outside these hypotheses. A surviving reading must still discriminate a static component from low positive energies. The full after-wait bound, a simple unselected vacuum and a nontrivial interacting match remain open. [Finite diagnostics](critic247.py) check the relative curl, the second integration by parts, the small-angle estimate, extrapolation and the comparison controls. No independent or formal verification.
