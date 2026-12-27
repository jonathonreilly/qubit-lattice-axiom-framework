# RT218. Two separated Wilson rows recover their relative translation

27 December 2026 UTC. Exploratory mathematics on the supplied pure isotropic four-dimensional SU(2) Wilson action with probability Haar. The comparison is on the actual Perron-normalized transfer. No continuum construction, empirical inputs, physical calibration or framework axioms enter.

**Result.** Draw two stationary spatial rows $X,Y$ at any fixed positive integer separation $b$, independently draw a uniform translation $G$ of the spatial torus and show $X,U_GY$. There is a gauge-invariant estimator using just the two lists of elementary plaquette half traces such that
$$
             \Pr\{\widehat G\ne G\}\longrightarrow0
        \quad(s\to\infty,\ \beta>0,\ b\text{ fixed}).                 \tag{1}
$$
In particular this holds in the iterated order with $b=\lceil um\rceil$, $u>0$, $\beta\asymp\log m$. There is no claimed uniform rate as $b$ or $\beta$ grows. The proof gives a time-invariance estimate for empirical spacetime products without spatial clustering. It rules out taking absolute values **inside** a proposed charged-sector comparison. A conditional upper on the full paired heat using a different, balanced test is given in §5. Neither of its physical inputs is proved. Section 7 treats a single ordinary thermal pair at growing separation and bounds the **ratio** of projected to ordinary heat.

## 1. A local operator estimate on the genuine vacuum

Put $V=s^3$. Write $D$ for multiplication by the product of spatial half weights $\exp[-\beta(1-\operatorname{Tr}U_p/2)/2]$. Let $C$ be the product of the temporal-gauge one-link convolutions with kernel $\exp[\beta(x\cdot y-1)]$ on unit quaternions. Denote by $T=DCD/\Lambda$ the unprojected operator divided by its Perron value and by $\Omega$ its positive unit Perron function. All Hilbert norms here use row Haar. The continuous strictly positive kernel gives a simple top eigenvalue. $T$ commutes with vertex gauge rotations, hence $\Omega$ is invariant. Projecting on gauge invariants gives exactly the Wilson transfer $K$ with time links integrated, the same Perron value and the same row-word distributions for separately gauge-invariant marks. Indeed each such multiplier preserves the invariant subspace. We use $T$ to do tensor algebra without inverting any gauge projection. Its spectrum is nonnegative with zero kernel. For one link, expanding the exponential of the dot product gives positive Gram forms of all monomial degrees, whose union spans a dense subspace. The convolution preserves every finite sum of spherical harmonic degrees by rotation invariance, and has a bounded inverse there. Tensor products of these finite sums suffice below.

Let $B,R$ be bounded real operators supported in fixed finite sets of row links, independent of $s$ once the sets embed. Support means acting by the identity outside the indicated tensor factors. Suppose $BT=TR$. Write $B_i,R_i$ for the translates and bars for the average over all $V$ sites. Then
$$
 \begin{split}
 \big|\|\bar B\Omega\|^2-\|\bar B^*\Omega\|^2\big|&\le C_{B,R}/V,\\
 0\le\langle\bar B\Omega,(I-T)\bar B\Omega\rangle&\le C_{B,R}/V .       \tag{2}
 \end{split}
$$
The first line follows by commuting the disjoint terms of the two sums. For the second, $T^{-1}\bar B\Omega=\bar R\Omega$. For all but $O(V)$ ordered pairs,
$$
 \langle B_i\Omega,R_j\Omega\rangle
 =\langle\Omega,R_j B_i^*\Omega\rangle
 =\langle\Omega,B_j T B_i^*\Omega\rangle .
$$
The last equality uses $T\Omega=\Omega$ and self-adjointness. The exceptional summands are bounded by the two operator norms and their products. Thus
$\langle\bar B\Omega,T^{-1}\bar B\Omega\rangle=\langle\bar B^*\Omega,T\bar B^*\Omega\rangle+O_{B,R}(1/V)$.
Use $T\le I$, the first line and $1-x\le x^{-1}-1$ for $0<x\le1$. Only the forward vector needs to be in the inverse domain.

## 2. Simultaneous approximation of a word and its distant copies

Take a fixed real separately gauge-invariant word $W=\prod_{k=0}^l F_k(X_k)$ of local row polynomials, allowing identities. The same letters denote multipliers. For any $\eta>0$ there is a pair as in (2) with
$$
 \begin{split}
 \|F_0 T F_1\cdots T F_l\Omega-B\Omega\|&\le\eta,\\
 \|F_{0,i}F_{0,j}T\cdots T F_{l,i}F_{l,j}\Omega-B_i B_j\Omega\|&\le\eta
                                                                     \tag{3}
 \end{split}
$$
whenever the supports enlarged by a fixed radius are disjoint. Constants may depend on $W,\beta,\eta$, never on $s$. The second line concerns one passage with simultaneous insertions. It does not follow merely by multiplying two norm approximations on $\Omega$.

Here is the construction. A terminal single multiplier can be used exactly for both copies as an initial operator $A$. For an induction step prepend $F T$ to a tail already represented by a bounded local $A$. Put $W_0=D A D^{-1}$. Only the spatial half weights touching the support of $A$ are needed in this conjugation. Take a fixed set $J$ containing the resulting support and that of $F$. Let $E$ project the factors of $J$ to harmonic degrees at most $M$ per link and set $W_M=E W_0 E$. With $C_J$ the product on $J$, use
$$
 A_M=D^{-1} W_M D,\qquad
 B=F D C_J W_M C_J^{-1}D^{-1},\qquad
 R=D^{-1} C_J^{-1} F C_J W_M D .
$$
These are bounded local operators. In the middle formula the inverse is cut on the left by $E$. In the last formula the input to the inverse has bounded degrees since $F$ is polynomial. Factors in $D$ disjoint from $J$ cancel. Direct multiplication gives $BT=F T A_M=T R$. For two sufficiently distant sites this also gives
$B_i B_j T=F_i F_j T A_{M,i} A_{M,j}$ by commuting $B_i$ past $F_j$. For a word of length zero needing (2), simply use this step with $A=I$ and $T\Omega=\Omega$.

For clarity, $\|(A_M-A)\Omega\|\to0$ uniformly in the volumes. Write $D_J$ for the product of all spatial half weights touching $J$. Its inverse has a fixed norm bound. The error is
$D_J^{-1}(W_M-W_0)D_J\Omega$.
For each fixed complement, divide the section of $\Omega$ on $J$ by its own section $L^2$ norm. These normalized sections lie in a common compact closure in $L^2(J)$, since the kernel of $T$ has uniformly bounded logarithmic gradient in those links at fixed $\beta,J$. Integrate the pointwise ratio bound against the positive eigenfunction, use the bounded diameter of the fixed compact domain and the section normalization to get uniform sup and Lipschitz bounds. The same compactness holds after multiplying by $D_J$. The uniformly bounded $W_M-W_0$ converge strongly to zero, hence uniformly on this compact closure. Integrate the squared section norms, which sum to one. The $A_M$ are uniformly bounded in $M$ by the local bounds for $D_J^{\pm1}$. Commuting the second copy past the first error gives the same convergence for $A_{M,i} A_{M,j}\Omega-A_i A_j\Omega$. The induction now uses $\|T\|=1$ and the norm of $F$ or its square at each step. Fix the finitely many truncations before taking the spatial limit. This proves (3).

Let $Z=V^{-1}\sum_i W_i$ and let $d(X_0)=E[Z\mid X_0]$ in the stationary Wilson chain. Thus $v=d\Omega$ is the average of the first word vectors in (3). By the second line and the $O(V)$ nearby pairs,
$$
 E Z^2=\langle\Omega,\bar B^2\Omega\rangle+O(\eta)+O_{W,B}(1/V)
 \le\|\bar B\Omega\|^2+O(\eta)+O_{W,B,R}(1/V).
$$
Use Cauchy and (2) here. Also $\|v-\bar B\Omega\|\le\eta$. First let $s\to\infty$, then $\eta\downarrow0$. By conditional variance and (2) we have
$$
 E|Z-d(X_0)|^2\to0,\qquad
 \langle v,(I-T)v\rangle\to0,\qquad
 E|Z-d(X_k)|^2\to0\quad(k\text{ fixed}).                              \tag{4}
$$
For the last assertion use $1-x^{|k|}\le |k|(1-x)$ on $[0,1]$ and stationarity. Finite real linear combinations follow by the triangle inequality. If the spatially invariant centered sector has a uniform gap at this fixed coupling, (4) additionally gives $\operatorname{Var}Z\to0$. We do not assume this. In particular a static random spatial mean is allowed.

## 3. A positive empirical lag at every fixed separation

Let $f$ be the half trace of a fixed elementary spatial square acted on by $\prod_{a=1}^3 [(I-U_{e_a})^2/4]$. Write $f_i$ for its translates. For $F=f$ or $F=f-f_g$ with fixed $g\ne0$, put
$$
              Z_F= V^{-1}\sum_i F_i(X_0) F_i(X_b).
$$
For some $c=c(\beta,b,F)>0$,
$$
                           \Pr\{Z_F<c\}\longrightarrow0 .            \tag{5}
$$
This is a lower in probability even on sequences on which the empirical mean itself has not been shown to converge to a constant.

First, with probability tending to one,
$V^{-1}\sum_i F_i(X_0)^2\ge a>0$. The multiplier has positive Haar second moment. Distinct squares in this finite linear combination are orthogonal by integrating an unshared edge. The nonzero coefficient list has finite support on the infinite lattice and cannot be invariant under a nonzero shift. Pack at least $c_F V$ translated supports so no two share any incident plaquette. Conditional on the complement of these link sets, including the temporal links, the fillings are independent, each with a density bounded below by a positive constant against its own Haar by the finite list of incident faces. This conditional law is the stationary Wilson Gibbs law, obtained also by enclosing the row between its neighbors. Conditional Chebyshev proves the assertion.

Let $d=E[Z_F\mid X_0]$ and choose any fixed Lipschitz function $0\le\chi\le1$. Write $h=\chi(d)\Omega$. By (4),
$$
 \|(I-T)h\|=o(1),\quad \|h\|^2=E\chi(Z_F)^2+o(1),\quad
 E[Z_F\chi(Z_F)^2]=V^{-1}\sum_i\langle F_i h,T^b F_i h\rangle+o(1).
$$
Indeed replace the two cutoff factors by $\chi(d(X_0))$ and $\chi(d(X_b))$ respectively. The loss in the first estimate is controlled by the one-step squared increment of $\chi(d)$ and $0\le T\le I$. Since $0\le h\le\Omega$, the preceding paragraph gives
$V^{-1}\sum_i\|F_i h\|^2\ge a\|h\|^2-o(1)$.

Here is a fixed spectral cutoff uniform in $s$ and in the choice of $\chi$. For any $\epsilon>0$ and every nonnegative vector $u$, one has
$$
           \|F_i T u-T R_i u\|\le\epsilon\|u\|,\qquad
                           \|R_i\|\le M_\epsilon .                 \tag{6}
$$
On the finite support $J$ approximate $C_J$ by a polynomial kernel $C'_J$ within pointwise relative error $\epsilon/\max(1,\|F\|_\infty)$, using the exponential series and its strictly positive minimum. Use $R_i=D^{-1} C_J^{-1} F_i C'_J D$ on the translated support. The inverse sees only finitely many degrees, and only local half weights survive. The error kernel is dominated by $\epsilon T$ pointwise, proving (6) without removing either boundary weight.

Thus for $Q_r=1_{[0,r)}(T)$,
$\|Q_r F_i h\|\le o(1)+(\epsilon+rM_\epsilon)\|h\|$ uniformly in $i$. Choose $\epsilon$ small and then $0<r<1$ so $(\epsilon+rM_\epsilon)^2<a/2$. The last displayed weighted expectation is bounded below by $(a/2)r^b E\chi(Z_F)^2-o(1)$. Take $\chi$ equal to one below $ar^b/8$ and zero above $ar^b/4$. This proves (5). The constants can be very small. Only the order of limits in (1) is used.

## 4. All competing shifts at once

On the unshifted data put $A_g=V^{-1}\sum_i f_i(X_0)f_{i+g}(X_b)$. For each fixed $g$, (4) and time reversal give $A_g-A_{-g}\to0$ in second norm. Indeed reversal about $b/2$ sends $A_g$ into $A_{-g}$ and its row-zero approximation into the same function of row $b$. Also $2A_0-A_g-A_{-g}=Z_{f-f_g}$. Equations (4)–(5) therefore separate zero from every fixed finite list of nonzero shifts, with probability tending to one.

For a shift at cyclic maximum distance $R\ge1$ from zero and fixed integer $q\ge4$,
$$
              E |A_g|^{2q}\le C_q\{(1+R)^{-4q}+s^{-q}\}.             \tag{7}
$$
We give the details of the common-location count because separate location samples for the two rows would erase the relevant term. Choose an axis attaining $R$. Expand the power using $2q$ independent uniform spatial locations. In the chosen axis let their coordinates be $x_j$, so the $4q$ projected coordinates are $x_j$ and $x_j+g_a$ with $|g_a|_{\rm cyc}=R$.

At fixed locations, the absolute expected product is bounded by $C_q\prod_z(1+d_z)^{-2}$ with a factor for each of the $4q$ labels and $d_z$ its nearest other cyclic distance, including repeats. This is the one-axis simultaneous displacement estimate of [GA30, simultaneous bounds](activation30.md#simultaneous-bounds-on-translated-insertions), with this small change for unrestricted positions. Work first on a finite ordinary time circle. Among $4q+1$ disjoint consecutive scale intervals $[d,100q d)$ of this ratio starting above twice the fixed mark width, at least one contains no gap between successive distinct centers. Join centers across gaps below $d$. For all sufficiently large $s$ these clusters fit slabs of common width at most $(4q+2)d$ with consecutive starting points separated by at least $100q d$. All these scales are bounded in terms of $q$ and the mark only. Leave nonsingleton marks grouped and bounded by one. For each singleton take the second difference in the chosen axis by moving its slab in the transverse trace. Its two starting-point gaps are at least its nearest distance. GA30.3 pads the marked kernels at a common dyadic exponent. On displacement discs of one fourth the minimum adjacent starting-point gap the remaining complex powers have positive real lengths and Hölder bounds the normalized trace by one. Cauchy's estimate costs $C(1+d_z)^{-2}$ per singleton. Distances inside a nonsingleton cluster are bounded in terms of $q$ and absorbed in $C_q$. For a sole cluster use the trivial bound. The estimate is independent of the temporal period, so pass to stationarity at fixed $s$.

Keep just the $2q$ factors belonging to $x_j$. Each is bounded by the sum of $(1+R)^{-2}$ and the terms
$(1+|x_j-x_k+u g_a|_{\rm cyc})^{-2}$ for $k\ne j$, $u=0,1,-1$. A term in the expansion with $l$ nonconstant factors is a directed graph of outdegree at most one with no loops. A spanning forest retains at least $l/2$ edges, since on each nontrivial component with $v$ vertices there are at most $v$ directed edges and $v-1\ge v/2$. Drop other factors, which are bounded by one. Sum the independent locations at leaves successively at cost $C/s$ each, regardless of the shifts. This gives
$C_q(1+R)^{-2(2q-l)}s^{-l/2}$, bounded by the larger endpoint in $l$. This proves (7).

By (5), $A_0\ge c>0$ with probability tending to one. For $R>R_0$ the union bound at threshold $c/2$ in (7) costs at most
$C_{q,c}\{s^{3-q}+\sum_{R>R_0}(1+R)^{2-4q}\}$.
Use the fixed-shift result through $R_0$, then send $R_0$ to infinity. Thus $A_0$ is strictly largest with probability tending to one. Applying the score after each candidate inverse shift to the displayed row proves (1). The search covers all $V$ shifts using one pair, without conditioning on a rare acceptance.

In particular, let $w$ be the posterior of $G$ given the two displayed rows. Its actual weights are proportional to $K^b(x,U_{-g}y)$, since the Perron endpoint factors are invariant. Then
$$
 E\max_g w_g\to1,\qquad E\min_p\left|\sum_g w_g\,p(g)\right|\to1 .    \tag{8}
$$
Use optimal prediction and the lower bound $2\max w-1$ for every character modulus. The same moduli result if only the two spatial orbits are given and the relative position is measured against any fixed measurable representatives. Changing representatives translates the posterior, leaving all moduli unchanged. Almost surely the action is free even modulo gauge, since equality of distinct translated plaquette traces is a Haar null constraint. In the conditional transfer on orbits, replacing each relative character by its absolute conditional mean therefore gives an operator with norm tending to one, by testing constants against constants. This rules out a uniform contraction via that replacement at fixed physical stride, even if all the true charged norms contract. It says nothing of the same replacement at a stride growing like $m\log L$.

## 5. A balanced test instead of pointwise alignment

Use the physical $K$ and stationary $P=\Omega^{-1}K\Omega$ on $L^2(\mu)$, $\mu=\Omega^2dx$. Let $\Pi$ be the spatial translation average and $h_0(B)=\operatorname{Tr}\Pi K^B$. For an integer $b\ge1$ let $a$ be the norm of $P^b$ on the centered zero-momentum sector. Consider **one** circle of total length $b+B$ with positive closing kernel $\Pi K^B$ on the long arc. Its pair density is
$$
               K^b(x,y)(\Pi K^B)(y,x)/h_0(B+b)                      \tag{9}
$$
against product row Haar. The Perron powers cancel. Equivalently integrate the actual two bridges, averaging the translation on the long one before normalizing. If sampling the closing shift first, its probability is proportional to $\operatorname{Tr} U_g K^{B+b}$, not uniform.

For each nontrivial momentum character $p$ of order $d_p$, take every measurable gauge-invariant phase $u$, $|u|=1$, transforming by $p$. Take as $A$ the preimage of a half-open arc of angular fraction $\theta_p=\lfloor d_p/2\rfloor/d_p$. Every spatial orbit off a null set has exactly this fraction in $A$, with $1/3\le\theta_p\le1/2$. Let $\kappa$ be the infimum of $\Pr_{(9)}\{X\in A,Y\notin A\}$ over these tests. For the true centered norm $\rho_b=\|P^b\|_{\mathbf1^\perp}$,
$$
  1-\rho_b\ \ge\ 4(1-a)\,[\kappa-2(h_0(B)-1)]_+^2.                \tag{10}
$$
Indeed inserting the two bounded indicators as multipliers in (9), replacing $\Pi K^B$ by $|\Omega\rangle\langle\Omega|$ costs at most $h_0(B)-1$ in the numerator by trace norm. The denominator adjustment costs at most as much. The resulting crossing probability is stationary.

For a unit eigenvector $f$ of $P^b$ of nontrivial momentum $p$ with eigenvalue $\lambda>0$,
$$
 (1-a)\operatorname{Var}_\mu |f|\le1-\lambda,\qquad
             \langle u,P^b u\rangle\ge\lambda(E_\mu|f|)^2,
 \qquad u=f/|f| .
$$
Use the chord inequality for absolute values in the stationary Dirichlet form and the nonnegative spectrum respectively. Complete $u$ on its zero set by a measurable phase with the same character, using a representative of each free orbit. One can order the translated plaquette lists lexicographically, with ties null. Averaging the arc origin uniformly, the fraction separating two phases in the indicated direction is at most their shortest angular distance divided by $2\pi$, hence at most one fourth their chord. Cauchy bounds the averaged stationary crossing by
$\sqrt{(1-\langle u,P^b u\rangle)/8}$. This gives (10) on the charged spaces. The bound also covers the centered zero sector since the arc marginal in (9) is $\theta_p\le1/2$ by simultaneous translation invariance. No pointwise choice of the relative phase after seeing both rows was allowed in the test.

In the iterated order take $L=s/m$, $b=m$, $B\sim C_*m\log L$. The following **two open estimates** suffice.
$$
       h_0(B)-1\le L^{-\gamma+o(1)},\qquad
       \liminf_m\liminf_s\kappa>0,\qquad \gamma>0 .                 \tag{11}
$$
The first implies $\limsup_s a\le e^{-\gamma/C_*}$. Thus (10) gives some $\rho_m\le r<1$ for sufficiently large $m$ and then sufficiently large $s$. For $H_j=\operatorname{Tr}K^j$ and the paired heat $S_j=\sum_p(\operatorname{Tr}_p K^j)^2$,
$$
     H_{B+km}-1\le Vh_0(B)r^k,\qquad S_{B+km}\le H_{B+km}^2 .
$$
Indeed the shifted traces $\operatorname{Tr}U_g K^B$ are nonnegative by integration, so each character heat is at most $h_0(B)$. Taking $k=\lceil c\log L\rceil$ with $c>3/|\log r|$ gives power decay of the full excess, stronger than the log allowance in [GA30.5](activation30.md). Neither an independent repetition nor an estimate of a tiny stationary mass is needed in the balanced test. This is a uniform infimum over events, with no claim of an efficient empirical verification. The zero-sector estimate still sees arbitrarily rare invariant events.

As a separate finite option for the **first** estimate, take even $B=2t$, the positive matrix of [PG217](gram217.md), $Y=M^t/\|M^t\|_{\rm HS}$, $C=\Pi Y$, $W=\|C\|_{\rm HS}^2$. Then $W/\|C\|_{\rm op}^2=\widehat h_0(B)$ and $|\widehat h_0(B)-h_0(B)|\le e^{-V}$ at precision exponent one by PG217 (5). To sample $C^{\circ 2}/W$ choose $g,h$ with probabilities $\langle U_gY,U_hY\rangle_{\rm HS}/(V^2W)$, then **one** pair from their normalized entrywise product. On $n=\lceil L^\gamma\rceil$ independent repeats this costs $O(nV\log(2+\beta)+n\log V)$ label bits assuming exact sampling. [AH216 (3)](adhesion216.md) gives the first estimate for polynomial signed rank in $L$ at total entrywise error bounded away from one. The second test still uses the genuine law. This is the zero-momentum specialization of the projected-amplitude construction in [HP218](hopf218.md), which instead retains an axial list to avoid the balanced-event hypothesis.

## 6. Controls and decision

* Take one independent fair stationary refresh bit per spatial site with nonconstant one-step ratio $e^{-E/m}$ at fixed $E>0$. Include an independent uniform coordinate on $[0,1]$ per site, refreshed fully at each step, to make translations free almost surely without adding positive eigenvalues. The full heat is $(1+e^{-EB/m})^V$, so the first test succeeds at $C_* E>3$ with a suitable exponent. Every balanced event has stationary crossing at least $(1-e^{-E})\theta_p(1-\theta_p)$ at $b=m$, hence the second test succeeds by the trace comparison. Yet the shift is recoverable. The mean aligned signed-bit score is $e^{-E}$, every wrong shift has mean zero, and changing one independent site pair changes each averaged score by at most $4/V$. The bounded-difference estimate and a union bound over $V$ shifts give vanishing error. Thus (8) is compatible with a full gap.
* A stationary bit of arbitrary positive masses with energy $L^{-2}$ on which translations act trivially forces the first test to fail. On an even cube a fair bit exchanged by a nontrivial order-two translation character instead has $h_0(B)=1$. Its sign gives a balanced arc with crossing $(1-e^{-1/L^2})/4$ at $b=m$, so the second test fails. Here the bit is itself a phase with the indicated character. Extra independent continuous coordinates refreshed fully at every step again give a free action if desired. In the massless Bose cube omitting the zero oscillator, the two opposite lowest nonzero quanta together have zero momentum and energy $4\pi/L$. Already their contribution rules out (11).
* The unconditional result (1) holds for the interacting Wilson theory at every fixed $b,\beta$, including the volume-first logarithmic running. It rules out using the residual ambiguity of a joint translation estimator as a fixed-stride contraction. It does not imply that an equivariant orientation chosen from each row **separately** can be propagated with small error. The next test is a uniform lower in (10) for those separate orientations, or a direct heat bound on the extra characters of HP218. No assertion at $b\asymp m\log L$ follows from (1). The support and local inverse norms in (3) were fixed before increasing $s$.

### Sources and scope

The prior [source record](sources217.md) and the [pinned OpenAI texts](reading-openai.md#sources-and-scope-of-the-reading) distinguish tensor comparison from arithmetic input. At openai/math revision d8a83e95f2784780115951f4e26343f0de305676 the Euclidean introduction lines 12–118 charge a shared label once at its placements. Arithmetic main.tex 432–520 separates disjoint surviving blocks before a norm comparison, and 2013–2064 charges correction locations. The adelic comparison main.tex 368–459 and simultaneous version 683–780 require compatible functionals and a common underlying object. In the Dedekind application main.tex 444–512 the second digit leaves all signal choices possible after one difference is fixed, while 2170–2220 and 5813–5876 distinguish the global cost and the price of choosing activated positions. Here the independent uniform translation has exactly that masking property on a single row. On the joint law (7) charges the **same** positions on both rows, and (8) proves the mask fails. No arithmetic conclusion is used. See also the distinct [Alpöge reading record](reading-alpoge.md#what-was-read) on multiplicity and a common period.

For context compare Haruki Watanabe and Masaki Oshikawa, [*Absence of Quantum Time Crystals*, equations (5)–(7)](https://arxiv.org/pdf/1410.2143#page=3), on spatial averages and locality of a Hamiltonian double commutator. Here locality of $-\log T$ is not assumed. The exact one-step intertwining and simultaneous two-word approximation replace that premise. Leonardo Giusti and Harvey B. Meyer, [*Thermal Momentum Distribution from Path Integrals with Shifted Boundary Conditions*](https://doi.org/10.1103/PhysRevLett.106.131601), use a shifted temporal closure to generate thermal momentum cumulants. Our claim concerns statistical recovery from a pair of open stationary rows. Compare the adjacent-row and assignment estimates [SH214](shapes214.md) and the local inverse on one crossing [HF147i](half147i.md). Searches of main and open PRs for Wilson with relative translation, alignment decoder, spatial averages and time invariance, paired heat or signed rank found no matching argument in the returned results. No priority, independent review or formal verification is claimed.

[Exact finite diagnostics](tensor218.py) exercise disjoint commutation and its same-site failure, the weighted closing law in (9), the failure of a uniformly sampled normalized shift, all balanced arcs in a two-orbit model and the partial contraction of §7 under every residual permutation of four binary coordinates. Run `python3 -I tensor218.py`. They do not bound the Wilson constants or prove the asymptotic claims.

## 7. One thermal pair at logarithmically growing separation

There is a quantitative estimate in a different law, the **ordinary thermal pair** used in [PM216](pair216.md). Assume the finite Wilson lower [HF147i (1)](half147i.md), $s\ge8$ even, $\beta\ge1$, even $B=2b\ge4$. For $g$ a spatial translation let $R=\|g\|_{\infty,\rm cyc}$. With absolute positive $c,C,D$,
$$
 r_g=\frac{\operatorname{Tr}U_g K^B}{H_B}
 \le\min\{1,\ \exp(C\beta B s^2-c R s^2 e^{-D B})\}.             \tag{12}
$$
In particular all shifts with $R\ge R_*=\lceil C'\beta B e^{DB}\rceil$ have $r_g\le e^{-c'\beta Bs^2}$ for a sufficiently large absolute $C'$. This includes arbitrary simultaneous shifts in the other two coordinates, with no order or divisibility condition on $g$.

**Cut two translated slabs.** Work temporarily with unnormalized physical transfers and face weights $e^{-\beta(1-\operatorname{Tr}U_p/2)}$. Denote the ordinary unnormalized partition by $Z_s(B)$. Choose an axis attaining $R$, reversing it if needed. For $R\ge8$ take an interval of $w=\lfloor R/2\rfloor$ consecutive vertex planes, with the full two transverse directions. The slab $Q$ and $Q+g$ are disjoint. Remove the spatial plaquettes crossing their boundaries in the one-step transfer. Also remove the temporal plaquette on each spatial edge joining distinct parts. The two slabs and the complement partition the vertices. Each crossing spatial edge is now a row variable with constant kernel one, a rank-one orthogonal projection for probability Haar. The vertex gauge integral factors among the three parts, since the deleted temporal factors were the only ones using two parts. Thus the new transfer is
$$
                 A\otimes A\otimes E
$$
with identical open slab transfers $A$ under identification by $g$, and $E$ the remaining transfer including the constant projections. All are positive semidefinite trace class by the same convolution and gauge projection construction as above. In each one-step kernel this deletion multiplies the original pointwise values by a factor between one and $e^{C\beta s^2}$, also with arbitrary endpoint rows. This counts both spatial half weights. In particular the comparison survives the twisted closing, even if the deleted spatial faces on the first row and on its shifted image do not match.

The twist permutes the spatial link coordinates. One full set of internal slab link coordinates goes into the other in that permutation. Contracting just these common coordinates joins two copies of $A^B$ into $A^{2B}$. The unused closing is a bijection between the remaining coordinate lists, hence a unitary on their product Haar spaces. Explicitly one can choose the direction of $g$ so the twisted integral contains $A^B(x,y) A^B(y,z)$, where $z$ is a block of the remaining input variables, and the other output variables are the rest of that same permutation. The variable $y$ occurs nowhere else. The trace norm of $A^{2B}\otimes E^B$ bounds the resulting trace in absolute value. Without the twist the deleted partition is $(\operatorname{Tr} A^B)^2\operatorname{Tr} E^B$. Consequently
$$
          r_g\le e^{C\beta Bs^2}
                \frac{\operatorname{Tr} A^{2B}}{(\operatorname{Tr} A^B)^2}.
                                                                    \tag{13}
$$
This step does not drop the gauge projection on the interior of either slab.

**Transfer the entropy lower to the open slab.** Put $z_w(l)=\operatorname{Tr} A^l$. On a periodic spatial box of lengths $sw,s,s$, cut along the first direction, first into $s$ open strips of width $w$, then separately into $w$ open strips of width $s$. Each cut costs at most $C\beta l s^2$ in log partition by the same face deletion. Closing each strip of width $s$ periodically costs the same order, with the added links integrated against probability Haar. Comparing both to the same original box and dividing by $s$ gives
$$
       |\log z_w(l)-(w/s)\log Z_s(l)|\le C\beta l s^2 .
$$
This avoids any remainder strip. By [HF147i (1)](half147i.md#1-bound) with its $a=B/2$, $n=2B$,
$$
 \frac{Z_s(B)^2}{Z_s(2B)}
 \ge \frac{Z_s(B) Z_s(3B)}{Z_s(2B)^2}
 \ge \exp(c s^3 e^{-D B}).
$$
The first comparison uses $Z_s(B) Z_s(2B)\ge Z_s(3B)$ by the positive spectrum. The face normalization differs from HF147i by a factor exponential in the period, which cancels in both ratios. Substitution at $l=B,2B$ in (13) proves (12), with small $R$ covered by $r_g\le1$.

**Heat and statistics.** On the single ordinary circle the two displayed endpoint rows have density $K^b(x,y)^2/H_B$. The Hellinger affinity of this density and its translate on the second row is exactly $r_g$ by kernel composition. For a uniform hidden translation, choose the most likely shift from those two rows. A wrong candidate at displacement $g$ beats or ties the true likelihood with probability at most $r_g$, by integrating the square root of the likelihood ratio. Thus one pair determines the shift to cyclic distance $R_*$ with error at most $V e^{-c'\beta Bs^2}$. For an a priori list of shifts mutually separated by at least $R_*$ the recovery is exact with the same error bound.

The character heats $h_p=\operatorname{Tr}_p K^B$ and the opposite-momentum heat $S_B$ obey
$$
 \frac{h_p}{H_B}\le\frac{h_0}{H_B}=V^{-1}\sum_g r_g,\qquad
 \frac{S_B}{H_B^2}=V^{-1}\sum_g r_g^2
 \le\frac{h_0}{H_B}\le C(R_*/s)^3+e^{-c'\beta Bs^2}.                \tag{14}
$$
For $Z_B=\operatorname{Tr}Q^2 K^B$ of [HP218](hopf218.md), the measure of translations for $Q^2$ is a mixture of uniforms on subgroups of size at least $s^2$ when $s\ge4$. These subgroups are the transverse planes, the annihilator of the order-two list, or their sum. The latter two have size at least $s^3/4$. Counting the ball of radius $R_*$ in each gives
$Z_B/H_B\le C(R_*/s)^2+e^{-c'\beta Bs^2}$ when $R_*\le s$.
For example at each fixed $m$, $\beta\asymp\log m$ and $B\sim c_0\log L$, $D c_0<1$, the upper in (14) is $L^{-3(1-Dc_0)+o(1)}$, and the upper on the axial ratio has exponent $-2(1-Dc_0)$. This is a **relative** heat upper. In that range the ordinary heat can be enormous, as the entropy lower itself shows. At the target $B\sim C_*m\log L$ with $C_*$ fixed through refinement, (12) becomes vacuous. It does not supply (11).

**Cost of resolving the short shifts.** For all $g\ne0$ there is also a uniform bound $r_g\le1-c e^{-D_1 B}$, with possibly different absolute constants. Here use [BL132i (3)](band132i.md) and [HF147i (6)](half147i.md) on a single elementary square and its translate. Let $f=\cos(\lfloor\sqrt\beta\rfloor\theta)$ for the plaquette with half trace $\cos\theta$ and $F=f-f_g$. Condition on all but one unshared edge of the first square to get $E F(X_0)^2\ge v_0>0$ by BL132i. In the physical eigenbasis of $K$, put $w_{ij}=\lambda_i^B|F_{ij}|^2/H_B$. By the single-square inverse bound in HF147i and the squared triangle inequality, $\sum w_{ij}\lambda_i/\lambda_j\le4K_2$, where only strictly positive physical eigenvalues occur. Therefore for $a=\min(1/2,v_0/(8K_2))$,
$$
 E F(X_0)F(X_b)=\sum w_{ij}(\lambda_j/\lambda_i)^b
                         \ge (v_0/2)a^b .
$$
By translation and time reversal this is twice the difference in expectations of $f(X_0)f(X_b)$ under the aligned and shifted density. That difference is at most $2\sqrt{1-r_g^2}$ by Cauchy on the sum and difference of square roots. This proves the bound. With $n$ independent ordinary thermal pairs and **one common** unknown shift the affinity becomes $r_g^n$. Thus $n\ge C e^{D_1 B}\log V$ suffices for exact recovery with error tending to zero by the same union bound. In particular $B\sim c_0\log L$ costs a polynomial number of pairs. This experiment does not implement independent projected repetitions in [PG217](gram217.md) or HP218. Reusing the mask is the point being tested.
