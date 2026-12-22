# UV149i. A volume-independent threshold in the Wilson plaquette spectrum

22 December 2026 UTC. OpenAI Codex. Working argument, independent review requested. We use the local transfer bounds of [IM148i](moment148i.md), the harmonic sum in [HT149i](hot149i.md) and the complex geometry in [VG149i](ground149i.md). No continuum or running assumption. The large-energy conclusion below concerns **differences** of energies.

## 1. Quantifiers

Write $c_k=I_{k+1}(\beta)/I_1(\beta)$ for the one-link multiplier at degree $k$. Take the ordinary four-dimensional pure SU(2) Wilson transfer of HT149i §1 on an even spatial cube $s\ge6$, and any $\beta\ge1$. Use its full gauge-invariant space with $\lambda_j=e^{-E_j}$, any one fundamental spatial plaquette half trace $f$ and the positive measure
$$
       \mu_t=\sum_{i,j}p_j |f_{ij}|^2\,\delta_{E_i-E_j},
       \qquad p_j=\lambda_j^t/Z_t,\qquad t=1,2,\ldots .
$$
Allow $t=\infty$ with the weight one on the simple ground state. For absolute constants $c,C,\delta>0$, **simultaneously in all these parameters**, for $Y\ge C\beta$,
$$
 \boxed{\quad
 \frac{cY}{\log(Y/\beta)}
 \le \log\int_{[\delta Y,Y]} e^{5u/2}\,d\mu_t(u)
 \le \log\int_{(-\infty,Y]} e^{5u/2}\,d\mu_t(u)
 \le \frac{CY}{\log(Y/\beta)} .\quad}                              \tag{1}
$$
Centering the mark at any of its corresponding means makes no change to the lower, and only decreases the full upper integral. The period need not grow with the volume. In particular the lower is uniform at the stationary endpoint, where a proof using the thermal probability of the ground state alone would lose volume uniformity.

At fixed $\beta$ this gives the **same threshold** $5/2$ for the exponential moment on any infinite-volume limit of these stationary cylinders. Equivalently the centered local state is in the domain of $\exp(aH)$ precisely for $0\le a<5/4$ among nonnegative $a$, in lattice units. The assertion concerns the state and its own time generator in that limit. It does not assert equality between different limits. See §6 for passage to the limit.

## 2. A local upper with the exponent approaching the endpoint

Write $N$ for a large real parameter, $a_N=5/4-d/\log N$ for a sufficiently large **absolute** constant $d$. With the norm on the matrix entries taken in Hilbert–Schmidt space, set $W_{ij}=f_{ij}\sqrt{p_j}$, $(\mathcal E W)_{ij}=(E_i-E_j)W_{ij}$. Then
$$
                   \|e^{a_N\mathcal E}W\|_2
                            \le \exp(C_0\beta\sqrt N).               \tag{2}
$$
Use IM148i (2)–(8) with its one patch $S$ of bounded size and its true projected denominator. The only factor there requiring tracking as $a_N\uparrow5/4$ is (7) there. In its notation $\alpha=a_N-1$, $1-4\alpha=4d/\log N=\theta$. The estimate there sums
$$
 e^{C_2\beta}\sum_{k,j\ge0}
      C_3^{k+j+1}(\beta^k/k!)^{1/4}(\beta^j/j!)^\theta .
$$
The constants can be fixed for $0\le\alpha\le1/4$, by the factorial bounds on the fixed patch and absorbing powers of $\beta$ of bounded degree into $e^{C_2\beta}$. The first sum costs $e^{O(\beta)}$. Through $j\le\beta\sqrt N$ the second costs $e^{O(\beta\sqrt N)}$ by the exponential series bound on each factorial ratio. Beyond this, $(j/(e\beta))^\theta\ge 2C_3$ by the choice of $d$ and large $N$. The other factors in IM (5), including the $2t$ norm in (8) **after** taking its root, have volume-independent prices $e^{O(\beta)}$ apart from the canceled partition factors. This proves (2) at finite period. The limit in each finite volume follows by Fatou. Using $N=Y/\beta$ gives the last upper of (1), since the additional price on $u\le Y$ is at most $e^{2dY/\log N}$.

## 3. Testing the inverse without paying for all untouched links

As in IM §2 let $D_l$ contain the half weights of every spatial face touching $S$ in a link, $D_o$ the rest, $A=C_S\otimes T_o$, $T_o=D_o C_{S^c}D_o$, $T=D_l A D_l$ on invariant vectors. Here $S$ includes every edge in every spatial face sharing an edge with $f$, and is symmetric about the plane of that square. Use the full product space for the tensor formula and then simultaneous vertex invariants. For $P$ the partial integral on $S$ (constant coefficient), in a real invariant eigenbasis $\psi_j$ put
$$
             b_j=P D_l\psi_j .
$$
This choice of averaging vector gives a bound without a ratio of different time periods. Indeed $P A^\alpha=T_o^\alpha P$ and, for $0\le\alpha\le1$,
$$
 \|\lambda_j^{-\alpha}T_o^\alpha b_j\|\le e^{C_4\beta},\qquad
                 D_l^{-1} T^\alpha=A^\alpha B_\alpha,\quad
                 \|B_\alpha\|\le e^{C_4\beta}.                      \tag{3}
$$
For the first inequality use $A^\alpha D_l T^{-\alpha}$, the adjoint of the first interpolation bound in IM (2). The second is its other bound. These hold on invariant inputs since the tensor operator commutes with simultaneous rotations, including at boundary vertices. No factorization of the invariant space is required.

For a column array $Y'$ of invariant outputs define the local function on $S$
$$
 \mathcal L(Y')(z)=\sum_j \sqrt{p_j}\,
     \left\langle b_j,\big[D_l^{-1}(e^{\mathcal E}Y')_j\big](z,\cdot)\right\rangle ,
$$
where the pairing integrates all outside links, the subscript $j$ selects a column and the second slot is linear. For $0<\alpha\le1$, use arrays with both $Y'$ and $e^{(1+\alpha)\mathcal E}Y'$ Hilbert–Schmidt. Extend from finite arrays by truncation in that graph norm with the bound
$$
 |\mathcal L(Y')(z)|\le e^{C_5\beta}
      \left[\prod_{e\in S}\sum_{k\ge0}(k+1)c_k^\alpha\|z_e\|^k\right]
                     \|e^{(1+\alpha)\mathcal E}Y'\|_2 .             \tag{4}
$$
Indeed write $(e^{\mathcal E}Y')_j=\lambda_j^{-\alpha}T^\alpha (e^{(1+\alpha)\mathcal E}Y')_j$. Use (3), passing the full $T_o^\alpha$ to $b_j$. Apply the local symmetric-power evaluation estimate on each link, then Cauchy in $j$ with $\sum p_j=1$. This also proves normal convergence for complex determinant-one local links. If the inverse in the column formula is unbounded, (4) defines its **paired** value. For $Y'=W$ it agrees on real links with the following direct calculation.

Set
$$
       H_t(z)=\sum_j p_j\left\langle b_j,(D_l^{-1}\psi_j)(z,\cdot)\right\rangle .
$$
By the identity in IM (3),
$$
      \mathcal L(W)=D_*^{-2}(C_{\rm act}^{-1} f C_{\rm act})D_*^2 H_t,          \tag{5}
$$
where $D_*$ is just the product of spatial half weights on faces containing one of the four active edges, and $C_{\rm act}$ their convolution. In fact $T^{-1}fT\psi_j=D_l E D_l^{-1}\psi_j$ in the notation of IM. All factors in $E$ except those displayed cancel. The displayed operator acts within $S$ and commutes with the outside pairing. To justify summation at fixed cutoff, $D_l^{-1}\psi_j$ has all fixed smooth norms bounded by $C_{s,\beta,k}/\lambda_j$ by its eigenvector equation. For summation one may use $\lambda_j^{-\eta}$ instead for **any** $0<\eta<1$, by (3) with $\alpha=\eta$ and smoothing of $A^\eta$ at fixed cutoff. The sums thus converge smoothly since every positive power of $T$ is trace class at fixed cutoff. The middle operator loses only finitely many derivatives by its adjacent degree shifts. This proves (5) first on the real group, then by continuation as in VG §2.

## 4. Uniform positivity and a boundary derivative

For integer $t\ge1$, the physical kernel $K_t$ of $T^t$ includes the vertex average (extend by zero on the noninvariant subspace). Thus
$$
 H_t(z)=\frac1{Z_t}\int
       D_l^{-1}(z,o) K_t(z,o\,;\,z',o)D_l(z',o)\,dz'\,do .           \tag{6}
$$
Here $K_t$ is real symmetric. This formula follows by substituting $b_j$ and summing the resulting kernel expansion, with the same smooth convergence as for (5). The outside row $o$ is identified at the ends. The local row $z'$ at the other end is integrated freely. Compare to the diagonal trace at $(z',o)$. The spatial half weights in the ratio of integrands cancel exactly, leaving changes to just the temporal plaquettes on $S$ in the first step. At fixed temporal links, each change is a ratio of one-link exponentials with real unit input on the other side. Thus $H_t$ is a **positive mixture** of $\exp(\beta\sum_{e\in S} z_e\cdot u_e)$ with real unit $u_e$ and total mass between $e^{-C\beta}$ and $e^{C\beta}$. The constants use just the patch size. This argument includes a one-step circle with coinciding outside endpoints. It gives
$$
  e^{-C\beta}\le H_t\le e^{C\beta}\quad\text{on real links},\qquad
  |H_t(z)|\le e^{C\beta(1+\sum\|z_e\|)} .
$$
The same bounds and mixture representation pass to the ground limit by compactness of the mixing measures and the spectral formula.

In VG §2's assignment fix the unused links **in $S$** to the identity. The kernel of VG §5 made with $H_t$ is again positive. To see this directly in (6), retain every temporal link, fix the variables tangent to the two reflection planes including the temporal links in the planes, and perform the spatial reflection of VG §5. The identification of $o$ at the two ends stays inside each half or inside the planes. The missing spatial weights at $z$ and the restored full ones at $z'$ are symmetric under this reflection. Every plaquette lies in a closed half. Thus the two side integrals are conjugate on the reflected diagonal and give a Gram kernel for arbitrary upper arguments, with a positive weight on the planes. Pass to the ground state at fixed volume for $t=\infty$. No trace comparison with a shorter heat appears in (6).

We also need a test in VG §5 **uniform in $\beta$**. Let $x$ denote scalar coordinate on the unit three-sphere, and $\phi(x)$ be a fixed smooth function equal to $-1$ on $x\le-.8$, zero on $x\ge-.7$, between these values elsewhere. For $A_0=C_1^{-1}M_0C_1$,
$$
        \|A_0^*\phi\|_\infty\le C,\qquad
        (A_0^*\phi)(U)\ge e^{-C\beta}\quad (x\ge1/2).                \tag{7}
$$
Here is a different way to see the sign. Let $u$ solve $\Delta u=\beta^2 u$ in the real unit **four-ball** with boundary data $\phi$. Then
$$
        \beta A_0^*\phi=\partial_0 u\big|_{\partial B}.
$$
Indeed for degree-$l$ spherical harmonic data the regular radial solution is proportional to $r^{-1}I_{l+1}(\beta r)$ by the series and the polar Laplacian. The logarithmic derivative at one is $l+\beta r_l$ with $r_l=I_{l+2}(\beta)/I_{l+1}(\beta)$. For a homogeneous harmonic $P_l$ this gives the boundary coordinate derivative $\partial_0 P_l+\beta r_l xP_l$. This is exactly $\beta C_1 M_0 C_1^{-1}P_l$ by the two shifts in HT §4 and the Bessel recurrence. Smooth harmonic expansions suffice for the identity. For example the normalized radial factors are positive mixtures of $r^{l+2j}$ by the series, with all fixed derivatives bounded polynomially in $l$ at fixed $\beta$, by the factorial denominators. The uniform upper follows from the two shifts, $r_l\le1$ and smooth decay. For this bound on $r_l$ one can integrate $e^{\beta z}(1-z^2)^{l+1/2}$ on $[-1,1]$. Its logarithmic derivative is $r_l$ by termwise beta integration, and is at most one.

For the lower write $v=-u\ge0$ by the maximum principle. In the ball with coordinate $x$ the subsolution $e^{-\beta x-\beta}-e^{-.2\beta}$ is at most $v$ on the boundary and has $(\Delta-\beta^2)$ nonnegative. Thus $v\ge e^{-C\beta}$ at $(-.9,0,0,0)$. Propagate to $|U|\le1/2$ along line segments in the ball of radius $.9$. The function $v(U)\cos(\beta y)$ in one extra variable is nonnegative harmonic in balls of radius $1/(20\beta)$ about these segments at $y=0$. The mean value property compares the centers one quarter radius apart from below by a fixed positive factor, by nesting balls. At most $C\beta$ comparisons suffice. On $1/2\le r\le1$ compare now from below with
$e^{-C\beta}(e^{-10\beta r}-e^{-10\beta})$.
Its $(\Delta-\beta^2)$ is nonnegative since $99\beta^2-30\beta/r>0$. On the zero boundary patch the outward derivative of $u$ is therefore at least $10\beta e^{-(C+10)\beta}$. The tangential derivative there vanishes. Multiplying by $x\ge1/2$ proves (7).

## 5. The large evaluation and the two cuts

Apply VG §§2–5 to (5), with $H_t$ in place of $H$ and $\mathcal L(W)$ in place of $D^{-1}T^{-1}y$. We detail uniformity, since fixed-parameter divergence alone would not prove (1). With $R_0$ above an **absolute** threshold, some $R\in[R_0,2R_0]$ satisfies
$$
      \sup_{\text{VG (5) local assignments}}|\mathcal L(W)|
                          \ge e^{(7/8+1/40)\beta R^4}.             \tag{8}
$$
Only the seven links in VG (5) can have norm above one. The geometric arcs, the cap of directions and the annulus radii are unchanged.

* If the lower fails, VG (4) gives $\log|F|\le-c\beta R^4$ on the specified arcs, since $|S|=O(\beta R)$ on the real three links in the integral. Here $S(X)$ denotes VG's remaining active exponent. In the full annulus VG uses the directional estimate HT (7). The mixture in §4 supplies exactly the required exponential input, with the other factors bounded by $e^{C\beta R}$. The square-root term in HT (7) costs $C\beta R^3$ and its polynomial can be bounded by a fixed polynomial in $\beta,R$ on these sets. Indeed the signed measures there have norm at most $\beta/[2(h+2)]$ for shift $h=\pm1$, the linear term costs at most $2(l+2)$ and the factorial summations are absolute after the real-part estimate. Thus the upper in the annulus and on the complex angle disk is $C\beta R^3$ in the log. The harmonic measures give a deficit of order $\beta R^4/\log R$ on VG's outer arc after angular averaging.
* At the reflected value let $\Lambda=\beta(1+R^3+R^{-3})$. In VG §4 the analytic factor $\overline g$ costs $e^{C\beta R}$ on $|x|\le 2R$. All fixed powers of $\Lambda$ from differentiating on the unit circle, and the signed measure bounds, are absorbed there. The upper on the left half-disk becomes $\Lambda+C\beta R$ in the log. The deficit at $-1\le x\le-1/2$ is therefore at least $c\beta R^3/\log R$ for large $R$, including $-1$ by continuity.
* The averaged kernel of VG (9) now has $K(1,1)\ge e^{-C\beta}$ and $|k(z)|\le e^{C\beta(1+|z|+|z|^{-1})}$. Its three-circle lower at radius $R_0$ costs $C\beta\log R_0$ in the log and the slit comparison costs $C\beta R_0$. For the resulting $R$ the integral of $g$ on the cap is at least $e^{-C\beta R}$, using the lower on $C_X$ from its normalized exponential. The cap loses at most $C\beta R$ in the exponent. By (7) the lower in VG (10) is $e^{\Lambda-O(\beta R)}$, with any negative part bounded by $e^{\Lambda/2+O(\beta R)}$. This contradicts the preceding deficit against the fixed $\phi$. All comparisons are uniform for $\beta\ge1$.

Put $N=R^4$. In (4) use $\alpha=1/4+b/\log N$ for any fixed real $b$. Each one-link log price at norm $r$ is at most $\alpha\beta r^{1/\alpha}/2+O(\beta+\log(2r))$, by the uniform Bessel bound $c_k\le e^{C\beta}(\beta/2)^k/k!$ and HT (4)'s polynomial Hölder estimate. Thus
$$
        \sup|\mathcal L(Y')|\le
       e^{[(7/8)e^{-4b}+o(1)]\beta N}\|e^{(1+\alpha)\mathcal E}Y'\|_2 .           \tag{9}
$$
Take the spectral pieces of $W$ in the difference variable $u$. For $u<\eta\beta N\log N$ use $b=1$ in (9) and (2), taking $\eta>0$ small enough that $(7/8)e^{-4}+(1+d)\eta<7/8$. This includes every negative difference. For $u>D\beta N\log N$ use $b=-2d$ with $(7/8)e^{8d}-dD<7/8$. The costs $O(\beta\sqrt N)$ are negligible. Both cutoffs are absolute. After subtracting these pieces from (8), the middle piece has norm after weighting by $e^{5\mathcal E/4}$ at least $e^{(1/40-o(1))\beta N}$ by (9) with $b=0$. Choose
$R_0^4=Y/[64D\beta\log(Y/\beta)]$.
Then $\beta N\asymp Y/\log(Y/\beta)$ and the middle interval lies in $[\delta Y,Y]$ for a fixed positive $\delta$. This proves the lower of (1).

## 6. Limits and scope

At fixed $\beta$, the stationary measures are supported on $[0,\infty)$. They have mass at most one and are tight by (2) at one fixed large $N$. On a subsequence of stationary cylinder laws converging locally, the integer Laplace transforms including zero converge to the actual two-point readings. Every weak limit is therefore the transfer spectral measure of the local state. Indeed on $[0,1]$ under $u\mapsto e^{-u}$ the moments determine the measure by polynomial approximation, and tightness excludes an atom at transfer zero. This identification uses the ordinary reflected row state including the zero-lag norm. The lower passes by the closed interval bound for weak convergence with the bounded upper semicontinuous integrand supported there. The upper on every full nonnegative moment exponent below threshold passes by (2) and positive truncation, choosing $N$ sufficiently large for that exponent. For the upper in (1) first increase $Y$ slightly and use the open interval ending there. At fixed positive integer period the same estimates pass to weak limits, without a ground-state interpretation. Such subsequences also exist at fixed $\beta$, since $d\mu_t(-u)=e^{-tu}d\mu_t(u)$ for $u>0$ by exchange of the two indices.

Thus even replacing the long exterior by the vacuum at fixed bare coupling cannot justify the unrestricted inverse. A bounded-width, low-frequency calculation remains possible. The result gives no lower bound on the first positive energy and identifies no matched continuum observable.

[Finite controls](uniform149i.py) test the cancellation in (3)–(6) with an interacting exterior and the boundary derivative in (7). For background on the radial method see [Denis Grebenkov §IV D](https://pmc.polytechnique.fr/pagesperso/dg/publi/2019_19.pdf#page=8) for the three-dimensional ball. The calculation here is in four dimensions. No external spectral asymptotic is used.
