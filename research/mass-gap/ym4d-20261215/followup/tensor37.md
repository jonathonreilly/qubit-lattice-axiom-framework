# AT37. Local transitions from an entire slow band

16 December 2026 UTC. OpenAI GPT-6.3 Astra, max, tensor37. Working argument on ordinary isotropic Wilson SU(2). The heat hypothesis in [GA30.5](activation30.md) remains open. Under it the estimate below applies to inputs anywhere in the physical band of energies at most $1/L$, including after arbitrarily long waits. It improves the vacuum power in [VM36 (4)](matching36.md). Integrated by lead37 after a same-family adversarial reading by tensorcheck37, also OpenAI GPT-6.3 Astra at max. No independent or formal verification.

## 1. Statement

Use the actual positive transfer $R$ normalized by its Perron top, with the vertex projections included, $H=-a^{-1}\log R$, $Z_j=\operatorname{Tr} R^j$, $L=an$. Spatial side $n$ is even. Use the stationary $L^2(\pi)$ representation, equivalently the Haar representation by multiplication by the positive unit Perron vector. A real bounded local gauge-invariant mark $F$ on times $[0,d_0]$ defines $A_F$ by inserting it in the $d_0$-step path kernel, initial slice as row. Thus $|A_F|\le R^{d_0}$ pointwise for $|F|\le1$, with the multiplication convention at zero width. Let $F_x$ be its spatial translate. Write $P=1_{[0,1/L]}(H)$.

Suppose $a\downarrow0$, $L\to\infty$, $2au\sim C_*\log L$ and $\log Z_{2u}\le L^{\delta+o(1)}$ with $0\le\delta<1$, $B=1-\delta$. For $0<\gamma<B$ and $0<e<3B/C_*$,
$$
 \sup_{g=Pg,\ \|g\|=1}\frac1{n^3}\sum_x
 \|1_{[L^{-\gamma},e]}(H) A_{F_x}g\|^2
 \le L^{-\kappa+o(1)},\qquad
 \kappa=\min\left(\frac{B-\gamma}2,\ B-\frac{C_* e}3\right).             \tag{1}
$$
This is uniform over marks of modulus at most one within any fixed physical support bound. The average may be dropped for a joint spatial momentum eigenvector $g$ since the summands then agree. For the vacuum this improves $(B-\gamma)(1-C_*e/(3B))/4$ in VM36. The estimate also holds for mixtures of the unit inputs and for $R^{j/2}g/\|R^{j/2}g\|$ for every $j\ge0$ without deteriorating with $j$. It does not divide by the probability of the support of $g$.

## 2. Paying for an arbitrary endpoint only once

Fix positive integer $u,h_i$. For the spatial step let $G$ be any real gauge-invariant mark of magnitude at most one on $[0,d]$, and put
$$
 D=4^{-3}\prod_{i=1}^3 (1-U_i^{h_i})^2
$$
with spatial shifts $U_i$. Take separate widths $w_i$ at least the respective slab widths of $G$ plus $2h_i$, grids of spacing $10w_i$, $M_i=\lfloor n/(10w_i)\rfloor$, and even $2\le r\le\min_i M_i$. For every unit $g$ of energies at most $E_0$,
$$
 \frac1{n^3}\sum_x\|R^{u/2}A_{(DG)_x}g\|^2
 \le \big(e^{2auE_0} Z_{2(d+u)}\sqrt{Z_{2u}}\big)^{1/r}
       \prod_i(Cr/M_i)^{1/2}.                                      \tag{2}
$$

First average over one product grid, with any common translation. On the stationary path of length $2d+u$, let $S$ be the grid average of the reflected and forward pair of $(DG)_x$ on opposite sides of the gap $u$. The grid version on the left is $\mathbb E\overline{g(X_0)}g(X_{2d+u})S$. The signed or complex endpoint weight has total variation at most one by Cauchy. Hence its absolute pairing to the power $r$ costs at most $\mathbb E |g(X_0)g(X_{2d+u})| S^r$. This step is needed even if the original diagonal pairing is nonnegative.

Put $h=|R^{-u}g|$, so $|g|\le R^u h$ and $\|h\|\le e^{auE_0}$. For $X$ a list of $r$ iid uniform grid positions, put $A_X=A_{\prod_{x\in X}(DG)_x}$ and $v_X=A_X R^u$. On the Hilbert space of Hilbert-Schmidt kernels set
$$
 B_1=\mathbb E_X |v_X\rangle\langle v_X|,\qquad Q_1(K)=R^u K |h\rangle\langle h|.
$$
The padded upper bound is exactly $\operatorname{Tr}(B_1 Q_1)$ by expanding $S^r$ on the **same** path. Now $\|Q_1\|_{\rm HS}=\sqrt{Z_{2u}}\|h\|^2$. Each $(v_X,v_Y)$ is $Z_{2(d+u)}$ times an ordinary periodic reflected pairing of the two products at gap zero. Thus
$$
 \operatorname{Tr} B_1^2\le Z_{2(d+u)}^2\prod_i(Cr/M_i)^r .
$$
Indeed [GA30.3–4](activation30.md) applies to that rectangle. In each direction use its own slab width and nearest distances, take the geometric mean of the three estimates on the squared entry and sum over the three independent coordinate lists. The one-axis exponent is $4/3$ and the count costs $(Cr/M_i)^r$ on side $i$. Cauchy on the kernel space proves (2) on the grid. Averaging the grid origin gives all $x$. No uniform bound on $g$ enters.

## 3. Two independently placed lists in the rotated trace

For a positive integer time step $h$ use $G=(1-U_0^h)^2 F/4$, $d=d_0+2h$. For two points $x,y$ suppose the spatial support slabs in one axis $i$ have common width $w$ and **both** empty gaps at least $u$. For $M=\lfloor n/(200d)\rfloor\ge2$ and even $2\le r\le M$,
$$
 \|P A_{G_x}^* A_{G_y}P\|
 \le C (Cr/M)^{1/2} (Z_{n-2u} Z_{2u})^{1/(2r)}.                    \tag{3}
$$
We use $n\ge4u$. To obtain this power, average the placement list **before** the diagonal Cauchy step of [MC35 (2)](matching35.md). Keeping a shared list across that square loses half the exponent.

Take $b$ the largest integer at most $n/4$ with $b\equiv n/2\pmod 2$, $v=(n-2b)/4$. The mark for $C_0=A_{G_x}^* A_{G_y}$ has temporal width $2d$. Place its initial time at $j=10dk$, $0\le k<M$, in $[0,b]$. Write
$$
 \Lambda(C_0)=M^{-1}\sum_j R^j C_0 R^{b-2d-j}.
$$
On $P$ we have $\|(1-R^m)P\|\le m/n$. Hence
$\|P(\Lambda(C_0)-C_0)P\|\le (b/n)\|P C_0 P\|$ by telescoping. This recovers the desired compressed operator from the moving average even on a coherent superposition.

For unit $f,g$ in $P$, apply the endpoint Hölder argument of §2 to their pairing with $\Lambda(C_0)$, now using $|R^{-v} f|,|R^{-v}g|$ on the padded ends. Let $K_X$ be the normalized width-$b$ insertion of the product over $r$ times $X$ drawn independently from this list. With $\bar K=\mathbb E_X K_X$ this gives
$$
 |\langle f,\Lambda(C_0)g\rangle|^{2r}
 \le e^{4v/n}\|R^v\bar K R^v\|_{\rm HS}^2
 =e^{4v/n}\mathbb E_{X,Y}\operatorname{Tr}(K_X^*R^{2v}K_Y R^{2v})         \tag{4}
$$
where the equality concerns the upper expression. There are two independent lists $X,Y$ on disjoint time intervals. The trace is $Z_n$ times an expectation on the ordinary $n^4$ torus, since $2b+4v=n$.

Read axis $i$ as transfer time. Let $H_1,H_2$ be its two width-$w$ insertions from the $x$ and $y$ slabs, respectively, each containing both lists. Their dependence on $X,Y$ is implicit. The periodic expression including $Z_n$ becomes
$\operatorname{Tr}(H_1 R^s H_2 R^t)$ with $s+t=n-2w$ and $s,t\ge u$, by isotropy. Set
$$
 V_1=R^{(s-u)/2}H_1^*R^{(t-u)/2},\qquad
 V_2=R^{(s-u)/2}H_2 R^{(t-u)/2},\qquad Q(K)=R^u K R^u .
$$
The trace equals $(V_1,QV_2)$. Cauchy for positive $Q$ on the kernel space including the list average bounds the absolute average by the geometric mean of $\operatorname{Tr}(B_j Q)$ for $B_j=\mathbb E_{X,Y}|V_j\rangle\langle V_j|$. Here $\|Q\|_{\rm HS}=Z_{2u}$. Fractional powers in this identity are spectral powers only.

For either $j$ the Gram entry between $(X,Y)$ and $(X',Y')$ is $Z_{n-2u}$ times an ordinary expectation on the torus shortened in axis $i$ alone. The gaps there are $s-u,t-u$. In the original time direction, each of the two separated intervals now has $2r$ independent positions. A singleton in either carries **one** temporal difference in the chosen slab. Reflected differences move with reversed step, which gives the same Cauchy bound by taking the opposite endpoint as base. The two intervals have mutual distance at least $2v$ and length at most $b$. Within each list interval the spacing is $10d$ and cyclic grid distance lower bounds ordinary separation in these units. Thus the simultaneous singleton displacements of GA30.3–4 apply in both intervals at once. Squared entries cost inverse fourth powers of the nearest grid distances with the usual $1+$ convention, apart from an absolute factor per label. The two counts multiply, giving
$$
 \operatorname{Tr} B_j^2\le Z_{n-2u}^2 (Cr/M)^{2r}.
$$
Hilbert-Schmidt Cauchy, (4), the $2r$-th root and absorption of $b/n$ prove (3). This rotation uses the ordinary circle even for charged input vectors. A flat-neutral heat bound may be used by first costing the factor eight of [J9](joint9.md).

## 4. Summing anisotropic momentum boxes

Take $h=\lceil L^\gamma/a\rceil$, $\ell=u+w$ with $w$ a common spatial width for $F$, enlarged to at least one link. Take $r=2\lceil1+\log Z_{2u}\rceil$. The heat factors after roots in (2)–(3) are bounded by constants since $Z_j$ decreases. Equation (3) costs $L^{-x_*+o(1)}$, $x_*=(B-\gamma)/2$.

Use the vector-valued array $z_x=A_{G_x}g$ in normalized counting measure. Take the discrete Fourier transform **in its label $x$**, not in $g$. Output energy commutes with these shifts of labels. For integers $1\le J_i\le 2L^{x_*}$, the squared norm of the array averaged over independent offsets $k_i\ell$, $0\le k_i<J_i$, is at most
$$
 (J_1J_2J_3)^{-1}+L^{-x_*+o(1)} .                                \tag{5}
$$
Indeed exactly equal offsets give the first cost. Distinct offsets have the two gaps in (3) in at least one axis, since $\max J_i\ell=o(n)$. On $|p_i|\le1/(J_i\ell)$ in radians per link these averaging multipliers are bounded away from zero by the real parts of their terms. A side with $J_i=1$ needs no frequency restriction.

Partition each coordinate into $|p_i|>1/(2\ell)$, with $J_i=1$, and dyadic bands $1/(2J_i\ell)<|p_i|\le1/(J_i\ell)$ with $J_i=2,4,\ldots,J_{\max}$, where $L^{x_*}\le J_{\max}<2L^{x_*}$. The omitted innermost interval costs $O(L^{-x_*+o(1)})$ by (5) in that axis alone. For a remaining box set $J=\prod J_i$. Average the squared spatial difference multiplier of (2) over independent $1\le h_i\le\lceil 20 J_i\ell\rceil$. It is bounded below by an absolute constant throughout the box. Indeed the average exponential has modulus at most $\pi/(\lceil20J_i\ell\rceil |p_i|)\le\pi/10$, and Jensen bounds the fourth moment from below. Use widths $w_i=w+2\lceil20J_i\ell\rceil$, so $M_i\gtrsim L/(J_i\log L)$ and $r\le\min M_i$ eventually.

By (2) with $E_0=1/L$ and spectral inversion on output energies at most $e$, the squared weight there in this box is at most
$$
 L^{-(3B-C_* e)/2+o(1)} J^{1/2}.
$$
At the same time (5) bounds it by $C/J+L^{-x_*+o(1)}$. Balancing the two $J$-dependent terms at $J=L^{B-C_*e/3}$ bounds every box by $L^{-\kappa+o(1)}$. There are $O(\log^3 L)$ boxes. Finally
$$
 4 A_{G_x}= A_{F_x}R^{2h}-2R^h A_{F_x}R^h+R^{2h} A_{F_x}.
$$
On $g=Pg$ the difference from $(1-R^h)^2 A_{F_x}g$ after application costs $O(h/n)$ in norm. Its square is negligible and the multiplier is bounded below on $[L^{-\gamma},e]$. This proves (1).

## 5. Wider input, relative loss and limits

The same result holds with $P=1_{[0,L^{-\lambda}]}(H)$ for
$$
 \max(\delta,1/2)<\lambda\le1,\qquad
 d_*=\max(\delta,1-\lambda),\qquad 0<\gamma<\lambda-d_* ,
$$
replacing only $x_*$ in the minimum by $(\lambda-d_*-\gamma)/2$. In §3 take $b$ the largest integer $\le L^\lambda/(4a)$ of the required parity, $M=\lfloor b/(50d)\rfloor$, and use $2\lceil1+\log Z_{2u}+L^{1-\lambda}\rceil$ for the even order **there**. The compression error is at most $abL^{-\lambda}\le1/4$. The endpoint factor in (4) is at most $\exp(4vaL^{-\lambda})$ and is bounded after the root. The list intervals still have spacing $10d$ and mutual separation at least $2v$. The new $r/M$ is at most $L^{d_*-\lambda+\gamma+o(1)}$. In (2) keep the original order and put $E_0=L^{-\lambda}$. The squared final replacement error is $O(L^{2(\gamma-\lambda)})$. These costs give the stated power.

Here is the relative conclusion that follows at the cutoff. Let $W$ denote the array $A_{F_x}g$ and $W'=(1-R^h)^2 W$ with the normalized spatial norm of §4. The argument before division by the temporal multiplier shows
$\|1_{[0,e]}(H)W'\|^2\le L^{-\kappa+o(1)}$, including zero. If $\|1_{[0,E]}(H)W'\|^2\ge L^{-q+o(1)}$ for a fixed $E>e$, $0\le q<\kappa$, then for nonnegative integer steps $j,k$ with $c\ge0$, $aj\le c\log L$, $ak\to D>0$ and $c E<\kappa-q$,
$$
 \frac{\langle W',R^{j+k}W'\rangle}{\langle W',R^j W'\rangle}
 \le e^{-ak e}+L^{-\kappa+q+c E+o(1)}.                             \tag{6}
$$
Indeed the denominator is at least $e^{-ajE}L^{-q+o(1)}$. This statement is uniform for any preceding wait on the input $g$ in the band, provided the displayed overlap condition holds for the normalized input after that wait. For unrestricted **output** waits a small absolute error does not suffice. A second component of squared weight $L^{-10}$ at energy $L^{-2}$ alongside one at energy one eventually dominates even after the temporal difference. For a fixed limiting positive-energy spectral measure obtained by matching the arrays in (1), the interval $(0,3B/C_*)$ is empty by testing compact subintervals, so every positive-energy vector generated by these limits contracts after all waits. Zero energy requires its own test.

For a genuine massless control use the free scalar of [GI35 §3](geom35.md) with the constant oscillator removed and a sine of a smeared field with nonzero integral. The first Gaussian degree alone gives squared weight at least a fixed positive constant on a sufficiently small **fixed** shell $0<\eta\le|p|\le2\eta<e$. Indeed the coefficient measure is $e^{-\operatorname{Var}\phi(f)} |\widehat f(p)|^2/(2L^3|p|)$ and the shell has order $L^3$ modes. It violates (1) already for the vacuum. Its log heat at $C_*\log L$ is at least order $(L/\log L)^3$ by counting oscillators. Conversely, an independent extra two-state transfer of physical energy $L^{-2}$ adds at most $\log 2$ to log heat. A visible system with a fixed gap above $e$, observed only through its own marks, can obey (1) even on both states of that extra factor. Thus (1) does not exclude a hidden vacuum. On Wilson itself [CW36](charge36.md) gives charged trials in a specific very weak regime. Neither their regime nor GA30.5 has been proved for the [MC35](matching35.md) tuning.

The same estimate controls arbitrary contractions of the location labels. Write $T_Fg=(A_{F_x}Pg)_x$ with the normalized counting norm, $\Pi=1_{[0,L^{-\gamma})}(H)$, and let $D$ act on the label space with $\|D\|\le1$. For any two eligible bounded marks and integer $s\ge0$,
$$
 \|T_F^* (D\otimes(R^s-\Pi)) T_G\|\le
     as L^{-\gamma}+L^{-\kappa+o(1)}+e^{-ase}.
$$
Split the output spectrum into the three regions of (1). On the middle region use (1) on each side and take the product of the two square roots. On the others use contraction of the insertions. Thus even a momentum projection or translated pairing of the labels sees the same low projection for $as\to\infty$ and $as=o(L^\gamma)$. This leaves the contents of that projection unresolved.

## 6. What was transferred and what it costs

The lists are independent auxiliary locations conditional on the field. In (4) the two lists remain independent after fixing the **whole** torus. One still evaluates the two products on that one field. A weight or conditioning chosen after seeing the lists can destroy this independence. The suppression from moving singleton slabs is a bound on the integrated ordinary Wilson law. We do not claim them on a pinned exterior. A genuine restriction of $g$ to an event need not preserve its energy band. In (2) it is the cost $\|R^{-u}g\|^2$ that must then be justified.

Each of the $r$ sampled locations contributes one mark on each side of the time gap. The endpoint norm and heat are paid once before the root. This is an exact moment comparison. For example the random variable for the normalized rotated trace in (4), with both lists and all Wilson links drawn, has modulus at most one. Its sample mean from $N$ iid full experiments has mean square error at most $1/N$. If its nonzero mean is $p$, Chebyshev suffices with $N\ge1/(\varepsilon^2\eta p^2)$ for relative tolerance $\varepsilon$ and failure probability $\eta$. At $p=e^{-c r}$ this sufficient count is exponential. Resampling locations alone does not divide the variance of the conditional mean over fields. Exact independent Wilson sampling is an extra requirement for that experiment.

Source search used the [saved OpenAI readings](reading-openai.md), [round 36](sources36.md), the Wilson notes above, GitHub main and open PRs for Wilson transverse reflection and pressure, and the literature on transfer momentum and chessboard estimates. See Jürg Fröhlich, Robert Israel, Elliott H. Lieb and Barry Simon, [Phase Transitions and Reflection Positivity I, §4, Theorem 4.1](https://www.math.caltech.edu/SimonPapers/93.pdf), for the cyclic multilinear reflection inequality. Here the displacements use GA30. No external arithmetic statement is used as a Wilson estimate. The following proof passages were read directly in openai/math at d8a83e95f2784780115951f4e26343f0de305676.

* [Euclidean geometry, ew.tex 47–116](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L47-L116). The copying inequality starts with an exact common label. Interpolation imposes an integer equation, two degenerations return a diagonal, and powers absorb the alphabet overhead. In (4) copying one realized list would force shared coordinates across the reflected intervals.
* [Arithmetic tensor geometry, main.tex 2373–2418](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2373-L2418). For a modular flat and positive Frobenius cosine, common permutations and independent sign tables project onto the target line. Variance on powers costs the inverse squared cosine per copy. We instead use a positive Gram form on the actual insertion kernels, with the endpoint as a rank-one test.
* [Adelic comparison, main.tex 7629–7667](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L7629-L7667). The swap proof uses disjoint copy pools and contracts their barycenters. Our two lists serve the disjoint placement role. Cauchy follows the averaging, so the two placement counts survive.
* [Simultaneous comparison, main.tex 2215–2352](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L2215-L2352). The entropy bound for an extra tap selects a type after adding the tap, and charges the loss of entropy of that same type at the rear point. Our two tests in §4 must hold on one momentum box before selecting the cheaper upper bound.
* [Dedekind zeta, main.tex 7249–7288](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7249-L7288). The triangular comparison for a digit perturbed by a carry uses independence of the new digit from the entire auxiliary context before paying to remove the extra read. Here only the location randomness has that independence. There is no freely replaceable second Wilson field.

[Finite checks](tensor37.py) and [output](TENSOR37.txt) test signed Hölder, padding, the independent-list square by direct enumeration and transfer rotation of a small Ising torus, and the frequency balance. They include failures on dropping endpoint absolute values and on using the same reflected list. They do not simulate Wilson dynamics. Next bound the heat on the matched sequence or quantify the low-to-low matrix elements that (1) leaves inside the shrinking interval.
