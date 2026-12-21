# OC127. Measuring neutral heat by two cuts and ordinary open paths

21 December 2026 UTC. Working argument only. No independent check, formal standing or empirical input. The estimate on the remaining connected correlations is open.

## 1. A deterministic upper at the same period

Use the isotropic four-dimensional pure Wilson SU(2) law, probability Haar, all temporal transports and plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$. Let $n=3s^3$, $w$ the exponential of minus half the spatial cost on a row and $T_a$ the transfer with both factors $w$ and temporal crossing coupling $a$. Thus $T_0=|w\rangle\langle w|$. Write $T=T_\beta$, $\lambda=\|T\|$, $R=T/\lambda$, $Z_j=\operatorname{Tr}P_0R^j$, $g_j=\log Z_j$ with [NW124](neutral124.md)'s spatial flat center projection. Set $L=2d\ge6$, $q\ge0$ an integer, $t=d+2q+1$, $\ell=\log(2+\beta)$.

Designate two opposite crossings, retaining one independent uniform flat sign in each intervening arc of $d-1$ steps. Use one of two choices at each cut. The first joins the rows. The second attaches a separate open tail of $q+1$ steps to each row. Only the adjacent step on each tail has variable coupling. End each open path in $w$ so its last spatial weight is complete. In formulas put
$$
 F_a=T_a,\qquad u_a=T_a T^q w,\qquad
 O_a=|u_a\rangle\langle u_a|/c_q^2,\qquad c_q=\langle w,T^q w\rangle .
$$
The harmless constant makes $O_0=F_0$. It need never be measured. For $i,j\in\{F,O\}$ write
$$
 W_{ij}(a,b)=\operatorname{Tr}(i_a P_0T^{d-1} j_b P_0 T^{d-1}).
$$
All draws below use the actual positive path integrals. A gap sign can be absorbed on an open path by a flat change on its remaining rows. $H_i$ is the sum of unit-coupling plaquette costs on the variable crossing or pair of crossings at cut one, $H_j$ the corresponding sum at cut two. Let $e_F=1$, $e_O=-1$. Then
$$
 \boxed{\quad
 C_q=\sum_{i,j} e_i e_j\int_0^\beta\!\int_0^\beta
      \operatorname{Cov}_{ij,a,b}(H_i,H_j)\,da\,db,
 \qquad 0\le C_q-g_L\le K n\ell\,d/t.\quad}                    \tag{1}
$$
Here $K$ is absolute. Thus an $o(s)$ test on this **signed** sum loses no period and needs no lower on a rare event. It suffices to take $t/(d s^2\ell)\to\infty$. This is a polynomial length choice in the calibrated range.

**Proof.** The mixed log derivative is the covariance. All lower sides cancel because the cuts agree at zero, leaving
$$
 C_q=\log\frac{W_{FF}(\beta,\beta) W_{OO}(\beta,\beta)}
                  {W_{FO}(\beta,\beta) W_{OF}(\beta,\beta)}.
$$
Put $B_j=\langle w,R^j w\rangle$. Since $w$ is neutral, the three distinct factors are
$$
 \lambda^L Z_L,\qquad \lambda^{2t} B_t^2/c_q^4,\qquad
 \lambda^{t+d} B_{t+d}/c_q^2
$$
in the order $FF,OO,FO=OF$. Thus $C_q=g_L+2\log(B_t/B_{t+d})$. In particular $q$ is added only to the auxiliary paths, never to the period being tested.

For the positive unit Perron vector $\psi$, $T(x,y)\le w(x)w(y)$ gives
$\lambda\le\langle\psi,w\rangle^2\le B_j\le1$ by transfer positivity. Also $\lambda\ge e^{-K_0 n\ell}$ by a unit test constant on the product of radius $c/\sqrt{1+\beta}$ caps about identity and zero outside. Restrict temporal links to the same caps. The Haar volumes cost $O(n\ell)$ in the negative logarithm and each plaquette costs $O(1)$ there. By the positive spectral expansion $B_j$ decreases and $\log B_j$ is convex, so
$$
 0\le\log(B_t/B_{t+d})\le(d/t)\log(B_0/B_t).
$$
This proves (1) even for arbitrarily slow modes. An open path of fixed length cannot be silently replaced by its ground component.

## 2. Which parts disappear

In the open-open law the two paths are independent and identical after orientation reversal. Thus the open-open covariance is twice the response within one path. With only one open cut there is a single path. In the closed law there is just one circle. The four signs in (1) remove every contribution depending on either cut alone, without localizing the bulk by postulate.

For $0<a_0\le c$ with $c$ absolute, restricting **both** integrals to $[a_0,\beta]$ changes (1) by at most $K n a_0^4$ when $s\ge4$, $a_0\le\beta$. In particular the omitted strips cost $o(s)$ at $a_0=o(s^{-1/2})$.

To see this, divide each temporal factor at coupling $a$ by its one-link Haar integral $z(a)$. These scalar factors have zero mixed log derivative. Conditional on the spatial rows, the integration at one crossing is over independent temporal vertex variables $g_v$. A normalized edge factor $f_e$ integrates to one in either endpoint, $|f_e-1|\le K a$ and $|\partial_a f_e|\le K$ for $a\le c$. Its derivative integrates to zero. To bound the term differentiating edge $e$, hold fixed the gauges outside distance two of its endpoints. Expand the other factors incident to this neighborhood as $1+(f-1)$. With at most two further nonconstant factors, the component of $e$ is a tree by girth at least four. All its vertices lie in the neighborhood. Integrate a leaf to get zero. All remaining terms total $O(a^3)$ by bounded degree, and the undifferentiated local integral is bounded below by a constant. This proves an $O(n a^3)$ bound on the normalized log derivative with arbitrary exterior data. Integrate the other derivative to its two endpoints first, then integrate this bound. Use the second strip only on the remaining rectangle.

## 3. A precise sampling price

No covariance subtraction is needed in numerical integration. Integrating the second variable exactly reduces (1) to four one-dimensional integrals of $-E H_i$ with the other cut fixed at $\beta$. For any one of these let $f(a)=\log W_{ij}(a,\beta)$. Then
$$
 f'=-E H_i,\qquad f''=\operatorname{Var}H_i,\qquad
 0\le f(0)-f(\beta)\le K n\ell .
$$
For the last bound the zero-cut factors against $F,O$ respectively are
$\lambda^{L-1}B_{L-1}$ and $\lambda^{2(d+q)}B_{d+q}^2/c_q^2$. Use the three factors above, $c_q=\lambda^q B_q$ and $Z_L\ge1$. The large tail lengths cancel.

Take $y=\log(1+a)$ and the vote $Y=-(1+a)H_i$. Then
$$
 \int\operatorname{Var}Y\,dy=\int_0^\beta(1+a) f''(a)\,da
 \le -f'(0)+f(0)-f(\beta)\le K n\ell .
$$
The total variation of the mean as a function of $y$ is at most this bound plus $f(0)-f(\beta)$, by differentiating $(1+a)f'(a)$. Split the $y$ interval into $J$ equal pieces of length $h$. Take one independent uniform position and a fresh exact draw there in each piece. Return $h$ times the sum. The variance is at most $Khn\ell+K^2h^2n^2\ell^2$ by conditioning on positions and summing the squared oscillations of the means. Hence for additive tolerance $r>0$ and failure $0<\delta<1/2$, independent repetitions and a median need in all
$$
 O\big((1+n\ell^2(r^{-1}+r^{-2}))\log(2/\delta)\big)
$$
exact path draws. Each has $O(n(L+q+1))$ links. Direct Haar rejection costs at most $\exp[K\beta n(L+q+1)]$ proposals in mean per draw, using the positive action before the constant rescalings. No efficient sampler or inference of a uniform limit from finitely many draws is claimed.

## 4. How to use the estimate and how it can fail

For [WT126 §3](cycle126.md) take dyadic $m$, $s=m^{12}$, $S=s/m$, $c'\log m\le\beta\le m^B$, fixed positive $c',B$, and even $L\sim C m\log S$ for fixed $C>0$. Enclose each entire padded [ET126](tensor126.md) adjoint record in an $h$-step slab, $h=o(m)$, and take $p=L+2h$. For the actual assignment error $M_2$ on these records, [CY126 (4)](cycle-critic126.md) gives
$$
 -\log M_2\le 2g_p+4g_L+\log(81/64)\le 6C_q+\log(81/64).
$$
Here $g_L$ uses the earlier period at the same coupling. For instance $q=\lceil d s^2\ell\log m\rceil$ makes the deterministic upper error $O(s/\log m)$. Conversely [WT126 (1)](cycle126.md) controls $g_p$ by the successful test at $p$, so the corresponding $C_q$ computed at $p$ is then $o(s)$. No reversal at the shorter period is claimed.

On [MP112](match112.md) and [TL125](lifts125.md)'s additional hypotheses the missing $o(s)$ estimate would give edge $21/(11C)$ on the bounded buffered completion. Choose the infinite-volume phase first at each cutoff, then the auxiliary circles at the same coupling. Use one common refinement for the fixed windows, then allow arbitrary waits. The auxiliary open paths in (1) are finite and require no pure-phase selection. No continuum construction or gap follows here.

**Sharpness without Wilson geometry.** Take any polynomial $t=d+2q+1\ge2d$, $\delta=e^{-n}$, $w=(\sqrt{1-\delta},\sqrt\delta)$, $\psi$ the reversed vector, $P=|\psi\rangle\langle\psi|$, $\rho=e^{-n/(2t)}$ and $T=(\delta/2)(P+\rho(I-P))$. This symmetric strictly positive two-state matrix is bounded entrywise by $ww^*$ and has positive spectrum. The interpolation $T_a(x,y)=w_xw_y[T(x,y)/(w_xw_y)]^a$ for $0\le a\le1$ is positive semidefinite by its two-by-two determinant. Use trivial center. Then $g_L\le\log2$ but
$$
 B_j=4\delta(1-\delta)+(1-4\delta(1-\delta))\rho^j,\qquad
 C_q-g_L=nd/t+O(e^{-n/4}).
$$
Indeed $\rho^{t+d}\ge e^{-3n/4}$. Even at $t\asymp d s^2$ the heat tends to zero and the bias is of order $s$. This falsifies a shorter uniform replacement on those transfer assumptions.

A single neutral rate $S^{-2}$ contributes at most $\log 2$ even if wholly hidden from a selected read. It can be adjoined to $S^3$ independent binary rates $E>3/C$ with vanishing additional heat from the latter. In contrast, for the zero-deleted massless gas each nonzero momentum with $\|j\|_\infty\le S/(12 C\log S)$ costs at least a fixed positive constant at period $L/m$, already giving order $(S/\log S)^3$ or larger. These are spectral controls only. No Wilson records are assigned to them, and no phase returns are inferred from the heat.

## 5. Source checks and decision

After the [saved source notes](reading-openai.md), the following steps were checked directly in the pinned TeX. The transfers used here are elementary.

* [Euclidean, exact.tex 100–116](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/exact.tex#L100-L116) changes internal topology with zero-width arcs while retaining the exterior ports. Here the two topologies have exactly the same kernel at zero coupling after division by $c_q^2$.
* [Arithmetic, 2393–2407](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2393-L2407) removes inconsistent tuples using an unmatched independent sign, then averages over a shared permutation. In §2 independent temporal Haar integrations remove leaves. Neither arbitrary local sign changes nor label permutations preserve Wilson weights.
* [Adelic, 14341–14373](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14341-L14373) discards atypical independent words before rebalancing dyadic bins. A vanishing discarded mass could exceed the entire assignment error here. The bound on $B_t/B_{t+d}$ discards no paths.
* [Simultaneous, 10299–10350](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L10299-L10350) supplies both input differences and uses freshness separately at each step. [Dedekind, 7295–7326](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7295-L7326) keeps the common baseline identical across the two evaluations while accounting for the carry separately. Here the mixed difference cancels the bulk factors exactly. Its remaining boundary ratio must still be paid.

Compare [FR62](force62.md)'s noise on observations, [TS112 §2](tensor112.md)'s crossed sources and [TC113](tensor113.md)–[BS113](swaps113.md)'s two-copy assignments. The present integrals use one circle or ordinary open paths with varying positive crossing strengths. [Finite tests](tensor127.py) compare both integrals, the four endpoint contractions and the heat formula, then test the forest cancellation and the short-tail obstruction. They do not estimate the needed Wilson correlations. Retain the signed combination before taking absolute bounds. The central and strong couplings in (1) remain open.
