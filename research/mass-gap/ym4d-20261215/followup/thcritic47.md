# TC47. Local invariant states cost separate eigenvalues on an auxiliary cube

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, thcritic47. Same-family research probe of [TH47](theta47.md), draft SHA-256 a2f96430431a2ff27f713332801621f258b5a386a070e2f709884891934b306a. No independent verification. Inputs are [MX46 (1), (4), (6)](mixcritic46.md), the one-origin case of [ZC46 (3)](zcritic46.md), and, where indicated, [SL47](lag47.md) and TH47. Use the same unretuned pure isotropic Wilson SU(2) model in four dimensions, half trace, probability Haar and stationary time first at each even spatial side. No phase selection.

## 1. A bound without a polynomially small tail

Let $m=1/a\to\infty$, $n\ge s$ even, $S=s/m\to\infty$, $j$ even, $T=j/m\sim C_*\log S$, $0<C_*<\infty$. Use the ordinary physical Perron normalization on each box. For $R=R_s$ denote its decreasing neutral eigenvalues by $\ell_1=1,\ell_2,\ldots$ with multiplicity and put $H_t=\operatorname{Tr}\Pi_0 R^t$. Suppose $H_j=O(1)$. Consider any matched strongly continuous positive-energy completion of bounded positive-time local predictions on **$n$**, including the constant, with convergence of each finite Gram list and its fixed positive time shifts as in [PC46](compact46.md). Let $P_0$ be its invariant projection and $k$ any positive integer at most its rank. Then
$$
 \liminf \ell_k^s>0,\qquad
 \operatorname{rank}P_0\le\lfloor\liminf H_j\rfloor,\qquad
 \operatorname{spec}H_{\rm lim}\cap(0,3/C_*)=\varnothing.              \tag{1}
$$
The last assertion follows directly from MX46 (6) with $\delta=0$, by $Z_j(s)\le8H_j$ and monotonicity. In particular the two-dimensional upper in TH47 §3a needs only $\liminf H_j<3$ under this budget and has the full edge. If just the liminf is finite one can restrict to a subsequence attaining it for the last two assertions. No statement on unmatched sectors follows.

At the actual [MC35 §4](matching35.md) calibration of TH47, write $Y=S^3(\xi_m^{(2)})^T$ as there. We have the stronger charge
$$
              H_j\ge k-O_k(T/S)+cY.                               \tag{2}
$$
Indeed TH47 §3 already gives $\operatorname{Tr}_0 R^j 1_{\{R^m<\gamma\}}\ge cY$ before deleting a state, with $\gamma<1$ fixed. The first $k$ terms in (1) are outside this range eventually and each contributes at least $1-O(T/S)$. Constants can depend on the matched sequence. Merely subtracting $k$ from a heat lower estimate need not preserve $Y$.

## 2. An ordinary-circle estimate with the return through the seam

Take a finite list of real gauge-invariant marks $|F|\le1$ in $[0,d]\times[-d,d]^3$, with common even $d\asymp m$ leaving room also for a fixed positive forward shift of all the marks. Choose an even $h\ge64d$ of order $m$ and an even pitch $p$ a sufficiently large fixed multiple of $h$ as in ZC46. Define
$$
 r=\lfloor\sqrt S\rfloor,\qquad
 G=r^{-3}\sum_{b\in\{0,\ldots,r-1\}^3} U^{pb}F.
$$
Write $P_n,P_s$ for stationary laws, $Q_s$ for the ordinary $s^4$ torus. Star on a mark denotes time reflection in $d/2$, including link reversal. For $G_\pm=(G\pm G^*)/2$ on the ordinary torus,
$$
 Q_s G_-^2\lesssim r^{-3},\qquad
 Q_s|G-U_0^uG|^2\lesssim(1+u/h)r^{-3},\qquad d\le u\le s/2.            \tag{3}
$$
Here $U_0$ is one-step time translation. To see this, [ZC46 (3)](zcritic46.md) on $s$ with just one origin and one visit in each projection gives
$$
 Q_s|(1-U_0^h)^8G_\pm|^4\lesssim (Z_{s/2}(s)^2/Z_s(s))r^{-6}.
$$
Thus its second moment is $O(r^{-3})$. This is the torus estimate before the half-time square. We need its consequence on this circle, where the stationary spectral formula alone would miss one orientation.

For $B=G_\pm$ set $C(u)=Q_s[B\,U_0^u B]$, $N=s/h$, $\eta=d/h$. Since $K_B^*=\pm K_B$, expanding the ordinary trace in real eigenvectors gives for $d\le u\le s-d$
$$
 C(u)=\pm\int [z^{u/h-\eta}+z^{N-u/h-\eta}]\,d\nu(z),\qquad
 C(0)\ge\int(1+z^{N-2\eta})\,d\nu(z).
$$
For each unordered pair of **ordinary** eigenvalues $a\ge b$, $a>0$, take $z=(b/a)^h$ and weight $a^{s-2d}|(K_B)_{ab}|^2/Z_s(s)$ using the corresponding indices, halved for a diagonal entry. Use $0^0=1$. The contact inequality is Cauchy at $u=d$. Pairs with both eigenvalues zero contribute nothing.

Put $c_i=\binom{16}{8+i}$. The squared eighth difference costs $c_0 C(0)+2\sum_{i=1}^8(-1)^i c_i C(ih)$. The odd case has a nonnegative off-contact sum by alternation since the bracket decreases to the midpoint, proving the first bound in (3). For the even case write $\Delta=C(0)-\int(1+z^{N-2\eta})d\nu\ge0$ and
$$
 A(z)=c_0+2\sum_{i=1}^8(-1)^i c_i z^i .
$$
The Poisson integral of $|1-e^{i\theta}|^{16}$ gives $A(z)\ge c_0(1-z)/(1+z)$, since the Fourier coefficients are $(-1)^i c_i$ and this is the minimum Poisson weight times the mean. Also $A(z)+A(1/z)=2z^{-8}(1-z)^{16}\ge0$. After the contact excess $c_0\Delta$ the integrand is
$$
 z^{-\eta}\big[A(z)+z^N A(1/z)-c_0(1-z^\eta)(1-z^{N-\eta})\big]
 \ge c_0(1-z^N)\left[1-\frac{2z^{1-\eta}}{1+z}\right]
 \ge \tfrac14 c_0(1-z^N)(1-z).
$$
Use $2\sqrt z\le1+z$, $\eta\le1/4$, and continuity at zero and one. This keeps the vanishing factor $1-z^N$. Consequently
$$
 C(0)-C(u)=\Delta+\int(1-z^{u/h-\eta})(1-z^{N-u/h-\eta})d\nu
 \lesssim(1+u/h)r^{-3}.
$$
Use stationarity and the odd bound to conclude (3). No divisibility by $h$ is needed.

For events $A$ on this common row slab or a pair of such slabs of total span $w\le s/2$, with the neutral closure seam outside, write $Q_s^0$ for the neutral circle probability of TH47. We use both comparisons below.
$$
 D(P_n\Vert Q_s^0)_{\rm half\ box}=O(1),\qquad
 Q_s^0(A)^2\le (Z_s(s)/H_s) Q_s(A).                              \tag{4}
$$
The first is TH47 §2 on the strict interior, valid also for growing records fitting there. It holds with $Q_s$ by MX46 (1). For the second, split the numerator trace as $\operatorname{Tr}(\Pi_0 R^{s/2} R^{s/2-w} K_A)$. The second Hilbert–Schmidt norm squared is $\operatorname{Tr}(K_A^* R^{s-2w}K_A)\le Z_s(s) Q_s(A)$ by the reflected pair and Cauchy. The first squared norm is $H_s$. Use this for the gauge-invariant events here. In particular (3) implies $G-U_0^{s/2}G=o(1)$ in $Q_s^0$ probability by two shifts $\lfloor s/4\rfloor,\lceil s/4\rceil$. Both spans separately fit. All these marks commute with the flat action so translating their common interval inside the seam does not change its law. A single comparison for a pair of span $s/2+d$ would exceed the available width.

## 3. From a spatial mean to the entire invariant Gram matrix

For each $F$ let $g$ denote its limiting prediction. Then for any pair from the list
$$
              \lim P_n(G_i G_l)=\langle P_0g_i,P_0g_l\rangle.       \tag{5}
$$
First use MX46 (4) with its length $\mathfrak l\asymp m S^{2/3}$ rounded even, for each diagonal shift of at most $pr=O(m S^{1/2})$. The two counts there have orders $S^{1/3}$ and $S/\log S$. At fixed $0<E<1/C_*$ every term tends uniformly to zero. Both diagonal signs follow by spatial reflection. Since the pitch is even every axial shift is a product of two such commuting diagonal shifts. Thus the spectral projection through $E$ on $n$ of $V_n(G)-V_n(F)$ tends to zero in norm, by averaging. Translations commute with this projection.

For fixed $b>0$ let $u=\lceil bm\rceil$. By (3) and the entropy comparison to $Q_s$, $G-G^*$ and $G-U_0^{d+u}G$ tend to zero in $P_n$ mean square. Indeed all supports fit strictly inside the same half box and $P(A)\log(1/Q(A))\le D(P\Vert Q)+\log2$ transfers vanishing probability. The marks are bounded. Hence
$$
 P_n G^2=P_n[G^* U_0^{d+u}G]+o(1)
     =\langle V_n(G),R_n^u V_n(G)\rangle+o(1).
$$
Replacing both predictions by those of $F$ costs $o(1)+2e^{-bE}$. Take cutoff limits at each fixed $b$ and then $b\to\infty$. Polarize to obtain (5), including constants. In particular the centered zero weight equals the limiting **raw variance** of this spatial mean. The construction uses one field at each cutoff.

## 4. Each surviving value consumes a state

Pass to a subsequence where every $\ell_i^s$ converges, with positive limits $\lambda_1,\ldots,\lambda_t$. Here $1\le t<\infty$ since every positive limit contributes one to $\liminf H_j$. The tail of the neutral trace at any power $b\ge s/3$ is at most $H_j\ell_{t+1}^{b-j}=o(1)$. Put $D=\operatorname{diag}(\sqrt{\lambda_i})_{i\le t}$. Take the real eigenbasis in stationary coordinates. For the vector of spatial means $\mathbf G$ and continuous real $f$ on its compact value cube let $M(f)$ be a subsequential limit of the $t$-dimensional compression of $K_{f(\mathbf G)}$. A further subsequence works for all $f$ by polynomial density and norm domination. Write $\mu^0,\mu$ for joint weak limits of $\mathbf G$ under $Q_s^0,P_n$, respectively.

Each $M(f)$ is also the limit of $J^* f(\mathbf G)J$, where $J$ is the isometry from $\mathbb R^t$ to the stationary path space on $s$ given by the first $t$ eigenfunctions evaluated at the initial slice. Indeed the terminal evaluation differs in operator norm from $J$ by at most $\max_{i\le t}\sqrt{2(1-\ell_i^d)}=o(1)$. In particular $M(1)=I$ and $M(f^2)\ge M(f)^2$. The single insertion trace and the two insertions separated by half a circle give
$$
 (\operatorname{Tr}D^2)\mu^0(f^2)
     =\operatorname{Tr}D^2 M(f^2)
     =\operatorname{Tr}D M(f)D M(f).
$$
The last identity uses (3)–(4), uniform continuity, the two empty powers $s/2-d$ and the vanishing trace tail. Subtracting gives
$$
 0=\operatorname{Tr}D^2(M(f^2)-M(f)^2)+\tfrac12\|[D,M(f)]\|_{\rm HS}^2 .
$$
Both terms are nonnegative and $D$ is invertible. Thus $(I-JJ^*)f(\mathbf G)J\to0$ in norm by squaring, so $M(fg)=M(f)M(g)$ by inserting $JJ^*$. Simultaneously diagonalize $D$ and the real coordinate matrices. Polynomial approximation gives
$$
               \mu^0=\frac{\sum_{i=1}^t\lambda_i\delta_{a_i}}
                                {\sum_{i=1}^t\lambda_i}
$$
for their joint coordinate values $a_i$, with repetitions allowed. By (4) the support of $\mu$ lies in this same finite set. Indeed apply binary entropy to complements of fixed neighborhoods and then shrink the neighborhoods. By (5) every invariant Gram matrix has rank at most $t$. Finite lists, real and imaginary parts and closure give $\operatorname{rank}P_0\le t$. Applying this argument to any subsequence on which $\ell_k^s$ would tend to zero proves (1).

## 5. Transfer when the stationary law on the auxiliary side has a simple vacuum

Suppose in addition that on side $s$,
$$
                   -\log(1-\ell_2^j)=o(\sqrt S).                  \tag{6}
$$
By [SL47 (3)](lag47.md), the limiting variance under $P_s$ of each $G$ above is zero. In detail, take any subsequence and extract converging means and spectral measures for the original bounded local predictions on $s$, using compactness in the variable $e^{-E}$. One can give the finitely many marks a fixed extra positive time buffer by translating them forward before this entire argument. This leaves the raw variance of the shifted mean unchanged, multiplies the spectral predictions by a fixed physical delay, and removes any loss of norm at energy infinity. The resulting Gram limit on their time translates and the constant is strongly continuous by dominated convergence. Apply SL47 to the centered predictions there and (5) with $n=s$. This works on every subsequence.

Here is an extra sufficient input to transfer simplicity to $n$. For each fixed $0<c<1$ require
$$
 \liminf\inf\{\|\psi\|_{L^1(\pi_s)}:\|\psi\|_{L^2(\pi_s)}=1,\quad
                       \psi\in\Pi_0 1_{\{R^s\ge c\}}L^2(\pi_s)\}>0. \tag{7}
$$
Indeed pass to a subsequence where the stationary means converge to $a$. Any $a_i\ne a$ in §4 gives a fixed unit vector $v$ in the simultaneous basis with $\|(\mathbf G-a_i)Jv\|_2\to0$, by the first and second coordinate moments. Outside a small ball about $a_i$ the squared mass of $Jv$ vanishes, and that ball has $P_s$ probability tending to zero. Cauchy gives $\|Jv\|_1\to0$, contradicting (7) with $c<\min_i\lambda_i$. Thus (5) has rank one including the constant. Uniform integrability under $\pi_s$ of the neutral diagonal density $(R^s\Pi_0)(x,x)$ relative to $\pi_s$ suffices for (7), by pointwise spectral Cauchy, $|\psi(x)|^2\le c^{-1}(R^s\Pi_0)(x,x)$. A trace bound alone gives only an integral.

At the actual calibration $H_j\le2$ or $H_{2j}/H_j^2\ge1/2$ gives (6) for every feasible fixed $C_*$ by TH47 (1) and [SP46 (1)](swap46.md), since $Y=S^{3-C_*|\log\xi^{(2)}|+o(1)}$. When $s=n$, SL47 directly suffices. For $s<n$, (7) is additional. In these threshold cases $H_j\le2$ and any failure of transfer requires $t=2$. Then $Jv$ above must be asymptotically orthogonal to the constant since its $L^1$ norm vanishes. Thus a positive lower $L^1$ bound just on the normalized real second eigenvector when $\ell_2^s$ stays positive suffices.

### A bounded test for the exceptional sector

Under (6) one can test a sufficient condition for (7) without a stationary sampling oracle. For an even period $v$ let $\nu_v$ be the actual first marginal of the neutral opposite pair of [L29 §1](lift29.md) on $s$. Take a separate even period $b\ge j$ with $H_b\to1$. For example $b=j\lceil \exp(\sqrt S)\rceil$ suffices since
$$
     H_b-1\le(H_j-1)(\ell_2^j)^{b/j-1}.
$$
At the calibrated half or heat threshold just discussed, $b=j\lceil S^{1+C_*|\log\xi^{(2)}|}\rceil$ already suffices by $1-\ell_2^j\ge cY$. From independent circles draw $x\sim\nu_j$, $y\sim\nu_b$. For spatial Haar diagonal kernels $d_v(x)=(T_s^v\Pi_0)(x,x)$ of the **unnormalized** physical transfer $T_s$, put
$$
 A=d_j(x)d_b(y),\qquad B=d_b(x)d_j(y),\qquad
       a_{jb}=E\frac{2\sqrt{AB}}{A+B}
             =\left(\int\sqrt{d\nu_j\,d\nu_b}\right)^2.             \tag{8}
$$
Swap $x,y$ to replace the sampling density by the equally weighted mixture. This proves (8) with no partition constants needed in the score. It lies in $[0,1]$, with zero assigned to a null denominator. This uses two independent actual closure mixtures and exact marginalized diagonal kernels. There is no cheap sampling or marginalization claim.

If (7) fails, along a subsequence take its unit vectors with $\|\psi\|_1\to0$ and fixed $c>0$. Then $E=\{|\psi|>1\}$ satisfies $\pi_s(E)\to0$, $\int_E|\psi|^2d\pi_s\to1$. Relative to $\pi_s$,
$$
 \frac{d\nu_j}{d\pi_s}=\frac{\sum_i\ell_i^j|\psi_i|^2}{H_j}
            \ge \frac{c^{j/s}|\psi|^2}{H_j}
$$
by spectral Cauchy in an orthonormal neutral eigenbasis $\psi_i$. So $\nu_j(E)\ge 1/H_j-o(1)$. By the vacuum term $\|\nu_b-\pi_s\|_{\rm TV}\le 1-1/H_b=o(1)$. Cauchy on $E$ and its complement gives $a_{jb}\le1-1/H_j+o(1)$ on this subsequence. Thus $\liminf(a_{jb}+1/H_j)>1$ suffices for (7), as does $\liminf(a_{jb}+H_{2j}/H_j^2)>1$. In particular at the actual calibration on an auxiliary side, **$H_j\le2$ or $H_{2j}/H_j^2\ge1/2$, together with $\liminf a_{jb}>1/2$, suffices for simplicity on $n$ and the full edge in (1)**. The two half tests measure different laws.

## 6. Adversarial reading and controls

I found no failing step in the stated TH47 implications given the named inputs. The following details affect their scope.

* In §§1–3 the cost of the neutral mixture is paid once in entropy. The $k$ repetitions are insertions on a single circle. The estimate $(1+\lambda u)P R^{2h}P$ is valid for either sign of $u$ because $1+\lambda u$ stays positive. The temporal shifts have to act at both ends of $A$. Dropping the far powers is justified only on the specified near-vacuum inputs. HF46 bounds the subtracted norm on $n$. The signed error $S^{-1/6}$ is negligible compared with $1/T$, even when $Y$ is tiny. The Gram trace uses the shorter ordinary period with both reflected widths included. The restricted output trace used in (2) avoids a loss on every low eigenline.
* In §3a the unit $\ell^1$ normalization of the separating functional keeps the same sup bound for arbitrary finite lists. The two sign parts of an excited eigenfunction may have very different norms. For either normalized part the Rayleigh quotient is at least $\ell_2^m$ since the cross term is nonnegative before subtracting it. This controls the two-dimensional approximation even for a rare part. The common density matrix for two waits is needed for cancellation. The stronger (1) uses neither the two-sign representation nor a bound on $W$.
* In §§4–5 the tail merge survives countable multiplicity by summability. For $2<H\le3$ use $d\ge1-2/H$ before absorbing the unsigned power. In (7) only $I-U$ has finite-rank support. In (9) the curvature estimate is anchored at the population eigenvalue. In its eigenbasis the expected squared column error is exactly $x_i(1-x_i)/k$ by independent rank-one idempotence. In the variance estimate the $i=0$ term vanishes with $v=m_0^{b-1}$, and for the remaining $v^2$ terms the summed weight is $1-x_0$. This gives $O(bd/k)$ after the stronger (5), including $b=2$. The one-sided sample bound gives no control of the cost of obtaining exact marginalized rows.
* A reversible sign with stationary masses $1-\epsilon,\epsilon$, and nonconstant eigenvalue $\exp(-1/s)$ has normalized centered $L^1$ norm $2\sqrt{\epsilon(1-\epsilon)}$. As $\epsilon\to0$ its minority mass vanishes in stationarity but stays positive on the $s$-circle. The product with $\lfloor S^3\rfloor$ modes of fixed physical energy $E$ has bounded $H_j$ for $C_*E>3$. The massless oscillator comparison of TH47 violates bounded heat already on the displayed momentum cube. These are tests of individual inputs outside Wilson theory.

[Finite controls](thcritic47.py) · [output](THCRITIC47.txt). The rational stencil check caught the need to keep $N-2\eta$ in the contact subtraction in §2. The proof uses the [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md) and its [handoff](sources46.md). A targeted main and open PR search for “Wilson thermal rank transfer” returned no hits. A literature screen on Wilson transfer, vacuum degeneracy and spatial averages supplied no imported theorem. Neither the thermal upper at the unchanged crossing nor (7) or its sufficient test (8) is established here. Identification with a full Yang–Mills construction and independent review remain open.
