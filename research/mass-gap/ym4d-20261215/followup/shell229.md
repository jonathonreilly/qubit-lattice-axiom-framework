# SH229. A subarea bound for Wilson shell prediction and an unselected vacuum test

27 December 2026 UTC. Same-lineage working argument at ec69895c5318d06b245b083f5a313672ada87059. Use probability Haar on SU(2), plaquette cost $\beta(1-\operatorname{Tr}U_p/2)$ in four dimensions, $\beta\ge2$. The spectral input in §1 is the working axial heat bound [SH170i (2)](heat170i.md) including its dependencies. The added volume-first assumptions in §§2–3 are those of [MT200 §§1–4](match200.md). None of these inputs is independently verified here.

## 1. A collar and its endpoints

Write $S_r$ for all tangential links on the cubical surface $\|x\|_\infty=r$, $X$ for all links of the closed inner cube, and $Y$ for any collection of links on or outside $S_{r+d}$, both endpoints there. Take any infinite Wilson DLR law, including mixtures. For the joint law $P$ of $X,Y$ and product $Q$ of the actual marginals, the claim for large integer $r$ is
$$
 \log\int (dP/dQ)^2\,dQ
 \ \le\ C r^3\{\beta b/r+\beta j/b+\log(1+\beta) j^{-3/14}\},
 \qquad 4\le j\le b\le\min(r/4,d),\quad j\ \text{even}.              \tag{1}
$$
Here $b$ is an integer. In particular with $b=\lfloor r^{17/20}\rfloor$, $j=2\lfloor r^{7/10}/2\rfloor$ and $d\ge b$ the log second moment is at most $C\beta r^{57/20}$. At logarithmic running this is $o(r^3)$. [AS140 (1)](area140m.md) has an area cost uniform even in very large coupling and a stronger small Schatten exponent at fixed aspect. Its area bound is preferable at large $\beta$. No pointwise ratio estimate at the new scale follows from (1).

By the Wilson separation of [MA60 §1](match60.md), the prediction factors through $S_r$ and $S_{r+b}$. This also follows directly because a square cannot contain both a strictly inner and a strictly outer vertex across one surface. The other conditional maps are contractions in the actual marginal second norms. It suffices to bound the squared Hilbert–Schmidt norm between those two surfaces, including the constant.

Write $x,y$ for their tangential records, $dx,dy$ for probability product Haar. In closed annulus $r\le \|z\|_\infty\le r+b$ use all squares lying there, including the two surface actions. Integrate its remaining links to give $W(x,y)$. The joint density is proportional to
$$
                        a(x) W(x,y)c(y).
$$
Condition on all links outside the list of links with both endpoints in the closed outer cube. Tangential links are integrated inside that cube. Squares assigned to the inside of $S_r$ touch only $x$ of the annulus and give $a$ by integration. Squares going outside touch only $y$ and give the exterior factor. Integrating the conditionals with their own normalizers preserves $a,W$ and replaces the last factor by a positive mixture. This works without conditional uniqueness in infinite regions.

### Eight ordinary transfers

On each signed face use the tube with normal level $r,\ldots,r+b$ and three tangential coordinates in $[-r+1,r-2]$, a cube of even side $s=2r-2$ in sites. The eight vertex sets are disjoint. Keep all ordinary squares internal to each tube, add the tangential periodic wrap links and missing squares to give a periodic spatial cylinder, with both endpoint spatial actions at half strength. At each end identify the original nonwrapping links of the tube with their surface values. Integrate new wrap links at those ends against Haar as well. In the rest of the annulus keep squares wholly outside all tubes. Delete the mixed ones.

The cost of the changes **other than** halving is $O(\beta br^2)$ in log weight. Indeed squares touching a tube vertex and a vertex off that tube must be within one tangential step of a lateral side. Beyond each normal end above an interior tangential site one has already left the annulus. Each transverse layer has $O(r^2)$ such side sites, including wrap sites. Each changed face costs at most $2\beta$, and all new links can first be adjoined with Haar mass one. Pure original end squares in each tube are halved by moving their missing halves into $a,c$, exactly. After the cut, the remaining non-tube integral can depend on $O(r^2)$ inner surface links outside the tube end lists. Freeze **that argument of this remaining factor alone** at identity at additional log cost $O(\beta r^2)$ by counting incident squares. Keep its dependence on the outer links in $c$. The volume of the rest of the annulus, possibly $O(b^2r^2)$, is never paid. All unused original links have Haar integral one.

Thus up to constant scale, the joint density can be replaced within pointwise factors $\exp(\pm C\beta br^2)$ by
$$
                A(x) K(x,y) B(y),\qquad
 K=\bigotimes_{\ell=1}^8 R_s^b                                      \tag{2}
$$
with endpoint integrations and unused coordinates as just described. Here $R_s=T_s/\|T_s\|$ is the ordinary positive transfer with **both** spatial half weights and temporal links integrated. The Perron divisions are scalar and cancel in normalizing the joint density. On the full row Haar space this kernel vanishes on the nonphysical subspace, in the sense of operator action. Endpoint projections by integrating wrap variables and unused coordinates have norm one. There is no claim that the two surface marginals are Perron distributions. The effects of independent positive endpoint factors must still be charged.

### Normalizing before spectral comparison

Let $\tilde P$ be the probability in (2), $u,v$ its marginal densities relative to Haar. A log error $\delta$ in unnormalized weight gives at most $2\delta$ after normalization and the same on either marginal. The integral of squared joint density divided by the product of marginal densities therefore changes by at most $\exp(8\delta)$.

For clarity an elementary estimate for an arbitrary endpoint tilt avoids any smoothness assumption on $A,B$. Put $D=C\beta r^3$. Before and after endpoint integration, the kernel $K$ lies between $e^{-D}$ and $e^D$. In fact varying the first or last row of the normalized powered kernel changes only one step at each end, with log oscillation $O(\beta s^3)$ since each touched square has bounded cost. Its full row operator norm is one, between the infimum and supremum of its positive kernel by testing the constant and using Haar mass one. Apply this before averaging endpoint wraps and taking the product. The factors $A,B$ can each be scaled to lie in $[e^{-D},1]$ upon increasing the absolute constant. Changes of boundary links affect only $O(r^3)$ faces including the shifted halves, and this comparison survives integration and positive mixing. This also applies to the remaining factor at the frozen inner argument. Hence on conjugating the tilted prediction to Haar, its kernel is
$$
       \frac{A(x) K(x,y) B(y)}{Z\sqrt{u(x)v(y)}} ,
$$
whose exterior multiplication operators cost at most $e^{C D}$ together, including $Z^{-1}$. Its singular numbers $t_i$ satisfy
$$
      t_i\le1,\qquad t_i\le e^{C D}s_i\!\left((R_s^b)^{\otimes8}\right).
$$
The first uses conditional Jensen in **its own** marginals. The second follows by applying the bounded factors to each rank approximation. In particular with $q=j/b$,
$$
      \sum_i t_i^2\le \sum_i t_i^q
      \le e^{C Dq}\big(\operatorname{Tr} R_s^j\big)^8 .              \tag{3}
$$
This is a sum of powers, so no norm triangle inequality below exponent one is needed. The small exponent acts on the endpoint penalty. It does not act on the pointwise error in (2).

Use $s^{-3}\log\operatorname{Tr}R_s^j\le C\log(1+\beta)j^{-3/14}+C\beta j/s$. To see the finite-side error directly, tile a large periodic spatial side by $s$-cubes, delete the wrapping plaquettes of the separate cubes and put back the large-cube ones. At time period $l$ this costs $C\beta l/s$ per spatial vertex in log partition. Divide by $l$ and take $l\to\infty$ at each volume to compare the log Perron values per vertex, then subtract at period $j$. Take the large spatial side to infinity and use [SH170i (2)](heat170i.md), whose exponent exceeds $3/14$. This proves (1) by (3). All constants are independent of the original DLR law. The argument uses none of the smallness conjectures for physical-time heat.

### A stronger bound for a full collar

When $d\ge r$, one can take $b=\lfloor r^{14/17}\rfloor$, $L=\lfloor r/b\rfloor$ and obtain for the actual prediction singular numbers, constant included,
$$
                 \log\sum_i s_i^{2/L}\le C\beta r^{48/17}.          \tag{3a}
$$
This time the fractional power acts on the **whole** endpoint cost, and the interior operators are estimated in second norm before multiplying. The geometry and normalization are important.

Let $f$ denote the infinite-volume log partition per vertex of the pure Wilson model at the specified $\beta$. A free rectangular box with side counts $n_1,\ldots,n_4$ has log partition $f\prod n_i$ up to $C\beta\sum_i\prod_{j\ne i}n_j$. Indeed tile a common large torus by these boxes and count the crossing squares omitted. The same comparison between any two cube sizes via a common multiple gives existence of $f$ and $|f|\le12\beta$. For a periodic spatial tube of side $s$ it follows by sending its length to infinity that $|\log\|T_s\|-f s^3|\le C\beta s^2$.

Take $L$ consecutive annuli of width $b$, beginning at $r$. At radius $R=r+ib$ let $W_i$ be the previously defined integrated annulus kernel but now use **half** actions on pure surface plaquettes at both ends. Put $V_i=|B_{R+b}|-|B_R|$ for the difference of the closed cube vertex counts. I claim
$$
 \log\|e^{-f V_i} W_i\|_{\rm HS}
       \le C\beta b r^2+C\log(1+\beta)r^3 b^{-3/14}.                \tag{3b}
$$
Norms here use endpoint Haar. Repeat the eight-tube comparison at radius $R$ with the following accounting. The tube end weights now agree directly, up to the added wraps. Their product kernel has second norm at most
$\|T_s\|^{8b}(\operatorname{Tr}R_s^{2b})^4$,
$s=2R-2$, by contraction of endpoint integration. For the other vertices partition each coordinate into
$$
 [-R-b,-R],\quad[-R+1,R-2],\quad\{R-1\},\quad[R,R+b].
$$
Keep rectangles having at least one outer interval and at least two coordinates outside the long central interval. These are exactly the remaining annulus vertices. Every such rectangle has two side lengths at most $b+1$, hence total boundary size over these finitely many rectangles is $O(br^2)$. Discard couplings between them for an upper bound. Conditioning on their exposed end links and halving the exposed end squares changes the free rectangle partition by at most a factor $e^{C\beta b r^2}$ altogether. Indeed the exposed links lie in coordinate faces of the rectangles, and varying all of them affects only a bounded number of squares per link. If an interval has length one the same boundary count covers its whole rectangle. Unused links integrate out. Thus the remaining pointwise factor costs at most $f$ times its vertex count in the logarithm, plus $C\beta b r^2$. The eight tube contributions count $8bs^3$ vertices, omitting their starting layer. The discrepancy with $V_i$ after adding the remainder is the $O(r^2)$ remaining inner surface vertices. This proves (3b) by the finite heat bound above.

On multiplying, the intermediate surface halves recombine, with Haar integration on each interface. Write $R'=r+Lb$. Conjugated to Haar, the actual joint prediction between the two extreme surfaces is the product of these normalized kernels with endpoint multipliers whose combined operator cost is at most $e^{C\beta r^3}$. To verify the scalar part, the integral of the unscaled product differs from the free partition ratio for $B_{R'}$ against $B_r$ by factors at most $e^{C\beta r^3}$. In that ratio the inner cube contributes its normalized surface law, whose log density is bounded by $C\beta r^3$ by varying the surface links. Half weights at the two ends also cost at most this order. Apply the rectangle comparison to the two cubes to cancel $f\sum V_i$. Adding the actual endpoint tilts scaled as before costs at most $e^{C\beta r^3}$. The resulting two marginal densities and their reciprocals have the same bound by local oscillation. No such penalty is taken at an intermediate radius.

For a product of $L$ compact kernels $D_i$ the sum of singular numbers to power $2/L$ is at most $\prod_i\|D_i\|_{\rm HS}^{2/L}$. Indeed exterior powers bound products of the largest $k$ singular numbers by the product of those bounds on the factors for every $k$. After logs the sums of positive parts above every common threshold satisfy the same comparison, by maximizing over $k$. Integrating against $(2/L)^2 e^{2t/L}\,dt$ in the threshold $t$ gives the comparison of power sums, with zero singular numbers omitted. Apply ordinary Hölder to the sequences of the factors. The exterior multipliers cost only $e^{C\beta r^3/L}$ after this power. Apply (3b) and the contractions from the larger records to conclude (3a), since $b/r$, $1/L$ and $b^{-3/14}$ are all of order $r^{-3/17}$. In particular this gives a subarea log second moment on full collars even with the constant and arbitrary mixtures retained.

## 2. A single replicated integral

Now use the unselected volume-first law at each inverse spacing $m\to\infty$, stationary time on ordinary periodic spatial sides before the local spatial limit at fixed $\beta_m\asymp\log m$. The actual stationary crossing uses both spatial half weights and temporal integrations before its own Perron division. Import the same-law symmetries, positive transfers and cones of MT200. Let $R$ be its normalized reflected time transfer, $R[1]=[1]$.

For each fixed integer $K\ge2$ take $r=\lceil Km\rceil$ and two closed cubes of radius $r$ in lattice coordinates, mirror images with near faces separated by $n=2\lceil K^2m/2\rceil$ time steps. Identify the second boundary with the first by time reflection including reversed link orientations. With $x,y$ the two tangential boundaries, write $\pi$ for their common law, $k(x,y)$ for their joint density against $\pi^2$. Let $Q_0$ here denote the conditional operator with kernel $k-1$ on $L^2(\pi)$. This operator is positive by the reflected representation, and its norm $\Lambda_{m,K}$ is exactly
$$
 \sup_{\substack{F\ {\rm centered},\ \|F\|_{\rm raw}\le1\\
                  F\ {\rm in\ one\ full\ cube}}}
        \langle[F],R^n[F]\rangle .                                 \tag{4}
$$
Place the first cube with its near face at time zero. Integrating its interior given the boundary preserves the pairing with every exterior test, including the reflected partner. The map contracts the raw norm and contains all boundary readings. Independent vertex gauge averaging on disjoint cubes preserves the pairing and contracts the norm, so the supremum is unchanged on gauge invariants. Replacing a whole product this way requires only its own norm bound.

Choose $p=\lceil\beta_m r^{48/17}\rceil$. Use $x_{2p+1}=x_1$ and form
$$
 Z_{m,K}=\int\prod_{i=1}^{2p} k(x_i,x_{i+1}) \prod_{i=1}^{2p}\pi(dx_i)-1
       =\operatorname{Tr}Q_0^{2p}.
$$
Only one constant is removed. The intervening arguments are shared around the entire cycle. The kernel uses true integrated joint probabilities divided by true marginals. Iteration is an artificial conditional operation with no assigned physical time. By (3a), since $d=n\ge r$, and the spectral theorem
$$
 \Lambda_{m,K}^{2p}\le Z_{m,K}
       \le \exp(C\beta_m r^{48/17})\,\Lambda_{m,K}^{2p-2}.            \tag{5}
$$
A direct draw of independent boundary records in this integral can be extremely costly. Even with exact likelihood access, the crude bound $k\le e^{C\beta_m r^3}$ from conditioning one surface gives only an $e^{4Cp\beta_m r^3}/(\eta^2\zeta)$ sufficient independent sample count rounded up at additive tolerance $\eta$ and failure probability $\zeta$. No relative approximation of the subtracted one is assumed.

## 3. What the integral distinguishes

Use [MA63 §4](match63.md)'s all-family buffered Gram completion at one fixed free ultralimit $\omega$. Include **all** sequences of gauge-invariant local future readings of uniformly bounded raw second norm in fixed physical boxes after a fixed strictly positive physical buffer, including products obeying these requirements. Bounds can vary by sequence. This space need not be separable. Strong continuity uses the buffer and cones exactly as there, without an ergodic selection. Write $g$ for the bottom of $H$ on the constant's orthogonal complement, zero if it contains an invariant and $+\infty$ if empty. Put
$$
           z_K=\lim_\omega Z_{m,K}^{1/(2p)},\qquad
           \lambda_K=\lim_\omega\Lambda_{m,K}.
$$
Then
$$
 \boxed{\quad g=\lim_{K\to\infty}-K^{-2}\log z_K .\quad}             \tag{6}
$$
The vacuum is simple if and only if $\liminf_{K\to\infty} z_K<1$. In fact simplicity gives $z_K=O(K^{-2})$, while an extra invariant forces $z_K\ge1-O(K^{-2})$. Positive $z_K$ for some fixed $K$ is equivalent to a nonzero complement.

For (6), (5) gives $\lambda_K\le z_K\le e^{C/2}\lambda_K$ even at zero. Near optimizers of (4) with any physical buffer $0<a<K^2/2$ give $\lambda_K\le e^{-g(K^2-2a)}$ by testing their buffered vectors. Let $a\downarrow0$. Conversely if $g<\infty$ and $E>g$, some centered generator has squared weight $w>0$ below $E$ by totality, after scaling to raw norm at most one. Its entire support, including its buffer, fits the comparison box after spatial translation for every sufficiently large $K$. Thus $\lambda_K\ge w e^{-EK^2}$, proving (6).

By [MT200 (6a)](match200.md), the squared limiting projection of each centered generator onto the kernel equals the limit of $\|\Pi F_m\|_2^2$ for the raw joint-invariant projection $\Pi$ at that cutoff. The positive part at lag $n$ is at most $C/K^2$ in (4), by applying the single-box estimate with width $O(Km)$ and $n/(Km)\asymp K$. If the vacuum is simple, even near optimizers have vanishing invariant part by adding a fixed forward buffer. This gives the first bound.

Otherwise choose a centered raw unit family in boxes of physical width $D$ with $\lim_\omega\|\Pi F_m\|_2^2=\alpha>0$. Average its spatial translates on a three-dimensional grid of pitch $\lceil 4(D+1)m\rceil$ fitting the larger cube. The invariant projection stays unchanged. The raw squared error about that projection is $O_D(K^{-2})$. Indeed for offset of grid maximum norm $l\ge1$, reflect across a separating axial plane in a maximizing coordinate. The two positive parts cost $O((1+l)^{-2})$ together by reflected Cauchy with half the separating gap on each side and MT200 in this axis. The zero contribution equals the pairing of the invariant projections by raw averaging as in MT200. There are $O(l^2)$ offsets per shell and order $K^3$ grid points for fixed $D$. Normalize the average by its raw norm. Its zero part alone gives $\lambda_K\ge\alpha/(\alpha+C_D K^{-2})$. This argument uses no lower probability of a label. The same vacuum dichotomy holds with $\limsup_m$ in place of $\lim_\omega$ when testing simplicity on **every** such completion, by choosing an ultralimit witnessing any offending fixed-box family.

### Removing every invariant from the nontriviality test

Keep the same boundary and lag, and write $k_a$ for its pair density at separation $a$. Use the cyclic integral with $k_n-k_{2n}$ at **every** edge, with no final subtraction. Denote its $2p$-th root after the same ultralimit by $z_K^+$. Each factor uses the same marginal. The integrand need not be positive pointwise, but the operator is positive because its form is
$$
                   \langle[F],(R^n-R^{2n})[F]\rangle .
$$
It is below the centered first operator in form order. Its norm is the supremum of this difference on the same raw ball by the same boundary projection at both lags. Thus (5) holds with this operator's norm and its cycle. No vacuum simplicity is needed.

With $g_+=\inf\operatorname{spec}(H|_{(\ker H)^\perp})$ and the same empty convention,
$$
                 g_+=\lim_{K\to\infty}-K^{-2}\log z_K^+ .
$$
The upper on the norm follows as in (6) since after adding a small buffer $a$, the tested multiplier $e^{-(K^2-2a)H}(1-e^{-K^2H})$ vanishes on the whole kernel. If $g_+<E<\infty$, totality gives a raw-normalized generator with positive weight $w$ in $[\epsilon,E]$ for some $\epsilon>0$. The norm is at least $w e^{-K^2E}(1-e^{-K^2\epsilon})$ for all sufficiently large $K$. In particular a positive $z_K^+$ at one fixed $K$ is equivalent to a nonstatic vector. Positivity of $z_K$ alone would permit a purely invariant complement. A strict upper on $z_K$ along unbounded $K$ and a nonzero $z_K^+$ at one $K$ are separate open obligations. A nonstatic vector chosen from this entire raw-normalized class may have no uniformly bounded representative with controlled products.

For an exact check on two independent fair signs, one static and one at persistence $e^{-\mu/m}$ with $\mu>0$, the four multiplier differences are $0,0,x(1-x),x(1-x)$ with $x=e^{-\mu n/m}$. Thus the positive cycle root is $2^{1/(2p)}x(1-x)$ even though the original centered root is at least one. This also explains why differencing the traces after taking the powers would implement a different finite test.

## 4. Controls and decision

A reversible fair sign with persistence $\exp(-\mu/m)$ has $Z^{1/(2p)}=\exp(-\mu n/m)$. A second independent fair sign with persistence one forces this root to be at least one. Countably many independent positive rates descending to zero would give infinite trace. For a finite-trace gapless control take the single-coordinate readings of a stationary centered Gaussian process of covariance $(1+|t|)^{-2}=\int_0^\infty E e^{-E}e^{-E|t|}\,dE$. This is a mixture of positive covariance kernels by integrating the stationary Ornstein–Uhlenbeck covariances, and has positive energy down to zero. At lag $K^2$ the pair correlation is $(1+K^2)^{-2}$, so the centered conditional eigenvalues are $(1+K^2)^{-2j}$, $j\ge1$. Expand the conditional Gaussian generating function $E[\exp(tY-t^2/2)\mid X]=\exp(t\rho X-t^2\rho^2/2)$ with $\rho$ the correlation. The coefficient polynomials are complete since orthogonality forces a zero Gaussian-weighted Fourier transform by analytic continuation. The root tends to $(1+K^2)^{-2}$ at fixed $K$ as $p$ grows, with zero rate in (6). This last control tests the scalar calculation only. A tiny coefficient $e^{-m}$ multiplying a gapless spectral term in one fixed return can disappear at fixed physical lags and dominate after late waits. The proof of (6) permits all normalized directions **in its completion** after any earlier physical waits by spectral calculus. It gives no uniform cutoff estimate after division by vanishing norms, or for raw norms growing through refinement.

**Next test.** On the same logarithmic calibration, seek $z_K\le1-\delta$ for some fixed $\delta>0$ on an unbounded sequence of integers $K$. This suffices for the unselected vacuum on the stated completion. A positive finite exponential rate in (6) would also establish nontriviality and a positive spectral edge there. Even then one must identify a total interacting field system and physical calibration. Neither the strict bound nor a nonzero Wilson lower at fixed $K$ follows from (1).

[Finite self-checks](shell229.py) examine changed squares, nonsymmetric endpoint weights and cycle identification. Additional checks examine the remainder volume, side count and product inequality. None tests the imported heat estimate or the continuum hypothesis.

**Search.** Checked MA60, AS140, RS117, MT200, SH170i, TS228 and GA30. Default-branch code and open PR queries for Wilson shell maximal correlation, Wilson shell replica and Wilson shell Hilbert Schmidt found no corresponding proof in the displayed material. Open #10114 was returned for the second query. No input used. External searches for maximal correlation operators and Wilson likelihoods returned the classical Hirschfeld–Gebelein–Rényi comparison. The norm identity and power bounds here are direct. No external theorem or empirical premise imported.
