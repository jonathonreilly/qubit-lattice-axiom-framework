# SP33. A common comparison of the normalized Wilson transfer with symmetric powers

16 December 2026 UTC. Working argument for the supplied isotropic four-dimensional SU(2) lattice. Conditional on the actual Wilson inputs of [RP33](pairs33.md) and the positive spatial transfer and disk bounds of [GA30](activation30.md). No seed. The statement controls **all coefficient tensors** in two specified subspaces. It uses one field at increasing product degree. It leaves the omitted scalar directions, matching, vacuum uniqueness and the physical gap open.

## 1. The two subspaces

Use the growing smooth packet of [AR30 §1](array30.md), including its exponents and margins. Thus $\lambda=\sqrt\beta$, $0<\varepsilon<1/2$, $m\to\infty$ dyadic, $m\le\lambda^{1/2-\varepsilon}$, $H$ the dyadic floor of $m\lambda^{\varepsilon/8}$, $k\varepsilon/16>2$. Use the stationary Perron law on the even spatial torus $n=DmN$, $n\ge1024\lceil\sqrt\lambda\rceil_{\rm dyadic}$, with $D$ a sufficiently large fixed integer. Write
$$
 J=\log(2\lambda),\qquad 1\le h\le c_\varepsilon J/\log J,\qquad L=\lfloor N/J^4\rfloor,\qquad q=12 .
$$
Here $c_\varepsilon>0$ is sufficiently small. The constants below may depend on the profile and $\varepsilon$. All errors are uniform in $N$ in this range, **without an upper bound on the spatial volume**. In particular $N\ge c_D\lambda^\varepsilon$, $L\gg J^2$ and $Dm L\gg H$.

Let $F$ be the centered past probability mark on $[-m,-1]$, with private noise already integrated out, and $U_i$ a one-link spatial translation. For a finite set $X$ of $h$ distinct points of $\Lambda=(\mathbb Z/N)^3$, translate each chosen mark by $Dm x$ for $x\in X$. Take the product on the actual field, subtract its actual mean, then take conditional expectation on the zero slice. Call this column $v_X$ and denote the synthesis by $Q$. All columns are gauge invariant and flat-sign neutral. We consider two versions.

* **Fine differences.** Use the mark $SF$ at each point, with $S=\prod_{i=1}^3[(I-U_i^m)/2]^q$. Keep all unordered $X$ separated by at least $L$ in **each** cyclic coordinate. All their complex coefficients are free. Simultaneous coarse translations preserve this space. The total coarse constant is included. The stencil does remove the zero fine frequency of each individual leg.
* **Original marks, restricted coefficients.** Use $F$ itself. Partition each coordinate circle into consecutive blocks of $w=\lceil J^2\rceil$ grid sites, discarding a final incomplete block. Keep unordered sets of $h$ product boxes whose coordinate blocks are at cyclic distance at least $L$ from each other in every axis, minimum over sites. Use every choice of one point per box. For each fixed collection of boxes, restrict the coefficients to the tensor product of the orthogonal complements of the polynomials of degree $<q$ on the $3h$ individual intervals. Write $P$ for this orthogonal projection, or the identity in the first version. There is no permutation multiplicity. Order the boxes deterministically inside a collection.

For both versions the coefficient dimension divided by $\binom{N^3}{h}$ tends to one. Indeed independent uniform points lose $O(h^2(L+2w)/N+hw/N)$ to separation and incomplete blocks, before conditioning on distinctness, which has probability $1-o(1)$. In the second version each retained box collection keeps fraction $(1-q/w)^{3h}=1-o(1)$. This dimension statement is relative only to the degree-$h$ packet labels. The second space omits the constant coefficient and other moments in each interval. It supplies no small operator error for deleting those directions from an arbitrary input.

## 2. The reference and the estimate

For displacement $z\in\mathbb Z^3$ and integer $s\ge0$, let $B_s(z)$ be the centered probability covariance in the **infinite-lattice Gaussian** reference of AR30 between the past packet and its reflection $t\mapsto s-t$ displaced by $z$ links. If $c_s(z)$ is their one-color covariance and $v_m$ the one-color variance, then
$$
 B_s(z)=\tfrac14\left[((1+2v_m)^2-4c_s(z)^2)^{-3/2}-(1+2v_m)^{-3}\right].
$$
For the first version apply $S$ to each endpoint of this kernel. For the second leave it unchanged. Denote the resulting kernel by $B_s^*$. Use the periodized matrix
$$
 \Gamma_s(x,y)=\sum_{a\in\mathbb Z^3} B_s^*(Dm(y-x+Na)).
$$
Periodize the covariance **after** the radial channel. This is a comparison matrix, not an assertion that periodization commutes with that channel. On the retained sets let
$$
 K_s(X,Y)=\operatorname{per}[\Gamma_s(x,y)]_{x\in X,y\in Y}.
$$
The permanent sums products over all bijections with coefficient one. It is the compression of $\Gamma_s^{\otimes h}$ to the isometric symmetric vectors $(h!)^{-1/2}\sum_\pi e_{x_{\pi(1)}}\otimes\cdots\otimes e_{x_{\pi(h)}}$. Keep **the same** isometry and projection for every $s$.

With $\mathcal R$ the positive transfer divided by its Perron top, write $G_s=Q^*\mathcal R^s Q$. There exist $a>0$, $b_0>0$, and $0<\rho<1$ independent of $h,n,\lambda$ such that eventually on the retained coefficient space
$$
 \sup_{s\in\mathbb Z_{\ge0}}\|P(G_s-K_s)P\|_{\rm op}\le\lambda^{-a},
 \quad PG_0P\ge b_0^h P,
 \quad PG_mP\le(\rho^h+\lambda^{-a})PG_0P.                 \tag{SP33.1}
$$
We allow decreasing $a$ between estimates. In particular for $u=QPv\ne0$, writing $E=-\log\mathcal R$ on positive spectrum, any fixed $0<\alpha<-\log\rho$ gives
$$
 \frac{\|1_{\{mE\le\alpha h\}}u\|^2}{\|u\|^2}
 \le e^{\alpha h}(\rho^h+\lambda^{-a}).                    \tag{SP33.2}
$$
This vanishes for growing $h$. For **all** these degrees, including $h=1$, the squared response at $t\ge7r$ tends to zero uniformly, where $r$ is AR30's dyadic floor of $m\lambda^{\varepsilon/16}$. The result compares compressed transfer powers. There is no claim that compression commutes with taking powers.

## 3. One-leg bounds

The second Green difference bound and $\ell^1$ mass $O(m^2)$ give
$$
 |c_s(z)|\le C(1+|z|_\infty/m+s/m)^{-4}.
$$
At short distances use the bounded variances. The radial expansion starts with the square, so the exponent is eight for $B_s$ and $B_s^*$, with another fixed constant for the bounded shifts. In particular periodization adds at most $C(m/n)^8$ beyond any nearest lift, and
$$
 |\Gamma_s(x,y)|\le C(1+\operatorname{dist}_\infty(x,y))^{-8},
 \qquad \|\Gamma_s\|\le C(1+s/m)^{-5}.
$$
The second estimate sums the full infinite grid. For either version the infinite diagonal at $s=0$ and its drop from $0$ to $m$ have strictly positive lower limits. Here is the sign check with the actual reflection. In the lattice recurrence of [EX30 §5](exterior30.md), the positive time distance is $s+|t_1|+|t_2|$ for the two past times $t_1,t_2<0$. The temporal weight becomes the square of the past Laplace sum. The spatial multiplier is the squared transform of the spatial profile times $(h_1+h_2)/\sqrt{u(u+4)}$, where $h_i=4\sin^2(p_i/2)$ and $u=\sum h_i$. The lag adds $e^{-s\omega(p)}$, $\omega=2\operatorname{asinh}(\sqrt u/2)$. Thus $c_s$ is the spatial Fourier transform of a positive measure with this Laplace factor. For $B_s$ take the positive sum of its even convolutions in momentum and energy. For $B_s^*$ also multiply by $\prod_i\sin^{2q}(m p_i/2)$ in the first version, at the **total** momentum of the convolution.

The first (twofold) convolution already suffices. In scaled momenta $m p$ take two small open boxes away from the vanishing axes with nonzero bump transforms and with their sums away from the stencil zeros. Each has one-color mass bounded below by the Riemann sum in AR30 §6, with the reflected time factor just described. There $1-e^{-m(\omega+\omega')}$ is bounded below. The first coefficient is bounded below since $v_m$ is bounded. This proves both diagonal assertions. It also shows $0\le\Gamma_s\le\Gamma_0$ by positivity of the spatial Fourier series sampled on the coarse torus (absolute summability). Off-diagonal row sums and nontrivial diagonal images are $O(D^{-8})$ by the same decay. Fix $D$ large enough. There are constants $c,C>0$ with
$$
 c I\le\Gamma_0\le C I,\qquad \Gamma_m\le\rho\Gamma_0,\quad 0<\rho<1 .
$$
The tensor order, isometry and compression give $PK_0P\ge c^h P$ and $PK_mP\le\rho^h PK_0P$.

## 4. The entry comparison needs actual pairing

First omit the final product centering in $Q$, writing $G'_s$ for that matrix. By the Markov property a matrix entry is an expectation of two products with the second time-reflected at the indicated lag. For any fixed choices in the endpoint stencils, color pairing is **not** prescribed by the coefficient indices. Match all possible close partners first, as in [RP33](pairs33.md), then match the remainder arbitrarily. One can fix a matching before expanding the stencils by taking all coarse partners within spatial distance $H/32$ in links, unique on both sides. All other potential pairings outside that list have distance $>H/64$ even after the shifts. A listed pair that is far after shifting simply uses the two smaller trees in RP33. For arbitrary leftover matches use the separate boxes there. Within each side the starts are separated by much more than $H$.

The error to this product of Gaussian pair expectations is $O(h\lambda^{-\varepsilon})$ since the absolute coefficient sum of every stencil is one. Restoring the other permutations costs at most $h! C^h(m/H)^8$ because each contains at least one unlisted, far pairing or a far leftover. Replacing the nearest lifts by the periodized entries costs at most $h! h C^h(m/n)^8$ by telescoping. Near a cyclic tie one can choose the lift before the bounded stencil shifts, paying the same tail. Thus
$$
 \sup_{X,Y,s}|(G'_s-K_s)(X,Y)|\le h! C^h\lambda^{-\varepsilon}. \tag{SP33.3}
$$
This also controls $G_s-K_s$ up to a factor two. At fixed cutoff send $s\to\infty$ in the preceding estimate. The finite Wilson transfer has simple Perron top, the reference goes to zero and the limit of $G'_s$ is precisely the product of the two means. This subtraction would otherwise be a potentially large rank-one matrix. Entrywise smallness alone would still cost a factor of order $N^{3h}$.

## 5. A product of spatial bounds that is summable in every free index

Use the full projected array $P(G_s-K_s)P$ indexed by sites even in the second version. The $\ell^1$ norm of a row or column of each one-dimensional projection is at most $\sqrt w$ by Cauchy, so expanding both ends costs at most $w^{3h}$. In the first version put $w=1$ for the estimates in this section. Write
$$
 d_{i,y}=\min\{L,\ \min_{x\in X}\operatorname{dist}_{\mathbb Z/N}(y_i,x_i)\},\qquad
 B_{i,y}=1+d_{i,y}/w .
$$
The key comparison, for some fixed $C$, is
$$
 |(P G_s P)_{X,Y}|\le (Cw^3)^h\prod_{i,y} B_{i,y}^{-4}.        \tag{SP33.4}
$$

Here are details of the simultaneous displacement. Fix an axis $i$ and temporarily use $G'_s$. Expand the left endpoint and all right coordinates except the $i$ coordinates of those $y$ with $d_{i,y}\ge 1024w$. Such a $y$ has a free shift inside a block of length $w$ in the second version, or a stencil of length $qm$ in links in the first. Freeze its anchor at the block start or at its original site. The other occupied coordinates in this axis are now fixed. In the block version, insert slabs of width $m$ at the resulting grid positions, grouping equal positions. In the stencil version use common width $(q+1)m$ from the grid origin, grouping equal origins. In both cases take $D$ large enough that distinct slabs have grid separation at least ten widths. The closest neighbor to an active right slab is at least $Dm\,d_{i,y}/2$ away in links, including other active ones, since the right tuple has separation $L$ and anchors move by at most $w$ grid steps.

Exactly as in [GA30 §2](activation30.md), on a sufficiently long ordinary time circle analytically move **all** these active slabs by $z_y$ with $|z_y|\le Dm\,d_{i,y}/16$. In a gap replace its length by the length plus the next shift minus the previous one. The real lengths have enough room for the common dyadic padding, their sum is unchanged, and Schatten Hölder after division by that single partition function bounds the resulting analytic function by one. More explicitly, for slab width $W$ take the largest dyadic $p\le n/W$ and reserve $n/p-W<W$ after each slab. The factor for a slab and its padding costs $Z^{1/p}$ by GA30.3. The remaining gaps of real lengths $b_j$ cost $Z^{b_j/n}$ and the exponents sum to one. Imaginary powers have norm at most one. Only actual integer shifts are read back. If there is no active slab use the unit bound. No assumption about analyticity in different axes jointly enters.

Each active coefficient list annihilates polynomials of degree $<q$, by the stencil or by orthogonal projection. Subtract the Taylor polynomial of that degree in each active variable. The mixed derivative with order $q$ at each has Cauchy bound $\prod_y q![32/(Dm\,d_{i,y})]^q$ on the relevant real box. The Taylor integral remainders cost at most $(Dm w)^q/q!$ per active leg, since $D>q$. This gives a factor $C B_{i,y}^{-q}$ per leg, increasing $C$ for inactive legs. All variation costs for the other axes and endpoints are included in $w^{3h}$. Pass to the stationary limit at fixed parameters. The same estimate applies to the product of means by sending $s$ to infinity at fixed cutoff. Taking the geometric mean of the three separate bounds proves (SP33.4).

Each term of the reference permanent after expansion is bounded by $(Cw^3)^h\prod_{i,y}B_{i,y}^{-8/3}$ by §3, since the partner is one of the $x$'s and block shifts move a coordinate by at most $2w$. Take the sum over permutations. Combining with (SP33.3), using $\min(A,B)\le A^{1/4} B^{3/4}$ for the uniform error and the spatial bound respectively, gives
$$
 |(P(G_s-K_s)P)_{X,Y}|
 \le h!(Cw^3)^h\lambda^{-\varepsilon/4}
       \prod_{i,y} B_{i,y}^{-2}.                              \tag{SP33.5}
$$
For fixed $X$ and one free coordinate,
$$
 \sum_{z\in\mathbb Z/N}(1+\min(L,\operatorname{dist}(z,X_i))/w)^{-2}
 \le C h w+N w^2/L^2\le C' h w
$$
eventually. The first term sums around the $h$ anchors, the second pays for points where the distance was capped. This is why the separation must be specified as a function of $N$. Sum over ordered $Y$, dropping its restrictions for an upper bound. By symmetry the column sum has the same bound. Schur gives the explicit operator error
$$
 \lambda^{-\varepsilon/4} h!(C w^6 h^3)^h .                    \tag{SP33.6}
$$
For example $c_\varepsilon=\varepsilon/512$ suffices, since $\log h\le\log J$, $\log w\le2\log J+O(1)$ and $h!\le h^h$. The cost other than the negative power has logarithm at most $(16\log J+O(1))h$. The error is at most $\lambda^{-\varepsilon/8}$ eventually, uniformly in integer $s$. The argument also bounds the cost of centering on a large volume. In particular no unproved summability of the unfiltered Ward remainder is hidden in a pointwise estimate.

## 6. Normalization, powers and what survives

The minimum reference eigenvalue on the restricted space is at least $c^h$. Since $h=o(\log\lambda)$, dividing by that number costs $\lambda^{o(1)}$. Comparing both numerator and denominator by §5 gives (SP33.1), for instance with $b_0=\min(c/2,1/2)$ and $a=\varepsilon/16$. Indeed the numerator is bounded by $\rho^h$ times the reference denominator plus the error, and the reference denominator is within the same error of the true denominator. Apply $\mathcal R^m\ge e^{-\alpha h}$ on the band in (SP33.2). For $s=2t$ the more general estimate is
$$
 \frac{\|\mathcal R^t QPv\|^2}{\|QPv\|^2}
 \le [C'(1+2t/m)^{-5}]^h+\lambda^{-a}
$$
when the bracket is at most one, by $\|\Gamma_s\|$ and the same floor. In particular it goes to zero at $7r$. The proof of (SP33.1) keeps the Wilson identity and every time reading in the same coordinates throughout. For the second version a diagonal estimate on a collection of separate low-rank approximants would not justify this comparison.

Let $d$ be the retained dimension, $A_s$ the simultaneous pencil whitened using $PG_0P$ on its range. For even $s=2t$ and $j\ge\max(1,\log d)$, (SP33.1) and the last estimate bound $(\operatorname{Tr} A_s^j)^{1/j}$ by $e$ times the corresponding squared response bound. This includes total coarse momentum zero in the first version. For $h\ge2$ opposite nonzero constituent momenta can sum to zero. For $h=1$ the stencil leaves only aliases there. These are bounds for a cyclic contraction, not a calculation by independent Kronecker traces.

All $2h$ raw factors occur in one normalized law. The matching argument spends the factorial and the location estimate in (SP33.6). Conditional expectation to the true cut uses two conditionally independent halves of **that** law. In contrast an independent product across the cut would give zero centered entries. If estimating a cycle empirically with the exact mean and whitening supplied, take $j$ independent normalized paths with both endpoints on each. For whitened endpoint arrays $u_l,v_l$ satisfying $E u_l v_l^*=A_s$, multiply $v_l^*u_{l+1}$ cyclically. The expected value is the trace by index expansion. In orthonormal coordinates the endpoint norms are at most $2\binom{N^3}{h}^{1/2} b_0^{-h/2}$. Thus a crude variance bound with $M$ independent batches is $[4\binom{N^3}{h}b_0^{-h}]^{2j}/M$. Reusing locations in a single configuration supplies no such sampling guarantee. Conditioning on an event of probability $p>0$ can inflate a second moment by $1/p$ and need not preserve the mean. We use no conditional typical-field claim.


## 7. Uniform concentration in a packet energy interval

No relation between $h$ and $m$ beyond §1 is required. Fix one of the two versions. There is a profile constant $\mu>0$, finite and independent of $D$, such that for every fixed $\delta>0$ one can take $D$ sufficiently large (depending also on $\delta$) so that
$$
 \sup_{0\ne u\in\operatorname{ran}(QP)}
 \frac{\|1_{\{|mE/h-\mu|\ge\delta\}}u\|^2}{\|u\|^2}
 \ \le\ C_\delta e^{-c_\delta h}.                         \tag{SP33.7}
$$
In this formula any kernel of $\mathcal R$ is counted at $E=+\infty$. In particular, along $h\to\infty$ every unit vector in this space has most of its spectral measure in the same interval. Its projection onto that interval is injective eventually, so the neutral rank there is at least the full retained dimension. The interval is in lattice units proportional to $h/m$. There is no conclusion on the spectrum of the orthogonal complement.

Here it matters that the difference of order $k$ is spatial. Choose $\tau>0$ so that every nonzero test lies at time $\le-\tau m$. The dyadic paths of [W11](signed11.md) run monotonically in time to their basepoint, and the faces are spatial. No link after this bound is used. For small fixed $0<4\gamma<\tau$, put $b=\lfloor\gamma m\rfloor$ and let $Q_j$ condition the same centered past products on time $-j$, identifying that slice with zero. In particular
$$
 Q=\mathcal R^b Q_b,\qquad Q_b=\mathcal R^b Q_{2b}.
$$
These are exact stationary Markov relations. For $s\ge-2b$ define $G_s=Q_b^*\mathcal R^{s+2b}Q_b$. This agrees with the previous definition on nonnegative lags and gives the $e^{-sE}$ moment of the actual cut columns even for negative $s$. At $s=-2b$ use that $Q_b$ has no component in the kernel, by the second relation. We never apply an unrestricted inverse.

The same operator error (SP33.6) holds throughout this enlarged window, with the infinite reference evaluated using the indicated signed lag.

* Reflecting the two marks from the new cuts gives $t\mapsto s-t$, since the new cut separation is $s+2b$. For $-2b\le s<0$ the occupied links, including all rooted paths, lie strictly on their own sides of $\lfloor s/2\rfloor$. The **nominal** $m$-cells may overlap. The active suffixes are unaffected by cutting the virtual trees. In RP33 the exterior connector has time length $H+s>0$ of order $H$ and the interface stays in both virtual boxes with room for all the Ward guards. The near-pair split of the singleton weight and the one-link reflected plaquette correction work at this integer interface without any sign condition on its time coordinate. A far pair for these negative $s$ is spatially far, so the two small trees are disjoint. Centering costs the same product of means as before.
* The reference time separations $s+|t_1|+|t_2|$ remain positive. The cross covariance is bounded by the variance by Cauchy on the displaced packets and has the same spatial tail. Hence the radial expansion and periodization estimates still apply. The spatial slab argument of §5 uses only integer-time insertions with the same spatial widths. The estimates on the shift disks, matching and Schur cost are unchanged up to constants.

Let $d(t)=\lim_{m\to\infty} B_{\lfloor tm\rfloor}^*(0)$ for $t>-2\gamma$. This limit uses the **infinite** comparison before periodization. To see the limit, in the recurrence of §3 change variables from $p$ to $z=mp$. The spatial transform including the difference multiplier, divided by $m$, converges to $(\pm i z_3)^k\widehat b_{\rm sp}(z)$ for the spatial bump $b_{\rm sp}$ and has uniform rapid decay on the rescaled zone by summation by parts. The time factor divided by $m^2$ converges to the square of $\int_0^1 a(v)e^{-(1-v)|z|}\,dv$ times $e^{-t|z|}$ for time bump $a$. The scaled recurrence weight tends to $(z_1^2+z_2^2)/(2|z|)$ and is bounded by $C|z|$. The same argument with time difference in absolute value gives the variance limit. The margin absorbs small negative $t$ and a factor $|z|$ in differentiating the limiting integral. Apply the smooth radial formula followed by the finite stencil on the two endpoints. Thus $d$ is differentiable at zero, and $\mu=-d'(0)/d(0)>0$ by the positive twofold convolution on the open boxes in §3.

Reduce $\delta$ if necessary so $0<\delta<\mu/2$. First choose $0<\alpha<\gamma$ small, set $l=\lfloor\alpha m\rfloor$, then $D$ large and the cutoff sufficiently large. The first-order log expansion of $d$ and the two-sided spatial row bounds give
$$
 0\le\Gamma_{\pm l}\le \exp(\mp\alpha\mu+\alpha\delta/4)\Gamma_0 .
$$
Tensorize this order, compress and compare the two normalized moments as in §6. The resulting error $\lambda^{-a}$ is smaller than $e^{-C h}$ for **every fixed** $C$ eventually. Thus the Wilson moments are at most $\exp[(\mp\alpha\mu+\alpha\delta/2)h]$. Exponential Markov on each tail gives (SP33.7) since $l/m\to\alpha$.

There is a useful one-sided variant. For any open interval meeting $(0,\mu]$, take $t>0$ with $\mu(t)=-(\log d)'(t)$ in its interior. Such a $t$ exists since the limiting positive convolution has mass arbitrarily close to zero, $\mu(t)$ is continuous and nonincreasing by the variance identity, and $d(t)\ge c_a e^{-at}$ for each $a>0$ forces $\lim\mu(t)=0$. The positive convolution representation follows by the same scaling at fixed $t$, using the even series with variance limit and the bounded nonnegative total-momentum multiplier. Choose $D$ large depending on the interval and $t$. For the spectral probability tilted by $e^{-\lfloor tm\rfloor E}$, use the three nonnegative times $\lfloor tm\rfloor$ and $\lfloor tm\rfloor\pm\lfloor\alpha m\rfloor$ with $\alpha<t$ small. The same diagonal and row argument around $t$ gives exponential concentration of $mE/h$ about $\mu(t)$ within that interval. The middle Gram is bounded below by $(d(t)/2)^h$ up to (SP33.6). Consequently the unweighted mass in the interval is at least $c_t^h$ for some $c_t>0$ eventually as $h\to\infty$, uniformly on our subspace, proving interval injection there too. This last conclusion uses only nonnegative lags.

For any remaining finite set of degrees, take a continuous nonnegative test bounded by one, supported inside the corresponding interval of $z=e^{-mE}$ and positive at an interior support point. Such points exist by the first twofold convolution, since the bump has analytic nonzero spatial transform and one can avoid the difference and stencil zeros on open subsets of each energy annulus. For degree $h$ take the sum of $h$ such energies and use the product law. Approximate the test uniformly by a polynomial with error below one quarter of its integral under that normalized product law. Each required moment at $jm$ differs from $(d(j)/d(0))^h$ by $O_{j,h}(D^{-8})+o(1)$ by §§3–6. Increasing $D$ for this finite list gives strictly positive interval mass for all these degrees too. First fix the large-degree threshold using the row error for all $D$ above a constant, then handle the remaining degrees. The finite test below checks the coefficient cost of a binomial polynomial filter. This argument needs only bounded degree for each such test.

## 8. Discrimination and next step

The Maxwell comparison has support at arbitrarily small positive energies in packet units for any fixed degree before the spatial box is fixed. For the one-leg lattice measure, momenta arbitrarily close to zero on open sets away from the nodal planes have positive density. The positive first convolution term retains such sets after either stencil. The same is true of finite products by taking all momenta small. Suppression of **weight** in (SP33.2) as $h$ increases is compatible with that massless control. With the stencil, a spatially constant auxiliary field added directly to a mark is annihilated. In the second version the constant component of every coefficient fiber is removed. This explains why [the common-mode control](ward33.md) is not excluded. Even a single omitted direction can carry the lowest energy. No transfer edge on the whole Hilbert space follows. Recovering the original coefficient complement uniformly, and controlling observables at a matched scale, require new input.

Next test the degree-one undifferenced projection on the exceptional fibers. A useful estimate must bound the constant conditional response of the **scalar** part of the Wilson remainder, or show by a matched argument that it really disappears. The same-axis cancellation above vanishes on this test. For the growing products another cost to attack is the sum over independent axis matchings. A sharper joint bound could remove the $\log J$ loss, but by itself would not control a scalar invariant.

## 9. Method, sources and checks

The lead derived the tensor comparison, the reflected-pair researcher developed RP33 with the lead, and a fresh adversarial reader examined the comparison and proposed a reference concentration argument and the tilted interval bound. The lead used the time margin to obtain signed moments on the actual cut, which the reader also examined. OpenAI GPT-6.3 Astra at max in separate contexts, same family throughout. The comparison uses the [single-pencil limitation](simultaneous32.md), GA30's spatial polydisk, the two-tree issue of [SW30](shift30.md) and R33's distinction between fine and coarse shifts. Search scope is recorded in the [prior-work note](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/packet33.md). No independent standing, priority or formal verification.

The source leads were the saved [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) records. The following are targeted lead reads in addition to the separate TS33 and P33 readings.

* At [openai/math, d8a83e95](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints), under the pinned build directories linked from the OpenAI record, Euclidean ew.tex 140–167 normalizes Gaussian width and states the price of a common label on a spectral flat. Arithmetic main.tex 2066–2093 uses all pairs with repeated wires to test a single nonexpansive image. Adelic 456–485 retains a norm term when the endpoints coincide and explains the simultaneous height obstruction to locally chosen approximants. Simultaneous 942–973 balances two opposing dimension changes at one midpoint. Dedekind 6057–6090 requires care about which clause minimizes after lowering and which facet maximized before lowering. In §§3–5 above, the assignment based on proximity may depend on the entry. The comparison tensor, coefficient space and normalizing form **cannot** vary with the entry. Summing all permutations is a costed way to enforce that restriction, and the spatial bounds must control the same error before the operator norm is taken. The swapped-pair failure in RP33 tests the distinction. Neither an arithmetic lattice of coefficients, a height bound nor a spectral-flat model of the Wilson law is assumed.
* Levent Alpöge's [original outline](https://alpo.ge/remark.pdf) pp. 1 and 4, especially items 8–10, 12, 14–16, describes multiplicity by iterated theta lifts, a common Bessel period, and separate lift costs and averaging across characters. That motivates keeping one normalized experiment and pricing all products. There is no counterpart of the automorphic divisibility step here. Separately consulted the December Alpöge–Anonymous–Claude [source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros check record](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) through the summary of kernel checks. In the [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P) M77734.lean 93–113 chooses common enlarged powers from two witnesses. M24888.lean 146–177 forms product-index coefficients by successive differences, applies a finite-family bound and identifies the summed function before checking modulus conditions. Here the interval polynomial in §7 is evaluated on a common spectrum, with coefficient price bounded by the sum of the absolute monomial coefficients (at most $3^j$ for a binomial filter of degree $j$ with weights in $[0,1]$, by the binomial expansion). No mirror-to-tarball identity or Lean replay was established. No number-theory conclusion is used as a physics input.

The [finite diagnostic](symmetric33.py) checks the symmetric-power normalization by an independent basis expansion, rejects a fixed pairing, checks cancellations and the spatial counting inequality, compares moment and spectral evaluations of a binomial filter, and checks the earlier cut with a transfer kernel. It does not test the Ward estimates. Run `python3 -E symmetric33.py` here using NumPy.
