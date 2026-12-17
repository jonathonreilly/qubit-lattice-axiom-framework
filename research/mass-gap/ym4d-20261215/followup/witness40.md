# WT40. Two placement lists at nine spatial projections

17 December 2026 UTC. Working argument by tensor40, OpenAI GPT-6.3 Astra at max. Start at [fe39612f](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/fe39612fbedc79a1e731f2f47b61a5b3d04532e3) with [NT39 §1](tensor39.md), [GA30](activation30.md), [AT37](tensor37.md) and [FD38 (2)](finite38.md). No independent or formal verification.

On the isotropic four-dimensional pure Wilson SU(2) Perron cylinder, use the ordinary gauge-invariant stationary transfer $R=T/\|T\|$, $H=-a^{-1}\log R$, $Z_j=\mathrm{Tr}\,R^j$, even spatial period $n$, $L=an$, $P=1_{[0,1/L]}(H)$. Assume
$$
 a\to0,\qquad L\to\infty,\qquad 2au\sim C\log L,\qquad
 \log Z_{2u}\le L^{\delta+o(1)},\qquad 0\le\delta<1,\quad C>0.             \tag{1}
$$
Then for every $0<\gamma<1-\delta$ and
$$
 0<E<E_*=\frac{\min\{3-\delta,9(1-\delta)\}}C
$$
there is $\kappa>0$ such that
$$
 \sup_{Pg=g,\ \|g\|=1}n^{-3}\sum_x
 \|1_{[L^{-\gamma},E]}(H) A_{F_x}g\|^2\le L^{-\kappa+o(1)}.                \tag{2}
$$
Here $A_F$ inserts a real gauge-invariant future mark of modulus at most one in its time interval starting at zero, initial slice as row. Spatial and temporal widths in physical units of the original marks are uniformly bounded. Every normalized input wait stays in $P$. For a momentum eigenvector each summand equals the average. Neutral heat suffices in (1) since ordinary heat is at most eight times neutral heat by [J9](joint9.md).

This reaches $(3-\delta)/C$ through $\delta=3/4$, improving the NT39 edge above $\delta=123/263$ without a smaller-cube pressure estimate. [TH39](theta39.md) treats a larger range of $\delta$ with an extra hypothesis. Section 4 below gives an alternative to the short-period heat input. Neither upper input has been obtained on a nontrivial matched sequence. The conditional [HI39](heat39.md) lower bound contradicts (1) on CE37.

## 1. Trimming the placement law

Let $V$ be the three coordinate vectors and the six $e_i\pm e_j$, $i<j$. On the grid $[M]^3=\{0,\ldots,M-1\}^3$ take independent uniform lists $X,Y$ of even length $2\le r\le M$, with replacement. Let $\Delta_{iv}$ be the nearest other distance in projection $v$ for label $i$ of the combined list, ties counting as zero. Fix an integer $D\ge1$, $Q=(2D+1)/M\le1$, $0<\eta<1/4$, $A>1$, integer $k\ge1$. Write
$$
 W=21147\max\{rQ^3,(rQ)^9\},\quad
 b_0=r A^{-r}+2^r(45rD/M)^{\eta r/19},\quad
 B=(1+D)^{-2k\eta/9}+74 A^{73}\min(1,W)^{1-2\eta}.
$$
There is an explicit set $\mathcal G$ of lists of probability at least $1-b_0$ with
$$
 \mathbb E_{X,Y}1_{\mathcal G}(X)1_{\mathcal G}(Y)
              \prod_{i,v}(1+\Delta_{iv})^{-2k/9}\le B^r.                \tag{3}
$$

First discard a list when more than $\eta r$ labels are within $2D$ of another label of that list in at least one projection. Call such labels spoiled. When exposing one new position, it meets some earlier projection window with conditional probability at most $9r(4D+1)/M$. Only on such a hit can the number spoiled increase. The increase is at most 19 since in each window at most two previously unspoiled labels fit by separation. A union bound over subsets of exposure times gives the second term in $b_0$.

For fixed $X$, draw $s$ uniform grid points $y_j$, $1\le s\le r$. Let $N_s(X)$ be the probability that there exist maps $f_j:V\to[r]$ with **pairwise disjoint images** and
$$
 |v\cdot (y_j-X_{f_j(v)})|\le D\quad\text{for all }j,v .
$$
Then $\mathbb E_X N_s(X)\le W^s$. For a single point, group the nine projections by common witness index. If a group has rank $l$, the probability of its constraints at a fixed $y$ is at most $Q^l$. Choose $l$ rows and $l$ columns with nonzero minor. After fixing the remaining coordinates, every choice of the $l$ integer projections has at most one preimage. A determinant with absolute value above one only excludes values. This uses ordinary integer intervals, without reduction modulo $M$.

For $m$ groups the sum of ranks is at least $(3m+9)/4$. A rank-three group gives at least $m+2$. Otherwise if $p$ groups have rank two then $9\le m+3p$ and the sum is $m+p$. Indeed a plane through zero contains at most four of the directions. A normal with two zero coordinates gives four, one zero gives at most two, and no zero gives at most three by comparing absolute values. For each partition there are at most $r^m$ index choices and
$$
 r^m Q^{(3m+9)/4}\le\max\{rQ^3,(rQ)^9\}
$$
by the two endpoint values. There are 21147 partitions. Across the $s$ points the disjoint images permit multiplication of the probabilities for fixed maps. Dropping disjointness only in counting the choices proves the assertion. Discard lists with $N_s(X)>A^r W^s$ for any $s$, costing at most the first term in $b_0$. These two deletions define $\mathcal G$.

Fix a retained $X$. If at least $\eta r$ unspoiled labels of the retained $Y$ each lack an $X$ witness for some projection, the product in (3) is at most $(1+D)^{-2k\eta r/9}$. Otherwise at least $(1-2\eta)r$ labels have witnesses in every projection. Choose one per projection on these unspoiled labels. Each $X$ index can serve at most nine distinct such labels, since it serves at most one per projection. Join two labels if they share an index. The degree is at most $9\cdot8=72$. Greedy coloring gives at most 73 classes, each with disjoint images. For any prescribed coloring, allowing one extra color for discarded labels, the probability of the required existence events is at most the product of the $N_s(X)$ for its nonempty classes. They concern independent blocks of the **unconditioned** $Y$ at this fixed $X$. Thus for $W\le1$ the total probability costs at most $74^r A^{73r} W^{(1-2\eta)r}$. For $W>1$ use one. This proves (3).

Both exponents in (3) are necessary for this particular method. For any retained mass $p$, or any other subset of that mass, the left side is at least
$$
 p^2\max\left\{\binom{M^3+r-1}{r}^{-1},
                \binom{2M+r-1}{r}^{-9}\right\}.                        \tag{4}
$$
Equal three-dimensional histograms suffice for the product to be one. Equal histograms in each of the nine projections also suffice. Each projection has at most $2M$ possible values. Sum squared cell masses in either partition and apply Cauchy. At $r=M^{\delta+o(1)}$, $p$ bounded below, (4) gives the upper limit $\min(3-\delta,9(1-\delta))$ on the negative log divided by $r\log M$. It places no lower bound on the actual Wilson Gram entries.

## 2. Inserting the deletion before propagation

Use the grid and shift conventions of NT39 with
$$
 G=\prod_{v\in V}[(1-U_v^{h_v})/2]^k F,\qquad h_v\ge1,
$$
where $U_v$ translates by $v$. Take an integer $w$ so all shifted spatial supports fit in $[-w,w]^3$ and $k h_v\le w$. Use the physical lattice placements $100w[M]^3$ with $M=\lfloor n/(1000w)\rfloor$ at any common offset. Write $d<n/2$ for the time width in links. For an input from (2) let $c_j$ be the grid mean of $\|R^{j/2}A_{G_x}g\|^2$, or its mean over all offsets. For integer $1\le t\le u\le n/4$,
$$
 \left(c_t^r/\mathrm e-b_0\right)_+^{2u/t}
 \ \le\ Z_{n/2}^4 Z_{2u}(C_k B)^r .                                  \tag{5}
$$
Here $\mathrm e$ is Euler's number. For any wait $j\ge0$ with $c_j>0$ and increment $l\ge1$, one may replace $c_t$ on the left by
$$
 z=c_j(c_{j+l}/c_j)^{\max(1,(t-j)/l)}.
$$
Indeed $z\le c_t$ by monotonicity and Jensen in the spectral law tilted by $R^j$. Thus (5) bounds the heat after any observed wait with an explicit loss for tiny weight. The right side is at most $Z_{2u}^5(C_k B)^r$.

To prove (5) work on a single grid, choosing one with at least the full mean when needed. Put $p=n/2-d$, $h=|R^{-p}g|$, $K_X=A_{\prod_{x\in X}G_x}R^p$ with placements as above. Then $|g|\le R^p h$, $\|h\|^2\le\mathrm e$. Write
$$
 \mathcal B=\mathbb E_X 1_{\mathcal G}(X)|K_X\rangle\langle K_X|,
 \qquad B_h=\mathbb E_X1_{\mathcal G}(X)|K_Xh\rangle\langle K_Xh|
$$
on Hilbert–Schmidt kernels and on the physical Hilbert space respectively. The all-list moment $\mathbb E_X\|R^{t/2}K_Xh\|^2$ is at least $c_t^r$ by NT39 §1. In detail, $c_t$ is the pairing on the stationary path of width $2d+t$ of the signed endpoint weight $\bar g(X_0)g(X_{2d+t})$ with the grid mean of the reflected and forward marks across gap $t$. Take absolute endpoint weights of total mass at most one, use Jensen with even $r$, then majorize endpoints by $R^p h$. Expand the power on this same path. Each discarded term costs at most $\mathrm e$ by domination by the unmarked transfer. Consequently
$$
 \mathrm{Tr}\,B_h\le\mathrm e,\qquad
 \mathrm{Tr}(R^u B_h)\ge \mathrm e(c_t^r/\mathrm e-b_0)_+^{u/t}.
                                                                         \tag{6}
$$
The last step is spectral Jensen with the missing mass at zero. Applying the deletion to the $u$-moment directly can cost the entire signal.

By boundedness of evaluation $K\mapsto Kh$, $\mathrm{Tr}\,B_h^2\le\|h\|^4\mathrm{Tr}\,\mathcal B^2$. Each $(K_X,K_Y)$ is the ordinary $n^4$ integral with the two lists, one time-reflected, divided by the actual Perron top to power $n$. The simultaneous displacement argument of [NT39 (3)](tensor39.md) gives
$$
 |(K_X,K_Y)|^2\le C_k^r Z_{n/2}^4\prod_{i,v}(1+\Delta_{iv})^{-2k/9}.
$$
For clarity the diagonal transfer advances two levels and retains the unitary tangential closing translation. In the Schatten bound the plain trace costs at most $(\|T\|^{n/2} Z_{n/2})^2$ by the transverse reading and sum-of-squares bound of NT39. At a singleton the Cauchy disc of radius one eighth of the nearest transfer spacing still fits throughout the $k$ shifts by $kh_v\le w$. The $k$th derivative costs $k!$ times that radius to power $-k$. Squaring and taking the geometric mean over nine directions gives the exponent. No independence across directions is used. Now (3) bounds $\mathrm{Tr}\,\mathcal B^2$ by $Z_{n/2}^4(C_k B)^r$. Cauchy against $R^u$ in (6) proves (5).

## 3. Recovering the original mark

We give the proof using only the long-period part $\log Z_{n/2}\le L^{\delta+o(1)}$ of (1) until (5) is invoked. This will permit the alternative in §4.

First fix $0\le b<1-\delta$ and aim at the interval $[L^{-b},E]$ if $b>0$, or $[E_0,E]$ for any fixed $E_0>0$ if $b=0$. Suppose
$$
 CE<\min\{3(1-b)-\delta,\ 9(1-b-\delta)\}.
$$
Choose $\delta'\in(\delta,1-b)$ and $\sigma>0$ with
$$
 m=1-b-2\sigma>\delta',\qquad CE<\min\{3m-\delta',9(m-\delta')\}.
$$
Use $r=2\lceil L^{\delta'}\rceil$, $h_0=\lceil L^b/a\rceil$, $s=\lceil L^{b+\sigma}/a\rceil$, $J=\lceil L^\sigma\rceil$. Replace $F$ first by $F'=2^{-16}(1-U_0^{h_0})^{16} F$ with time width $d$ including these shifts.

In the Fourier transform of the **translation label** of $A_{F'_x}g$, the squared norm in each strip $|v\cdot p'|_{2\pi}\le1/(Js)$ is
$$
 O\big(J^{-1}+L^{-4\sigma}+L^{-(m-\delta')/4}\big).                       \tag{7}
$$
Indeed average over $jsv$, $0\le j<J$. On the strip the real part of the multiplier is at least $\cos 1$. For distinct offsets with maximum cyclic separation $s'$ between $s$ and $Js$, use [FD38 (2)](finite38.md) for the spatially averaged pairing with order $r$. The slot count $M_0$ there is $\asymp n/s'$ and the heat root stays bounded. Enlarge its singleton bound $q=(128h_0/s')^8$ to $\max\{q,\sqrt{r/M_0}\}$. This is allowed before counting repetitions, and bounds the pairing by $O((h_0/s')^4+(rs'/n)^{1/4})$. The width conditions hold since $s\gg d$ and $Js=o(n)$. Equal offsets cost at most one.

Outside the nine strips, averaging spatial shifts $h_v$ independently from 1 through $\lceil20Js\rceil$ bounds the mean squared multiplier for $G$ applied to $F'$ below by a positive constant depending only on $k$. Indeed each mean exponential has modulus at most $\pi/20$ by geometric summation. Use Jensen on the $2k$th power. A common $w\asymp_k Js$ suffices so $M=L^{m+o(1)}$.

For (3) take $D=\lceil L^\rho\rceil$, $A=L^\epsilon$. Choose small fixed $\rho,\eta,\epsilon>0$ successively so $m-\rho>\delta'$ and
$$
 T=(1-2\eta)\min\{3(m-\rho)-\delta',9(m-\rho-\delta')\}-73\epsilon>CE .
$$
Choose fixed $k$ with $2k\eta\rho/9>T$. Then
$$
 B\le L^{-T+o(1)},\qquad b_0\le L^{-r(\nu+o(1))},
 \qquad \nu=\min\{\epsilon,\eta(m-\rho-\delta')/19\}>0.
$$
Take $t=\lfloor\alpha u\rfloor$, $0<\alpha<1$ fixed with $\alpha T/2<\nu$. Under (1) the heat logs are $o(r)$. Thus (5) gives $c_t\le L^{-\alpha T/2+o(1)}$. Inverting propagation at energies at most $E$ costs $L^{\alpha CE/2+o(1)}$. Average the shifts and use (7) to reach $A_{F'_x}g$. Finally $2^{16} A_{F'_x}g$ differs from $(1-R^{h_0})^{16}A_{F_x}g$ by $O(h_0/n)$ in norm by expanding the differences and using $\|(1-R^j)P\|\le j/n$. On the chosen interval the multiplier is bounded below. This gives any positive power smaller than
$$
 \min\{\sigma,(m-\delta')/4,\alpha(T-CE)/2,2(1-b)\}.
$$
To obtain (2), take $b=\gamma$ first with a sufficiently small fixed upper endpoint, then $b=0$ with that endpoint as the lower one. This split avoids losing $3\gamma$ or $9\gamma$ from the claimed edge.

Under fixed-time translated Gram matching on a dense bounded vacuum-generated family, compact spectral tests in $(0,E_*)$ vanish by (2), first at the cutoff limit and then by density. For example fixed positive-time Gram data suffice by approximating a compact test as a polynomial in $e^{-H}$ with zero constant. On the complement of the whole limiting kernel the ratio of returns at any two times $t,t+s$ with $t\ge0$, $s>0$, is at most $e^{-sE_*}$ when the denominator is positive. No uniform relative cutoff statement on unrestricted output waits follows. With squared weights $1,L^{-7}$ at energies $1,1/L$, after $20\log L$ the fixed-increment ratio tends to one. A static independent sign costs just $\log 2$ in log heat. These estimates leave the invariant space and physical matching open.

## 4. A binary event alternative

In (5) one can replace short-period heat by a finite list of binary tests for each given mark, grid and input. Keep the long-period bound for (7). Write $\pi$ for the stationary slice law, $K_u(x,y)$ for the density of $R^u$ against $\pi$, and
$$
 f=R^{n/2}h,\qquad s_0=\|f\|^2,\qquad c=\langle f,R^u f\rangle .
$$
Use two probability laws on the same endpoints with densities relative to $\pi\otimes\pi$
$$
 P_1(x,y)=f(x)f(y)K_u(x,y)/c,\qquad
 P_0(x,y)=f(x)^2 f(y)^2/s_0^2 .
$$
Indeed $s_0\le\mathrm e$ and $c\ge\langle g,R^{2d+u}g\rangle\ge e^{-(2d+u)/n}$ since $f\ge R^d |g|$. For vacuum input these are the ordinary lag-$u$ and independent endpoint laws. Compute a bounded scalar (using $Y$ here for the score), setting quotients to zero on null sets,
$$
 Y(x,y)=\mathbb E_X 1_{\mathcal G}(X)
              \frac{(K_X h)(x)}{f(x)}\frac{(K_X h)(y)}{f(y)} .
$$
The domination $|K_Xh|\le f$ gives $|Y|\le1$. For $N\ge1$ put
$$
 J_N=1\vee\max_{1\le j\le N}
        \frac{P_1(Y>2^{-j})^2}{P_0(Y>2^{-j})},\qquad 0/0=0 .
$$
Cauchy on each event gives $J_N\le(s_0/c)^2 Z_{2u}$. Conversely,
$$
 (c_t^r/\mathrm e-b_0)_+^{u/t}
 \ \le\ 2^{-N}+2 N\sqrt{J_N}\, Z_{n/2}^2(C_k B)^{r/2}.                    \tag{8}
$$
In fact $\mathbb E_{P_1}Y=\mathrm{Tr}(R^u B_h)/c$ while $\mathbb E_{P_0}Y^2=\mathrm{Tr}(B_h^2)/s_0^2$. Split the positive part into dyadic bins, bounding each by $2^{1-j}P_1(Y>2^{-j})\le2\sqrt{J_N\mathbb E_{P_0}Y^2}$. Now use (6), $c\le s_0\le\mathrm e$ and the Gram bound. For a mean over offsets use the maximum of $J_N$ over the individual grids.

Thus $\log Z_{n/2}\le L^{\delta+o(1)}$ and $\log J_N\le L^{\delta+o(1)}$ with $N=\lceil5r\log_2 L\rceil$ suffice in §3 for the specified tests, uniformly over their offsets, shifts and desired inputs. Testing only the vacuum gives the vacuum conclusion. The tests depend on the full insertion kernels and the input. For a hidden independent factor with normalized transfer and no dependence of the marks on that factor, the vacuum $J_N$ is unchanged while $Z_{2u}$ is multiplied by its heat. For example $\lfloor L^2\rfloor$ independent two-state factors at energy $1/C$ add order $L$ to $\log Z_{2u}$ at $2au=C\log L+O(1)$ and $o(1)$ to $\log Z_{n/2}$. This illustrates the distinction for an abstract extension. Such factors can add slow directions missed by vacuum tests on an incomplete list.

The test is a statement about exact probabilities. At fixed $x,y$ the scalar can use independent conditional paths from each endpoint tilted by the terminal $h$ over length $n/2$, with a common location list and rejection scored zero. Even with exact sampling, $1/(\zeta^2 q)$ independent repetitions, rounded up, suffice by Chebyshev for absolute error $\zeta$ with failure probability $q$. At the smallest threshold this can be exponential in $r\log L$, and threshold membership also requires a margin estimate. For exact Bernoulli events of probability $p>0$, relative RMS error $\xi$ costs at least $(1-p)/(p\xi^2)$ draws for the direct sample mean. More placements on fixed paths leave the variance of the conditional mean over paths. Independent replicas of the full transfer multiply the heat and add its logarithm. No conditioning on a favorable field or free independent Wilson replicas enter (3)–(8).

## 5. Checks, sources and next estimate

At $\tau=C\log L$ the free massless control of [AT37 §5](tensor37.md) with the zero oscillator removed fails (1). Each of the $\lfloor L/(12\tau)\rfloor^3$ positive-octant modes in that cube contributes at least $-\log(1-e^{-1})$ to log heat. A bounded sine of a compact smearing of nonzero integral has first Gaussian degree of positive weight on small fixed shells, violating the proposed conclusion without the hypothesis. For the unit-mass control at $C=10$, the geometric-series estimate in [SI38 §4](sieve38.md) gives log heat tending to zero. The [script](witness40.py) and [output](WITNESS40.txt) check every partition, compute disjoint-witness probabilities by enumeration, and test the two tilted laws on a rational reversible chain. The controls distinguish integer and modular minors, sharing witnesses across points, forgetting the tilt, using independent placement lists across the two endpoints, and dropping a late component. A disjoint pair of four-point sets has identical nine histograms. No Wilson simulation or empirical input.

Used [the OpenAI reading](reading-openai.md), [sources37](sources37.md), [sources38](sources38.md), [sources39](sources39.md), [GI35](geom35.md) and the Wilson arguments cited above. Default-branch and open-PR searches for Wilson reflection with subcubic heat or simultaneous heat found no matching argument. Literature searches covered spatial reflection estimates and random tomography. Compare G. E. Elsinga, J. Westerweel, F. Scarano and M. Novara, [On the velocity of ghost particles and the bias errors in Tomographic-PIV, (1) and preceding paragraphs](https://doi.org/10.1007/s00348-010-0930-0), for a random-intersection model. In our counting problem the projections come from one list. Multiplying nine independent chances would miss the common-index term in $W$.

Read the following additional proof passages in openai/math at d8a83e95f2784780115951f4e26343f0de305676. The comparisons concern the organization of shared and independent data. No arithmetic or tensor-price theorem supplies a Wilson premise.

* [Euclidean geometry, ew.tex 175–224](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L175-L224) uses the same pair-indexed legs at the two placements before convexity. [Arithmetic tensor geometry, main.tex 7231–7348](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7231-L7348) chooses a chamber order and distributes the corresponding prefixes, with the common width cost cancelling in the limit. Our common index is the actual list entry and its projections are coupled at finite size.
* [Adelic comparison, main.tex 8130–8198](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L8130-L8198) moves toward a quotient reading before projecting and undoing the motion. The split-state argument uses the nonexpansive flow. In (6) the order instead follows from positivity and spectral Jensen. [Simultaneous comparison, main.tex 8321–8448](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8321-L8448) clears the determinant of an old maximizing basis in the one-row step and uses independence for the reverse bound. Our minor need only be nonsingular over the rationals.
* [Dedekind application, main.tex 7289–7407](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7289-L7407) discards an integer carry depending on all digits before using a carry determined by earlier shares. Here disjoint witness indices are imposed before multiplying probabilities. The conditional argument with a fixed first list drops the second list's restrictions only in an upper bound.

The next direct target in (8) is the upper tail on the ordinary lag-$u$ endpoint pair against the independent tail at exactly the same threshold, for the vacuum first. For the all-input statement the two tilted laws matter. A smaller pressure cube, an extra transfer direction, or a cancellation beyond nearest distances would be needed to beat the scope of (4) by a different method. No conclusion of a full Wilson gap or its absence follows.
