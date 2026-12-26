# HS210b. Shared spectral thresholds inside one Wilson row

26 December 2026 UTC. Working estimate. The [earlier purity chain](balance109.md) uses a second period and changes the probabilities of the branches. [SC207](offset207.md) uses two opposite displays, histories, clocks and a spatial sum. Here a single **fair** binary address and a single spectral threshold suffice. The probes act on Hilbert space. They need not be ordinary positive functions of a sampled field. The key cost is a squared compression onto the *same* subspace on both sides. Equation (7) tests the entire normalized spectrum without an overlap threshold. We have no exponential upper for its retained part.

## 1. Statement

Use probability Haar and the isotropic pure four-dimensional Wilson SU(2) cost $\beta(1-\operatorname{Tr}U_p/2)$, $\beta\ge1$, side $s\ge4$, even period $B\ge4$. Write $R$ for the self-adjoint row transfer including both spatial halves and all time transports divided by its actual Perron value, positive as in [SP192 §1](spectrum192.md). Work in raw Haar row space, retaining all nonzero eigenvalues and their multiplicities. Set
$$
  G_B=\log\operatorname{Tr}R^B,\quad H_0=R^B e^{-G_B},\quad
  S_B=-\operatorname{Tr}H_0\log H_0,\quad n=2s^3+1.
$$
All logarithms in nats except binary dimensions. Direct spectral calculus gives
$$
     G_B\le S_B\le G_B+(B/2)(G_{B-2}-G_B).                      \tag{1}
$$
The right inequality is the secant upper for $-G'_B$ by convexity. Finiteness follows from the continuous Hilbert–Schmidt kernel.

For any real $r\ge1$ set $L=\lceil 64(\sqrt{\beta r}+r)\rceil$, $k=\lceil\log_2\sum_{j=0}^{L-1}(j+1)^2\rceil$, $D=2^k$, $M=nk$. Below we construct $M$ successive fair binary projections with normalized state $H$ at each prefix and balanced self-adjoint sign $X$ for the next split, so $\operatorname{Tr}HX=0$, $X^2=I$ on that space. For $t>0$ put $P_t=\mathbf1_{[t,\infty)}(H)$ and define
$$
 U(H,X)=\int_0^1\|P_t X P_t\|_{\rm HS}^2\,dt,\qquad
 J=\sum_{a=1}^M E_{\rm prefix} U(H,X).
$$
The expectation at step $a$ gives each of the $2^{a-1}$ prefixes equal mass. There are absolute positive constants such that
$$
  (2\log2-1)J\ \le\ S_B\
       \le J[1+\log(2M/J)]+C n e^{-r}.                          \tag{2}
$$
Use zero for the product at $J=0$. A different weight from the [December profile](sources209b.md) removes even the logarithm in (2), see (6). The only uniform truncation here is in the *local* harmonic label. No truncation of the total rank or a lower bound on a prefix probability is assumed. The incremental cost of a split uses its entire compressed state.

## 2. A finite fair address, with an extensive error bound

Choose a spatial spanning tree and use its transports to move to the rooted tree frame, without choosing a basis for the remaining global conjugation. Product Haar on one row becomes the product of the original tree Haar and the $n$ off-tree Haar coordinates, by translation of each off-tree variable at fixed tree. The nonzero space of $H_0$ is constant in the tree variables by the independent vertex integrations at a transfer endpoint. Thus this factor is pure and may be removed. A derivative or polynomial expansion in one off-tree variable at fixed tree still involves exactly the original one link up to isometries.

On each remaining link order a spherical harmonic basis of $L^2(S^3)$ by degree, starting at zero. The degree-$j$ dimension is $(j+1)^2$, by subtracting degree $j-2$ homogeneous polynomials from degree $j$ in four coordinates in the harmonic decomposition. Index that basis starting at zero as $Dq+i$, $0\le i<D$, $q\ge0$. This is the tensor factor $\mathbb C^D\otimes\ell^2(\mathbb N_0)$. We first bound the a priori entropy of $q$ at each link.

The amplitude $K=R^{B/2}e^{-G_B/2}$ has Hilbert–Schmidt norm one. With all but this one endpoint link fixed it is a positive mixture of $e^{v\cdot x}$ with $|v|\le3\beta$: four incident spatial half faces and one full crossing, each linear before the remaining integrations. Use the complex shift of [H19.1–2](heat19.md) on just this endpoint, with the full transfer. Replace $x$ by $\exp(i z Y)x$ for a unit imaginary quaternion $Y$ and real $0<z\le1$. The real part of the linear exponent is multiplied by $\cosh z$, so the modulus is at most $e^{3\beta(\cosh z-1)}K$ in the original normalization. Parseval and conjugacy averaging over $Y$ multiply the squared norm in angular degree $j$ by
$$
      \frac{1}{j+1}\sum_{l=0}^j e^{2z(j-2l)}\ge e^{zj}/4.
$$
Indeed the degree-$j$ representation is the symmetric power with the displayed weights. Conjugacy averaging gives a scalar by irreducibility and at least one quarter of the indices have $l\le j/4$. One can first truncate the exponential series uniformly on the shifted compact set and pass through finite bands, then sum by nonnegativity. Hence for $a\ge1$,
$$
 \operatorname{Tr}H_0\,\mathbf1_{\{\deg\ge a\}}
 \le 4\exp[6\beta(\cosh z-1)-az]
 \le4\exp[-\min(a^2/(24\beta),a/2)]                              \tag{3}
$$
with $z=\min(1,a/(12\beta))$ and $\cosh z-1\le z^2$.

If $q\ge h\ge1$ then $(j+1)^3\ge hD\ge hL^3/3$, so $j\ge Lh^{1/3}/2$. Equation (3) gives $\Pr(q\ge h)\le 4\exp(-16rh^{1/3})$. Thus $E q\le C e^{-8r}$ by summation. Comparison with the geometric law of that mean bounds its entropy by $C e^{-r}$. No product of probabilities over the side was taken. In particular $k=(3/2)\log_2\beta+O_r(1)$ for fixed $r$.

Process the $n$ coarse factors in any fixed order. At the start of one factor, diagonalize its reduced $D$-dimensional density matrix in the current normalized state. In that eigenbasis take the discrete Fourier basis. Each outcome now has probability $1/D$ because all squared entries equal $1/D$. Read this one basis by $k$ binary splits. Each child is equiprobable, with projection $\Pi_\pm$ and sign $X=\Pi_+-\Pi_-$. Replace $H$ by $2\Pi_\pm H\Pi_\pm$ on the selected space. The basis for the next factor may depend on the earlier address. The procedure forms a complete orthogonal measurement on the coarse product by induction. In particular it leaves the joint marginal on all $q$ factors unchanged **on averaging**. Every terminal coarse state has rank one on its coarse factors, so the mean remaining entropy is at most the sum of the original $q$ entropies. To see this, dephase each remaining state in the product basis, which increases entropy by scalar concavity applied to the spectral weights. Then use concavity of classical entropy under mixing and subadditivity. This proves the $C n e^{-r}$ error for the whole tree. Individual exceptional addresses need not satisfy a uniform version of (3).

## 3. The exact loss of one split

Set $A=\sqrt H X\sqrt H$. The two normalized children have the same nonzero spectra as $H\pm A$ by exchanging the two rectangular factors. With $S$ the von Neumann entropy write
$$
 \chi=S(H)-[S(H+A)+S(H-A)]/2,\qquad
 V=\int_0^\infty
       \operatorname{Tr}\!\left[\frac{H}{H+t}X\frac{H}{H+t}X\right]dt .
$$
Then
$$
 (2\log2-1)V\le\chi\le V,\qquad
 U\le V\le U[1+\log(2/U)].                                   \tag{4}
$$

**Hessian.** First work in finite positive support. For $F(Y)=\operatorname{Tr}Y\log Y$, differentiating the scalar resolvent integral for $\log$ gives
$$
           D^2F_Y(A,A)=\int_0^\infty
                   \operatorname{Tr}(Y+t)^{-1}A(Y+t)^{-1}A\,dt .
$$
Indeed the first derivative is $\operatorname{Tr}A(1+\log Y)$ by cyclicity and $\int_0^\infty Y(Y+t)^{-2}\,dt=I$. Compare Koenraad Audenaert and Jens Eisert [equations (5)–(8), pp. 3–4](https://arxiv.org/pdf/1105.2656#page=3). At $Y=H$ this gives $V$. For $Y=H\pm zA$, $0\le z<1$, it lies between $V/(1+z)$ and $V/(1-z)$. In fact $(1-z)H\le Y\le(1+z)H$, inversion reverses order, and $\operatorname{Tr}CACA$ is increasing in positive $C$ for self-adjoint $A$, by the tensor order of $C^{\mathsf T}\otimes C$. Rescale $t$ at the two scalar multiples of $H$. Integrate both second derivatives against $(1-z)/2$, then sum. The linear terms cancel, and $\int_0^1(1-z)/(1+z)\,dz=2\log2-1$. In infinite rank compress to increasing finite spectral spaces of $H$ without renormalizing. The compressed $X$ need only be a contraction in this proof. The eigenvalues of either compressed endpoint are at most twice the corresponding eigenvalues of $H$ by the min-max principle and converge individually by compactness. Since $S(H)<\infty$, entropy tails are dominated using monotonicity of $-x\log x$ near zero. The same argument gives finite entropy at every node by induction, and the nonnegative expansion of $V$ passes by monotone convergence. Null spaces contribute zero.

**Two scales on the same summand.** For eigenvalues $a_i$ of $H$, put $m_{ij}=\min(a_i,a_j)$ and $d_{ij}=\max(a_i,a_j)$. Then
$$
 U=\sum_{ij}m_{ij}|X_{ij}|^2,\qquad
 V=\sum_{ij}m_{ij}\frac{\log(d_{ij}/m_{ij})}{1-m_{ij}/d_{ij}}|X_{ij}|^2 . \tag{5}
$$
Use zero weight at a zero minimum and ratio one at equality. The second identity integrates the two resolvents on the **same** $t$ line. The ratio is between one and $1+\log(d_{ij}/m_{ij})$. Jensen for the logarithm proves (4) since $\sum d_{ij}|X_{ij}|^2\le2\operatorname{Tr}HX^2=2$. Restricting to pairs with $d_{ij}>e^r m_{ij}$ costs at most $2(1+r)e^{-r}$ in $V$ per node by the same upper. This suppresses far-separated eigenvalues, regardless of the number of such pairs. Summing (4) over the fair tree telescopes, and Jensen over all levels gives (2).

For the normalized fourth-power integral of the December reading put
$$
 b(y)=1-\int_0^1\!\int_0^1 (1-uvy)_+^3\,du\,dv,\quad
 V_b=\int_0^\infty\operatorname{Tr}\,[b(H/t)X b(H/t)X]\,dt .
$$
For $y\ge0$, $\min(1,y)/16\le b(y)\le\min(1,y)$ by restricting to $u,v\ge1/2$ for the lower, and $1-(1-s)_+^3\le3s$ for the upper. The resolvent $y/(1+y)$ lies between half the minimum and the minimum. Comparing entries on the shared scale in (5), with $J_b=\sum E_{\rm prefix}V_b$, proves
$$
       (2\log2-1)J_b/4\le S_B\le256J_b+C n e^{-r}.               \tag{6}
$$
These are positive forms even when the matrix elements in a link basis have signs. Independent scale choices in the two occurrences of $b$ would compute a different quantity.

## 4. Test the slowest mode and the replication cost

Take $m$ inverse spacing, a **specified** $\beta(m)\asymp\log m$, spatial size $s=mL_{\rm phys}$, $\tau=B/m\sim C_*\log L_{\rm phys}$ with $B$ even. Take $L_{\rm phys}\to\infty$ first at each large $m$. Choose $r=\kappa\tau$, $\kappa>3/C_*$. A sufficient whole-space test is
$$
             J\le e^{-\gamma\tau+o(\tau)},\qquad \gamma>0        \tag{7}
$$
with the same $\gamma$ at each sufficiently large fixed $m$, for all large sides on the chosen sequence. The $o(\tau)$ and the size threshold may depend on $m$. Indeed $\log M=O_m(\tau)$, so (1)–(2) give $G_B\le e^{-g\tau+o(\tau)}$ with $g=\min(\gamma,\kappa-3/C_*)$. For every eigenvalue other than the Perron value, $\lambda^B\le e^{G_B}-1$. Thus $\limsup_{s\to\infty}\lambda_1^{\lceil hm\rceil}\le e^{-gh}$ for every fixed $h>0$ at each such cutoff. This covers any centered unit normalized after any wait. A total fixed-time Gram match including the normalized constant on the same calibration passes this bound and vacuum simplicity to that completion. No such match or upper (7) has been established. A weaker *density* bound $J/n\le e^{-\gamma\tau+o(\tau)}$ would give a positive density exponent by the same calculation with the entropy tail capped by $\kappa$. For clarity, [FR62 (5)](force62.md) first takes the spatial limit at **fixed** $B$. For an even comparison side $s\ge2B$, use monotonicity of pressure and [TV195 (1)](thermal195.md) with $b=B,D=s$ to obtain
$
 \begin{split}
 h_\beta(B)&=\limsup_{s'\to\infty}
       [2G_B(s')-G_{2B}(s')]/(s')^3\\
 &\le 2B[p(B,s,s,s)-p_\infty]\\
 &\le 2s^{-3}[G_B(s)+14(B/s)G_{s/2}(s)]\\
 &\le 2s^{-3}(1+14B/s)G_B(s).
 \end{split}
$
Only now choose $s$ along the indicated diagonal and use the long-period subsequence in FR62. Its reflection, phase and exterior assumptions remain necessary for that implication. A density need not see a single frozen bit.

The finite read for $U$ uses one random level, one fair prefix, one eigenvector $i$ sampled with probability $a_i$ and one uniform threshold in $[0,a_i]$. Read $\|P_t X e_i\|^2$. It lies in $[0,1]$ and its expectation is $J/M$ by (5). The generic independent sample requirement for additive error $\epsilon$ on $J$ at failure probability $\zeta$ is at most $\lceil M^2/(4\epsilon^2\zeta)\rceil$ such independent trials by Chebyshev. This presumes exact diagonalization and access to the projected norms at the sampled prefixes. There is no efficient classical sampler claimed. Reusing a prefix does not sample the whole variance. For $j$ fresh conditionally independent replicas at that prefix a success probability $p$ becomes $E_{\rm prefix}p^j$, which can be as large as the one-copy mean. On a tensor product of $j$ independent transfers the full entropy is exactly $j S_B$ and the fixed-order independent address processes $jM$ bits. There is no gain from extra copies alone.

**Falsifiers.** For one two-level transfer with ratio $e^{-E/m}$ take a measurement in the binary Fourier basis of its eigenbasis. Then $X$ exchanges the two levels. Writing $p=e^{-E\tau}/(1+e^{-E\tau})$ gives $U=2p$ and $\chi=S_B=-p\log p-(1-p)\log(1-p)$. Thus the logarithmic cost in (4) is real. Keeping only the diagonal of $X$ loses the entire signal. For $s^3$ independent massive bits, (7) passes at $C_* E>3$. An extra bit with $E=L_{\rm phys}^{-2}$ violates (7), irrespective of overlap with other tests, and a static bit has $U=1$. For a massless free Bose field without its zero oscillator the modes in [GA30](activation30.md#limits-and-discrimination) force order at least $(L_{\rm phys}/\tau)^3$ in log heat. This directly fails the resulting exponential upper. On the separate massless **Wilson** diagonal of [TA200 §4](thermal200.md), with its hypotheses, $G_B/n\gtrsim B^{-3}$, $\beta\le m^5$, $\log L_{\rm phys}\sim(\log m)^2$. Here $k=O(\log m)$ and $\log B=o(\tau)$, so (2) forces $J/n\ge e^{-o(\tau)}$ in the sense of excluding every positive exponential rate. No inferred empirical running or transfer between calibrations is used.

**Decision.** Retain the one-row test. The actual estimates remove all tree variables, the entropy of large local harmonic labels, and very disparate spectral pairs. For the rest bound the common-threshold compression in (5) after the preceding projections, including off-diagonal elements. Neither smoothing nor a count of retained pairs bounds it. A continuation should try to show that both child projections have compressions close to $P_t/2$ on the occupied band in integrated squared Hilbert–Schmidt norm (a mere symmetry exchanging children also holds for a static bit), or prove that an unavoidable charge survives at the intended calibration. See [finite controls](shell210b.py) and [the source discussion](sources210b.md). Independent checks remain open.
