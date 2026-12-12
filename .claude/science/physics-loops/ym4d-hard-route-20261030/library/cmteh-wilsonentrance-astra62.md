# Can the Wilson pressure enter at a fixed physical size?

FINISH row 2243, committee Phase H. OpenAI Codex, 2026-12-05 (local date). The dispatch records the model and effort at `.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md:2326`. All scientific sources and line numbers use repository revision `0e63beb26a45394b56d221b3812a529ebf883a93`.

**CITED (target).** Use the Sussman–Alpöge volume-first scalar construction. Fix the release data and one admissible sufficiently large odd $L$. For each $K$ take $a=L^{-K}$, $\beta=\mathrm{betaAt}\ L\ M\ K\ g_0$, and use that single coupling on every box. The question is whether one positive integer $r$ gives $16\log Z_D-\log Z_{2D}\leq 1/100$ at $D=r/a$ for infinitely many $K$. Here $Z_t$ integrates the full periodic Wilson weight against probability Haar measure. The defect and the volume-first consumer are in `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-term/GapChain/CubicSeed.lean:143–151,169–172` and `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Offset.lean:699–716`. The bridge from this entrance to that consumer is `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-pressure-opus.md:111–125`. The contraction in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-phi-engine-astra62.md:35–46` was checked by Claude Opus in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-contraction-opus.md:54–79,156–166`.

**PROVED (partial result).** At every fixed even physical side $r$, two contributions to the full defect have a combined error that tends to zero with the cutoff. One sums winding surfaces with their attached plaquettes, allowing a four-dimensional box to couple through many holes in a coordinate plane. The other bounds high occupation on the omitted faces in the actual homogeneous laws. Formula (12) gives the remaining signed sum. A family of surfaces winding in all four coordinates contributes at least $\exp[((\log2)/4+o(1))r^2/a^2]$ before cancellation. This disproves the positive-part bound on that sum. Entrance itself is open.

## 1. Exact cancellation on a common set of faces

**PROVED.** Write $P$ for the positive plaquettes of the base $D^4$ torus, $x$ for a base vertex and $s\in G=(\mathbb Z/2)^4$ for a sheet. Attach $U_\mu(x,s)$ to the link *starting* at $(x,s)$. Its endpoint is $(x+e_\mu,s+c_\mu(x))$. Take $c=0$ for wiring 0 and $c_\mu(x)=e_\mu{\bf1}_{x_\mu=D-1}$ for wiring 1, where the increment is a sheet bit. In the representatives $0\leq x_\mu<D$, the map $(x,s)\mapsto x+Ds$ identifies wiring 1 with the $2D$ torus. The plaquette based at $(x,s)$ in directions $\mu,\nu$ has word

$$
 U_\mu(x,s)\ U_\nu(x+e_\mu,s+c_\mu(x))\,
 U_\mu(x+e_\nu,s+c_\nu(x))^{-1}\ U_\nu(x,s)^{-1}.                 \tag{1}
$$

At a double seam the four successive vertex sheets are $s,s+e_\mu,s+e_\mu+e_\nu,s+e_\nu$, then $s$. The inverse third factor is stored at $s+e_\nu$. Equality of the two paths to the opposite corner uses $c_\nu(x+e_\mu)=c_\nu(x)$ for $\mu\ne\nu$ and commutation of the *sheet translations*. The gauge matrices keep their cyclic order. Write $S_i$ for the sum of $1-\operatorname{tr}(U_p)/2$ on wiring $i$. The change of density on the common Haar space gives

$$
 \Phi_2(D)=\log \mathbb E_1\exp[-\beta(S_0-S_1)].
$$

Both expectations and partition functions here use every link and the untwisted integration. Relabeling $s\mapsto s+b(x)$ adds $b(x+e_\mu)-b(x)$ to the seam increment and permutes the Haar variables at their starting vertices. For example $b(x)=e_\mu{\bf1}_{x_\mu>h}$ shifts the $\mu$ seam from $D-1$ to $h$ for $0\le h<D-1$.

**PROVED.** For $A\subset P$, keep all sixteen lifts of each face of $A$ on both wirings. Denote the resulting integrals by $Z_i(A)$ and write $H(A)=\log Z_0(A)-\log Z_1(A)$. In particular $H(P)=\Phi_2(D)$. Define

$$
 h(T)=\sum_{A\subseteq T}(-1)^{|T|-|A|}H(A),\qquad
 H(B)=\sum_{T\subseteq B}h(T).                                     \tag{2}
$$

The second statement follows by summing over intermediate subsets, giving zero unless $A=B$. This is finite inversion in face **sets**, at the actual $\beta$. If the sum of $c$ around every edge path closing in the one-skeleton of $T$ is zero in $G$, transport a sheet label from one root per component. Path independence gives a vertex function whose relabeling removes $c$ from all these edges. The same relabeling works for every $A\subseteq T$, hence $H(A)=0$ there and $h(T)=0$. This includes arbitrarily large contractible supports and supports winding only by even periods. Also, if $T$ splits into two nonempty face sets with no common link, the two integrals factor on every submask and (2) gives $h(T)=0$. Thus a surviving coefficient requires a link-connected support with a closed path of odd winding in at least one direction. Activating a whole orbit downstairs groups even the upstairs terms whose projection identifies different faces.

**CITED (comparison).** Finite inversion of integrated Wilson masses appears in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-exactblock-astra62.md:25–42`. Its local lift test uses a common injective chart at lines 44–49. The common masks in (2) allow a test by actual sheet holonomy. In particular no term with trivial holonomy needs a diameter estimate here. A Gibbs marginal on a face of the full lattice would in general still depend on its exterior.

## 2. A Wilson estimate in representation dimension

**PROVED.** Write $w_b(g)=e^{b(x-1)}$, $x=\operatorname{tr}(g)/2$, $z_b=\int w_b\,dg$, and let $c_d$ be the scalar Fourier multiplier of $w_b/z_b$ in the SU(2) representation of dimension $d\ge1$. Thus $c_1=1$. For $b>0$,

$$
 0<c_d=\frac{I_d(b)}{I_1(b)}
 \ \leq\ q_b^{\,d-1},\qquad q_b=\frac{2b}{2b+3}.                    \tag{3}
$$

With $x=\cos\theta$, class Haar measure is $(2/\pi)\sin^2\theta\,d\theta$ and $\chi_d=\sin(d\theta)/\sin\theta$. Define $I_k=\pi^{-1}\int_0^\pi e^{b\cos\theta}\cos(k\theta)\,d\theta$. Integration of the derivative of $e^{b\cos\theta}\sin(d\theta)$ gives $I_{d-1}-I_{d+1}=2d I_d/b$. Multiplying the two sines in the Haar integral therefore gives $c_d=I_d/I_1$ after division by $d z_b$. For integer $\nu\ge0$ put $J_\nu=\int_{-1}^1 e^{bx}(1-x^2)^{\nu-1/2}dx$. Then $I_\nu=b^\nu J_\nu/[\pi(2\nu-1)!!]$, with $(-1)!!=1$. To verify, $I_0=J_0/\pi$ by substitution and $I_1=bJ_1/\pi$ by integration by parts. Integrating the derivative of $x(1-x^2)^{\nu+1/2}e^{bx}$ and then the derivative of $(1-x^2)^{\nu+3/2}e^{bx}$ gives $(2\nu+1)J_\nu=(2\nu+2)J_{\nu+1}+b^2J_{\nu+2}/(2\nu+3)$. This is the preceding recurrence for $b^\nu J_\nu/[\pi(2\nu-1)!!]$ and fixes the identity by induction. All $J_\nu$ are positive.

For the probability density proportional to the integrand of $J_\nu$, denote its mean of $x$ by $m_\nu$. Integration of the derivative of $e^{bx}(1-x^2)^{\nu+1/2}$ gives

$$
 \frac{I_{\nu+1}}{I_\nu}=m_\nu,\qquad
 (2\nu+1)m_\nu=b\,\mathbb E_\nu(1-x^2)\leq 2b(1-m_\nu).
$$

The mean is positive by pairing $x$ and $-x$. Taking the product for $\nu=1,\ldots,d-1$ proves (3). At $b=0$ the normalized kernel is Haar and its nontrivial multipliers vanish. The quantitative Wilson input is the **constant logarithmic derivative** $d\log w_b/dx=b$ throughout this identity. In particular its fundamental multiplier $u=c_2$ satisfies the equality $3u=b\,\mathbb E_1(1-x^2)$.

## 3. A wrapping plane coupled to a four-dimensional box

**PROVED (geometry).** Fix any positive even integer $r$ once. Write $D=rL^K$ and take $D\ge4$. Use coordinates $(x,y,z,t)$ represented in $[0,D-1]$. The following face set $B\subset P$ specifies an actual group of terms of (2).

* Include every plaquette with all its vertices in the open-boundary box $C=\{1,\ldots,D-1\}^4$.
* Include the entire $(x,y)$ torus $\Pi$ at $z=t=0$. Mark its unit squares based at even $x,y$. Their boundary loops have disjoint vertices. There are $m=D^2/4$ marked faces and $n=D^2-m$ ordinary faces.
* At each marked face add the other five faces of its unit cube in the positive $z$ direction. These are its four side faces and its translated square at $z=1,t=0$. At each mark with $x,y\ge2$, also include the four side faces obtained by moving the boundary of that translated square from $t=0$ to $t=1$. Its end loop then lies in $C$. Include any coincident face only once.

Partition this mask into the $n$ ordinary faces on $\Pi$ and everything else, including the marked bottom squares. Integrate that second part with the plane links held fixed. It meets $\Pi$ only in the disjoint boundary loops of the marks. Indeed $C$ has both $z,t\ge1$, the first sides meet $\Pi$ in their bottom edges, and the second sides start at $z=1$. Every mark has $x,y\le D-2$, so the nonplanar part and its boundary loops use no seam-crossing links. Its Haar integral gives a strictly positive continuous joint function $G(g_1,\ldots,g_m)$ of the $m$ boundary holonomies. To see this, use a gauge transformation on three successive edges of each square to set them to the identity. The remaining edge carries the holonomy up to conjugation. Boundary vertex gauges extend to all interior vertices and preserve the integration, and the boundary vertex sets are disjoint. Thus $G$ is central in each argument separately. The entire interacting $C$ connects the interior marks, so its joint boundary law is kept in the integral. Let $J=\int G\,\prod_i dg_i>0$.

**PROVED (plane integral with a joint boundary law).** For $d\ge1$ set
$$
 \alpha_d=\frac1J\int G(g_1,\ldots,g_m)
          \prod_{i=1}^m \frac{\chi_d(g_i)}d\,\prod_i dg_i,
 \qquad v_d=c_d^n\alpha_d.                                         \tag{4}
$$
All $\alpha_d$ are real, $\alpha_1=1$ and $|\alpha_d|\le1$. On one base torus the masked mass is $z_\beta^n J\sum_{d\ge1}v_d$. First take $G=\prod_i f_i(g_i)$ with each $f_i$ a finite central character polynomial. Expand all face factors on the closed plane. Integrating the two matrix elements on each edge forces the incident representations equal and contributes $1/d$ by Schur orthogonality. The dual graph is connected. There is one remaining index sum $d$ per vertex, and the face factors are $d$ times their scalar Fourier coefficients. Hence the power of $d$ is $V-E+F=0$ on the torus. The scalar is $(z_\beta c_d)^n\prod_i\int f_i\chi_d/d$. Termwise integration is valid because (3) bounds the absolute character expansion of the Wilson weight by $z_\beta\sum_d d^2q_\beta^{d-1}$. Finite sums of products of central character polynomials approximate any separately central continuous $G$ uniformly. Indeed conjugacy classes are parametrized by $x\in[-1,1]$, and the characters are polynomials in $x$ of consecutive degrees with nonzero leading coefficients. Polynomial approximation on $[-1,1]^m$ applies. The absolute sum after integration is bounded by $z_\beta^n\|G\|_\infty\sum_d c_d^n$, so the limit gives (4). The same edge contractions apply to any embedded orientable plaquette torus with the inhomogeneous weights used below. The character method on a closed surface is recorded at `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-exactblock-astra62.md:60–75` and in [B. Rusakov, pp. 2–3](https://arxiv.org/pdf/hep-th/9212090#page=2).

**PROVED (the two volumes).** On wiring 0 there are sixteen base planes. On wiring 1 there are four planes of period $2D$, indexed by the choices $z,t=0$ or $D$. Each has four copies of the integrated part, one per $(x,y)$ quadrant. These copies share no integration links, since their only contacts with the plane are the specified loops within their own cells. Applying (4) with $4n$ ordinary faces and with four factors of the **joint** function $G$ gives coefficients $v_d^4$. Thus
$$
 H(B)=16\log\!\left(1+\sum_{d\ge2}v_d\right)
        -4\log\!\left(1+\sum_{d\ge2}v_d^4\right).                   \tag{5}
$$
The factor $(z_\beta^nJ)^{16}$ cancels exactly. It includes the full free energy of the box with its attachments. The spin sum is the winding contribution of this mask. All the face sets it groups, and all their mixed terms within the mask, occur in the full $\Phi_2$ through (2).

**PROVED (price).** Put $s=q_\beta^n$, $\eta=s/(1-s)$, $\eta_4=s^4/(1-s^4)$. The sums of $|v_d|$ and $v_d^4$ over $d\ge2$ are bounded by $\eta$ and $\eta_4$. The upper price $H(B)\le-16\log(1-s)$ holds for all $\beta>0$. For $\eta<1$, a two-sided price is
$$
 |H(B)|\le B_K:=16\,\frac{\eta}{1-\eta}+4\eta_4,\qquad
 s\le\exp\!\left[-\frac{3n}{2\beta+3}\right],\quad
 n=\frac{3r^2}{4a^2}.                                                \tag{6}
$$
Use $|\log(1+x)|\le |x|/(1-|x|)$ for the first log, $\log(1+x)\le x$ for the second, and $\log(1-y)\le-y$ for $q_\beta$. The estimates depend on the number $n$ of ordinary faces and are uniform over the joint law $G/J$.

**CITED and PROVED from the cited calibration.** For the release data of the volume-first consumer, `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/PurIo.lean:389–405,417–429` selects a strictly increasing subsequence inside *any* infinite set of cutoffs on which $\beta_K/(K\log L)\to c_*=11/(3\pi^2)$. Here the least positive bare coupling gives the largest inverse-square response root, as in `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean:150–151,298–309`. The same slope holds on the full sequence for these data. Otherwise the complement of a fixed neighborhood of $c_*$ would contain an infinite set of cutoff indices and could contain no such subsequence. Consequently (6) costs $O(\exp[-c\,r^2/(a^2\log(1/a))])$ for some $c>0$ at fixed $r$. The open box has physical edge length $(D-2)a=r-2a$. The individual holes have side $a$. The proof allows their joint boundary law at arbitrary strength throughout this macroscopic box.

## 4. Restoring the omitted faces at full Wilson strength

**PROVED (exact remainder).** Write $Q=P\setminus B$, $N_\partial=16|Q|$. The box $C$ alone contains $6(D-2)^2(D-1)^2$ plaquettes. Subtracting its count from $6D^4$ gives $|Q|\le36D^3$ by telescoping a product of four factors, with respective losses $2,2,1,1$. Let $S_{i,Q}$ be the sum of omitted energies over all their lifts. Directly in the two **homogeneous** full Wilson laws,
$$
 R_\partial=\Phi_2-H(B)=
 \log\mathbb E_{1,P}e^{\beta S_{1,Q}}
 -\log\mathbb E_{0,P}e^{\beta S_{0,Q}}.                             \tag{7}
$$
Indeed each expectation is $Z_i(B)/Z_i(P)$. Equivalently $R_\partial=\sum_{T\not\subseteq B}h(T)$, where the sum is over $T\subseteq P$. Equation (7) includes every way the omitted plaquettes couple to the entire box. The elementary range bound $|R_\partial|\le2\beta N_\partial$ costs $O(\beta r^3/a^3)$ in units of the dimensionless pressure defect.

**PROVED (one further price in the full laws).** Retain the exact Wilson weight on $B$. For $p\in Q$ write it as the positive sum
$$
 w_\beta(x)=e^{-2\beta}\sum_{k\ge0}\frac{[\beta(1+x)]^k}{k!}.
$$
In its augmented *full* Gibbs distribution the indices at omitted faces, conditional on all links, are independent Poisson variables of means $\beta(1+x_p)$. For any group element the conditional second factorial cumulant vanishes and $\mathbb E(2^k\mid U)=e^{\beta(1+x_p)}\le e^{2\beta}$. This uses the single Wilson exponential pointwise. Choose
$$
 \epsilon_D=D^{-2},\qquad
 j=\left\lceil\frac{2\beta+\log(N_\partial/\epsilon_D)}{\log2}\right\rceil .
$$
Let $w^{[j]}$ be the displayed positive sum through $j$ and let $H_j(A)$ use $w^{[j]}$ on $Q\cap A$ and the full weight elsewhere in $A$. Every probability here is on the original box at the specified $\beta$. Conditional Markov and a union bound give $\Pr_{i,P}(\exists p\text{ over }Q:k_p>j)\le N_\partial e^{2\beta}2^{-j-1}\le\epsilon_D$. Integration of the marks on the complementary event gives the truncated partition function exactly. The two log losses therefore both belong to $[0,-\log(1-\epsilon_D)]$. Their *difference* obeys
$$
 |\Phi_2-H_j(P)|\le E_K:=-\log(1-D^{-2}).                           \tag{8}
$$
This prices high occupation on at least one omitted face even when those faces form one connected network in the interacting law. Arbitrarily many distinct low-occupation faces can still contribute. The degree $j=O(\log(r/a)+\beta)$ grows with the cutoff. The error is $O(a^2/r^2)$ in the pressure itself.

**PROVED (budget).** Apply (2) also to $H_j$, calling its coefficients $h_j(T)$. The weights are repeated over the sheets, so the same exact holonomy cancellations hold. Set
$$
 R_j=H_j(P)-H_j(B)=
 \sum_{\substack{T\subseteq P,\ T\cap Q\ne\varnothing\\
                  T\ {\rm link\!-\!connected,\ has\ odd\ winding}}}h_j(T).
 \qquad \Phi_2=H(B)+R_j+\delta_j,\quad |\delta_j|\le E_K .           \tag{9}
$$
Here $H_j(B)=H(B)$. On any fixed even $r$, a sufficient remaining allowance is $R_j\le1/100-B_K-E_K$ on infinitely many $K$. Entrance forces $R_j\le1/100+B_K+E_K$ on the passing indices. Both margins tend to $1/100$ in physical units. The exact available signed allowance is $1/100-H(B)-\delta_j$. This is an endpoint representation. The separate interpolation at `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-signedpressure-opus.md:35–65,245–255` budgets $7/800$ before its last unit and leaves $1/3200$ of that unit after strips, tail and star. Equations (6)–(12) charge the full endpoint directly to its own $1/100$ allowance.

## 5. All coordinate planes, and the first failed bound

**PROVED (a nonzero summed contribution).** Take $B_0\subset B$ consisting just of $\Pi$ and the five-face caps. Each cap and its marked bottom face give a central face weight $w_\beta(g)w_\beta^{*5}(g)$, where $*$ is Haar convolution. In detail, transport the four roof edges to the bottom along the four vertical edges. For fixed vertical edges this is a product Haar change of variables. Calling the transported edges $V_i$ and the cyclic bottom edges $U_i$, the remaining integral is $\int w_\beta(\prod_i V_i)\prod_i w_\beta(U_iV_i^{-1})\,dV_i$. Integrating successively gives the fifth convolution at $\prod_i U_i$ by centrality and inversion symmetry. Its character coefficients are positive by (3). The product with $w_\beta$ has positive coefficients as well, since character products are characters of tensor products and the trivial convolution coefficient is positive. Thus in (5) for $B_0$, $0<v_d\le1$ for every $d$. In particular
$$
 0<12\log(1+\textstyle\sum_{d\ge2} v_d)
 \ \le H(B_0)\le-16\log(1-s).
$$
This is a strict, full-strength winding contribution to the orbit expansion. It sums all choices of cap faces and all joins between them. Adding the box and its many connections changes this particular group by at most $B_K-16\log(1-s)$, from (6) and the triangle inequality. Formula (5) already prices their combined signed value without paying twice.

**PROVED (summing over positions and orientations).** For each of the six coordinate orientations and each of its $D^2$ transverse positions, use a copy $B'$ of $B$ at that coordinate plane. Order the two tangent axes and the two remaining axes by their original indices, and translate the two transverse coordinates so that their base plane is at zero in the new chart. The origin of the two tangent coordinates stays fixed. Call this collection $\mathcal B$. All these masks use the **same** $h_j$ from (9), including the truncation on the originally specified $Q$.

If $T\subset B'$ omits even one of its $n$ ordinary planar faces, $H_j(A)=0$ for every $A\subseteq T$. Indeed the arbitrary subset of the attached part again gives a separately central positive $G_A$. In the closed plane formula the absent ordinary face forces $d=1$. The remaining scalar occurs sixteen times on both wirings. This proves $h_j(T)=0$. For two different masks pick a face on the first plane that crosses a seam of the second chart in one tangent direction of the first plane. In the other tangent direction choose an odd base coordinate so it is ordinary. This face is absent from the second mask. Only the second plane can contain faces crossing its own chart seams, and the chosen face is on a different coordinate plane. Hence every $T$ in the intersection of two masks has zero coefficient. Each nonzero coefficient covered by $\mathcal B$ is counted exactly once.

The finite degree on $Q$ causes only the following change to (6). Set $\tau_D=\epsilon_D/N_\partial$, $A_D=(1-\tau_D)^{-n}$. The pointwise ratio $w^{[j]}/w_\beta$ is at least $1-\tau_D$ by the one-face Markov bound. Both the truncation and the removed tail are positive type, since each is a positive sum of tensor powers after writing $1+x=1+\chi_2/2$. Thus the unnormalized Fourier coefficients of the truncation lie between zero and those of $w_\beta$. On every ordinary planar face its normalized coefficient is at most $q_\beta^{d-1}/(1-\tau_D)$. The extension of (4) to inhomogeneous ordinary faces uses their product in place of $c_d^n$. Each rotated mask still repeats its entire joint boundary law four times on a large plane, because the truncation profile is $D$-periodic. Equations (5)–(6) therefore give, once $A_D\eta<1$,
$$
 \left|\sum_{B'\in\mathcal B}H_j(B')\right|\ \le\
 B_K^{\rm all}:=6D^2\left(16\,\frac{A_D\eta}{1-A_D\eta}
                            +4 A_D^4\eta_4\right).
$$
Here $A_D$ stays bounded since $n\tau_D\le1$ and $D\ge4$. The entire price is $O((r/a)^2\exp[-c\,r^2/(a^2\log(1/a))])$ for fixed $r$. Write
$$
 R_*=\sum_{\substack{T\subseteq P,\ T\not\subseteq B'\ \forall B'\in\mathcal B\\
                   T\ {\rm link\!-\!connected,\ has\ odd\ winding}}} h_j(T).
 \qquad
 \left|\Phi_2(D)-R_*\right|\le B_K^{\rm all}+E_K .                  \tag{10}
$$
This follows from disjoint counting, (2) and (8). The next estimate pays some of the terms still in $R_*$.

**PROVED (summing over winding curves and all their cap choices).** We can pay a further part of $R_*$. Choose a direction $t$ in which the mask occupies just two adjacent layers, a different direction $y$ along which it extends straight, and call the other two axes $x,z$ in increasing order of axis index. Let $\gamma$ range over all unoriented simple cycles in the $(x,z)$ torus with both integer winding components nonzero and at least one odd. Use the torus $\gamma\times C_y$ at any $t_0$, where $C_y$ is the coordinate circle. On each horizontal edge of $\gamma$ whose positive $x$ link starts at even $x$, mark its $xy$ squares with even $y$. Add the other five faces of the positive $t$ cube at every mark, keeping all the bottom faces. Call the mask $B_\gamma$ with its axes and position understood. The marks have disjoint vertices by the parity spacing in $x,y$, including for horizontal edges in different $z$ layers. If $\ell$ is the length of $\gamma$, at least $D\ell/2$ ordinary surface faces remain.

Haar integration of the caps gives a product of five-fold convolutions times the corresponding bottom weights, as for $B_0$. This works with different positive-type face weights, because Fourier coefficients multiply under central convolution and tensor multiplicities are nonnegative under pointwise multiplication. Each effective normalized multiplier is in $[0,1]$. Path transport gives the subgroup generated by the nonzero parity winding of $\gamma$ and $e_y$. Each cap is attached in a contractible cube, hence the restricted cover has four components of degree four. Formula (5) holds with $v_d$ the product of the normalized face multipliers. At late cutoffs put $\widehat q=q_\beta/(1-\tau_D)<1$ and $v=\widehat q^{D/2}$. Each ordinary multiplier at $d\ge2$ is at most $\widehat q^{d-1}$ by the truncation bound above. Hence
$$
 0\le H_j(B_\gamma)\le 16\,\frac{v^\ell}{1-v^\ell}.
$$
The lower inequality uses $0\le v_d^4\le v_d$. There are at most $D^2 4^\ell$ cycles of length $\ell$ by counting rooted walks, $D$ layer positions, and $12$ choices for $t,y$. Since $\ell\ge D$, summing over all lengths gives
$$
 0\le\sum_\gamma H_j(B_\gamma)\le
 T_K:=\frac{192D^3(4v)^D}{(1-v^D)(1-4v)}\qquad (4v<1).            \tag{11}
$$
The sum here and below includes the axes and layer positions and takes each distinct cycle edge set once. Since $\tau_D\le D^{-2}$ and $1-q_\beta=3/(2\beta+3)$, eventually $1-\widehat q\ge(1-q_\beta)/2$. Thus (11) is $O(\exp[-c' r^2/(a^2\log(1/a))])$ at fixed $r$ for some $c'>0$. Even the simple diagonal cycles include independent choices of the order of the horizontal and vertical steps across each successive diagonal unit square. The bound charges every cap subset, its joins, and all the allowed cycles, with no count of area deformations paid separately.

To verify the counting in the signed expansion, a nonzero coefficient inside $B_\gamma$ must contain every ordinary face. An absent ordinary face forces $d=1$ in the surface integral even with partially occupied caps. No coordinate plane has all its ordinary faces inside $B_\gamma$. For a plane using $t$, choose another $t$ interval. In the base layer the $(x,z)$ faces are absent. In an $xy$ or $zy$ plane at that layer, $\gamma$ misses at least one edge of the corresponding full straight line, since a simple cycle containing that whole circle would equal it. Use the missing edge at odd $y$. At the roof layer only marked squares have roofs. Thus overlap with a coordinate mask has zero coefficient. For two curved masks with different thin directions, the required odd-$y$ copies of each edge of $\gamma$ visit every level of $x,z$ and their endpoints also visit every level of $y$. They cannot fit in a pair of layers in any other direction. With the same thin direction and different straight directions, one of the two base plaquette orientations of the first mask is absent at all levels from the second. With both directions fixed and different base levels, an odd-$y$ base face cannot occur among the roofs of the second. Finally at identical directions and level, distinct simple cycles each miss an edge of the other, whose odd-$y$ face is ordinary. This proves disjoint counting of all the nonzero coefficients in (11).

**PROVED (remaining budget).** Let $\mathcal U$ contain all coordinate masks in $\mathcal B$ and all curved masks just defined. Finite inversion gives
$$
 R_{\rm rem}=\sum_{\substack{T\subseteq P,\ \forall U\in\mathcal U:\ T\not\subseteq U\\
                  T\ {\rm link\!-\!connected,\ has\ odd\ winding}}} h_j(T),
 \qquad
 \Phi_2= R_{\rm rem}+\sum_{U\in\mathcal U}H_j(U)+\delta_j.           \tag{12}
$$
Set $b_K=B_K^{\rm all}+T_K+E_K$. Equations (6), (8) and (11), absorbing the polynomial prefactor into a smaller positive exponent, give for all sufficiently late $K$ at fixed $r$
$$
 |\Phi_2(r/a)-R_{\rm rem}|\le b_K
 \le -\log(1-a^2/r^2)+C\exp[-c\,r^2/(a^2\log(1/a))].
$$
Here $C,c>0$ are cutoff-independent and the preceding formulas give the finite-$K$ bounds. A sufficient condition is $R_{\rm rem}\le1/100-b_K$ infinitely often for one fixed $r$. Necessarily $R_{\rm rem}\le1/100+b_K$ on passing indices. The exact signed allowance is $1/100-\sum_U H_j(U)-\delta_j$. All mask prices also hold directly for the **untruncated** homogeneous face expansion, taking $\tau_D=0$, $A_D=1$ and $\widehat q=q_\beta$. The occupation estimate (8) further restricts the unpaid sum in (12).

**PROVED (first false inequality).** Replace each summand of $R_{\rm rem}$ by $[h_j(T)]_+=\max(h_j(T),0)$ and ask that it fit $1/100-b_K$. The following explicitly unpaid subfamily violates this inequality on the calibrated Wilson sequence. In $(x,z)$ start at $(i,i)$ for each even $i$ in cyclic order and take steps $+x,+x,+z,+z$, ending at $(i+2,i+2)$. In $(y,t)$ take the simple cycle $(k,k)\to(k+1,k)\to(k+1,k+1)$ for all $k$ cyclically. Both paths are simple for even $D\ge4$. The first uses three consecutive $x$ vertices in each even $z$ row and one in each odd row, and the second uses two consecutive $y$ vertices per $t$ row. Their product is a cubical torus of $4D^2$ faces. Mark the $xy$ squares on the first $x$ step of each block and the $y$ step at every even $k$. At each independently replace the square by the other five faces of the cube in the positive $z$ direction. There are $m=D^2/4$ choices of location.

To check the bump, the unit square $[i,i+1]_x\times[i,i+1]_z$ meets the first curve exactly in its starting horizontal edge. On row $i+1$ the curve has only the vertex at $x=i+2$. Its product with the selected $y$ edge therefore meets the original torus exactly in the square being replaced. Different cubes have disjoint vertices by the even spacing in the two factors. The resulting surfaces $\Sigma_I$ are distinct embedded tori homotopic to the original, with $A_I=4D^2+4|I|$ faces. Their two period increments are $e_x+e_z,e_y+e_t$. Each lifts to four connected tori of degree four by sheet transport. Winding in all four coordinates forbids containment in any two-layer mask. They also miss an ordinary face of every coordinate plane. In each mixed plane (one axis from each factor), the base product has at most two faces for fixed complementary coordinates. A new $xy$ roof or $yz$ side adds at most one for those coordinates, since the fixed $z$ or $x$ determines the even block and $t$ determines the $y$ step. An $xz$ plane contains only bump sides, at most $D/2$ since its fixed $y,t$ specify at most one selected edge of the second cycle. There are no $yt$ faces. These counts are below $3D^2/4$. The nonzero coefficients below thus belong to (12), by the missing-face test.

For $p\in\Sigma_I$, let $c_{d,p}$ be the normalized Fourier coefficients for $w_\beta$ or $w^{[j]}$ as prescribed in (9). They lie in $[0,1]$. For $w^{[j]}$ positivity follows by expanding powers of $1+\chi_2/2$ into characters of tensor powers. The upper bound follows by integrating $|\chi_d|/d\le1$ against the normalized positive density. Put $P_d=\prod_{p\in\Sigma_I}c_{d,p}$. An absent face has weight one, forcing the trivial representation in the entire connected closed-surface integral. On each of the four lifted surfaces each absent base face has lifts too. Only products of one-face normalizations remain with the same multiplicity on both wirings. Thus $H_j(A)=0$ for every proper $A\subsetneq\Sigma_I$. The same edge integral as in (4) on the full surfaces gives
$$
 h_j(\Sigma_I)=H_j(\Sigma_I)
   =16\log(1+\textstyle\sum_{d\ge2}P_d)
       -4\log(1+\textstyle\sum_{d\ge2}P_d^4).
$$
Write $u_{\min}$ for the smaller of the fundamental coefficients of $w_\beta$ and $w^{[j]}$. Since $P_d^4\le P_d$, this term is at least $12\log(1+u_{\min}^{A_I})\ge6u_{\min}^{A_I}$. The Wilson coefficient $u$ tends to one as $\beta\to\infty$. Indeed, for $0<e<1$, the normalized mass of $1-x\ge e$ is at most $e^{-\beta e/2}/\Pr_{\rm Haar}(1-x<e/2)$. Also $1-\epsilon_D/N_\partial\le w^{[j]}/w_\beta\le1$ by the one-face version of (8). After normalization, the difference of the two means of $x\in[-1,1]$ has absolute value at most $2(\epsilon_D/N_\partial)/(1-\epsilon_D/N_\partial)$. Hence $u_{\min}\to1$. Summing the positive family gives
$$
 \sum_I h_j(\Sigma_I)\ \ge\
 6\,u_{\min}^{4D^2}(1+u_{\min}^4)^{D^2/4}.                          \tag{13}
$$
The logarithm of the **lower bound**, divided by $D^2$, tends to $(\log2)/4$. In physical units the lower bound grows as $\exp[((\log2)/4+o(1))r^2/a^2]$. As a check on the order of summation, start with the ordinary flat $\Pi$ instead of the staircase torus and use its original $z$ caps. The flat supports have area $D^2+4|I|$, their positive sum is at least $6u^{D^2}(1+u^4)^{D^2/4}$, and they lie inside $B_0$. Nevertheless (5) bounds the *whole* $B_0$ contribution by $-16\log(1-s)$. This gives an example of the needed signed cancellation in a class where it can be performed. The time-directed detours in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-exactblock-astra62.md:116–140` give an earlier one-direction entropy example. Here the choices fill an area, and (5) also includes joins with the four-dimensional box. The separate column calculation at `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-windingcol-opus.md:336–366` explains the limitation of estimating fixed lists of transverse footprints.

**PROVED (meaning of failure).** Each factor restored in the truncated model lies in $[e^{-2\beta},1]$, so $|R_j|\le2\beta N_\partial$. By the individual mask bounds, $|R_{\rm rem}|\le 2\beta N_\partial+B_K^{\rm all}+T_K$. Consequently the *other* terms of $R_{\rm rem}$ have signed sum at most $2\beta N_\partial+B_K^{\rm all}+T_K$ minus the right side of (13). Large cancellations among the unpaid terms thus already follow, regardless of entrance. The first unproved inequality is the signed bound in (12) at one fixed $r$ infinitely often. It needs additive accuracy on the $1/100$ scale. Equation (13) disproves the sufficient positive-part estimate and gives no obstruction to this signed inequality.

## 6. Comparison laws

**PROVED (same head, different conditional fluctuation).** For the two-exponential weight write
$$
 W(x)=e^{b(x-1)}+e^\tau e^{Rb(x-1)},\quad
 p(x)=\frac{e^\tau e^{Rb(x-1)}}{W(x)},\qquad b>0,\ R>1.
$$
With a hidden slope $B'\in\{b,Rb\}$, $\Pr(B'=Rb\mid x)=p(x)$ and
$$
 (\log W)'(x)=\mathbb E(B'\mid x),\qquad
 (\log W)''(x)=(R-1)^2b^2p(x)(1-p(x))>0.
$$
For example, writing $u_W$ for its normalized fundamental coefficient, Haar integration by parts gives
$3u_W-b\mathbb E_W(1-x^2)=(R-1)b\,\mathbb E_W[p(x)(1-x^2)]>0$.
In the positive occupation expansion of §4, conditional on $x$ one now has a mixture of Poisson variables with means $(1+x)B'$. Its variance minus mean is $(1+x)^2(\log W)''(x)$. At $x=1$ and matched head $y=(\log W)'(1)$, strict convexity gives
$\mathbb E(2^k\mid x=1)=\mathbb E(e^{2B'}\mid 1)>e^{2y}$.
The Wilson moment bound used in (8) with $b=y$ therefore fails pointwise for this actual comparator, even at equal head. Continuity gives the failure near $x=1$ as well.

**PROVED for the partial prices, CITED for coexistence.** Using $Rb$ as a uniform upper slope recovers an occupation tail for each fixed $W$. Its Fourier multipliers are a convex combination of the two normalized Wilson multipliers, with weights proportional to $z_b$ and $e^\tau z_{Rb}$. They are at most $q_{Rb}^{d-1}$. Hence the mask prices in (6), (10) and (11) tend to zero for the fixed coexistence law. The same truncation with $Rb$ in its degree bound makes (8) tend to zero. The fixed coexistence weight of `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-wpar-astra62.md:19–39,159–171` has full $\Phi_2(D)>1/100$ at every $D\ge3$, by `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-exit-opus.md:73–97`. The thermal obstruction and its hypotheses were checked in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-wpar-astra62-check-opus.md:71–75`. For this comparator (12) therefore leaves $R_{\rm rem}>1/100-o(1)$. The high-occupation estimate distinguishes the two actions at matched head. Its weaker version and the uniform bound over joint boundary laws both hold at coexistence.

**PROVED (compact U(1) check).** Take $x=\cos\theta$ and Haar probability on the circle. Equation (1) needs only commuting translations of sheets. The occupation calculation (8) is identical. In the plane formula the characters are $e^{ik\theta}$ and their normalized Wilson multipliers are $I_{|k|}(\beta)/I_0(\beta)$. The proof of (3) starting at $\nu=0$ bounds them by $(2\beta/(2\beta+1))^{|k|}$. In (4) the boundary characters can be conjugated according to orientation. Inversion of all links preserves the masked U(1) Wilson weights and conjugates this product, so its joint expectation is real. Now both $k$ and $-k$ occur and the geometric sum bounding $\sum_{k\ne0}|v_k|$ is at most $2s'/(1-s')$ for $s'=(2\beta/(2\beta+1))^n$. On the tested logarithmic sequence this still tends to zero. The extra multiplicity of two also multiplies the geometric sum for each curved mask. The fundamental multiplier tends to one by the same concentration estimate used in (13), and keeping the $k=1$ term proves the same positive-part failure. This test uses only finite-volume U(1) integrals. The SU(2) factor $3$ improves bare-plane damping, while the four-dimensional signed remainder stays open.

## Verification and handoff

**CHECKED by the author, finite geometry guide.** A separate coordinate implementation compared the four signed link indices of (1) with ordinary plaquettes of the $2D$ torus. It covered every face and every sheet at $D=4,6$, including double seams. It checked the disjoint square boundaries of the attached box, a missing ordinary face for every ordered pair of distinct coordinate masks, and the four degree-four lifts of the tested deformed tori. For the two curve geometries it tried every choice of bumps at $D=4$ and the empty, single-bump and full choices at $D=6$. An initial request to adjust the scheduling priority returned “Operation not permitted”. The final run verified inherited niceness 15 in the process and used one BLAS thread. The peak resident memory was under 20 MiB. The script and its output are `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteh-wilsonentrance/geometry.py` and `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteh-wilsonentrance/geometry.out:1–4`.

**ARGUED (verification scope).** The PROVED statements above have written symbolic proofs. No finite enumeration or numerical value from the guide is a premise. SSH returned “Operation not permitted” before the Mini memory check could run, so no Lean job started and there is no new axiom output. The analytic argument has had author review only. The coexistence and release theorems retain the cited sources' standing.

RESULT: PROVED exact cancellation of face supports with trivial sheet holonomy, cutoff-vanishing full-strength prices for the specified coordinate and curved winding families, and the Wilson high-occupation bound (8). The positive-part estimate for the remaining winding terms fails by (13). The first unproved step is the signed inequality (12) with allowance $1/100-\sum_{U\in\mathcal U}H_j(U)-\delta_j$ at one fixed positive even $r$ for infinitely many $K$. Entrance and the scalar mass gap remain open here.
