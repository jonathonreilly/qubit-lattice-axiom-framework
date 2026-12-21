# UC129i. The log heat density uniformly in the coupling

21 December 2026 UTC. Working argument. Ordinary pure isotropic SU(2) Wilson tori in four dimensions, probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$. Use [FD129i](decay129i.md) and [QR129i](rigidity129i.md), including their proofs. The short-period input below uses the open-tile Gaussian calculation [TP65 §§1–2,4](pressure65.md). A coarser argument replaces its loop estimates here. Independent check open.

Write $a_\beta(n)=\lim_{N\to\infty}N^{-3}\log\operatorname{Tr}P_N^n$, where the symmetric full Wilson transfer is divided by its Perron value. The result for even $n\ge4$ is
$$
           \boxed{\displaystyle
                \sup_{\beta>0} a_\beta(n)\le C e^{-c\log^* n}.}     \tag{1}
$$
Both constants are absolute, with $\log^*$ as in FD129i. The supremum comes **after** spatial volume. Section 4 gives a joint version. The bound tends to zero too slowly to exclude any power law in period.

## 1. Smaller rectangles and a common reference

In FD129i use $m=64$. Replace the cube in (9) by the tile with spatial sides $(2L,mL,mL)$ and base ranges starting at $(-L,0,0)$. It consists of two rectangles of volume $V=m^2L^3$. The dissemination is unchanged. The list and its axial mirror lie strictly inside that tile and in the interiors of the two halves, with exactly the corresponding periodic reflection in the half tiles. Reconnect only once, across the middle and periodic seams. With $g=G_{n,N}/N^3$ and $q_+=(a_\beta(R)-g)_+$ this gives (10) with log cost
$$
                          D=2V q_+ + C\beta R L^2 .
$$
Use $\nu_0$ for the projected thermal density of a half tile. The top and left cost remains at most $D$ by (10) with $\nu_0$. In FD129i §§4–5 use instead $\nu=(\nu_0+\pi')/2$, where $\pi'$ is the actual law of the diagonally reflected list written in the same coordinates. In (11) the ratio $\pi'/\nu$ is at most two and $\nu\ge\nu_0/2$. Therefore $\|R_0\|_{\rm HS}^2\le4e^D$ directly. The bounded-test argument in (12) with this reference yields $\log\operatorname{Tr}A^2\le D+O(1)$. Jensen still contributes a nonnegative half divergence. No other estimate depends on the choice of reference.

Thus the coefficient of $D/V$ in the comparison is $5/4$. The resulting contraction factor is
$$
      \frac{5/2+1/4+4/m}{5/2+1/2}=\frac{15}{16}=\theta .
$$
We will use the following uniform form with $B=2+\beta+\beta^{-1}$, $R,n$ powers of two,
$$
 \begin{gathered}
   R\ge C B^C,\qquad \log\log n\ge C R^4,\\
   a_\beta(n)\le\theta a_\beta(R)+ C B/\sqrt{\log R}.             \tag{2}
 \end{gathered}
$$

To verify the constants, in FD129i each link, seam or entropy price comes from bounded incidence with log cost $C\beta$ per slot, including the comparison to constant kernels. The Perron bounds on a volume $v$ have log cost $C\beta v$ by the one-step bounds. Thus (7) has numerator $C\beta$, as do the errors from bridge comparisons. The log convexity error in §5 has the same factor. A fixed additive constant after taking logs in (12) is harmless. The only small variation error to be absorbed there is at most $\exp(C\beta V-M^6)$ for $M=4mL$.

For QR129i it suffices to impose $M\ge C B^C$ and $\log\log n\ge C M$ with an absolute coefficient. Here are the dependencies, denoting the number of slots there by $D_0=O(M^4)$.

* The pressure price is $C\beta/n$ and the resampling error is at most $C\sqrt{\beta}(M+1)^2/\sqrt n$. The Gaussian mark costs are linear in $\beta$.
* The Taylor tail at $p=\lceil(\log n)^{1/3}\rceil$ is bounded by $e^{C B D_0}(CB D_0)^{p+1}/(p+1)!$. From the displayed harmonic eigenvalue lower bound in QR129i the log inverse cost on degrees up to $4p$ is at most $C B D_0+C p\log(B(p+1))$. Thus the tail is at most $e^{-2p}$ and the log cost in the quadratic tilt term is $o(\log n)$ uniformly on this range.
* For the extension in QR129i (6), the minimum to power $1/4$ costs at most $(CB)^{k/2}(k+1)^{k/2}$ in degree at most $4k$ in addition to $\rho^{1/8}$. The log loss after summation is bounded by $C B^4(D_0+1)^2$. The exponent $1/16$ is unchanged. Choosing the absolute coefficient of $M$ in $\log\log n$ greater than $3C_0\log16+3$, with $C_0$ bounding the number of extensions divided by $M+1$, makes $16^{-C_0(M+1)}p/10$ dominate this polynomial and $M^8$.

These checks give (2), increasing the absolute threshold to cover the dyadic interval count.

## 2. An initial bound outside the compact range

We need only
$$
 \begin{aligned}
       a_\beta(n)&\le C\beta &&(0<\beta\le1),\\
       a_\beta(n)&\le C(n^{-3}+n\beta^{-1/9}) &&(\beta\ge2).
                                                                    \tag{3}
 \end{aligned}
$$
For the first inequality compare the period-four integral to the constant-vector lower on the transfer norm and use monotonicity. For the second, the stronger TP65 (1) suffices. To specify a shorter dependency path we give a derivation using only its determinant and trial measure. Work at fixed $\beta,n$ on even spatial sides tending to infinity along multiples of the tile length.

On an even ordinary torus write $H_p$ for a single plaquette cost without $\beta$. The restriction of every link to a ball of radius $\beta^{-1/2}$ about the identity gives a partition lower $\exp[-C\,\mathrm{vol}\log(2\beta)]$ by chord length and Haar volume. Disseminate the observable $\exp(\beta H_p/4)$ on the closed unit four-cube in every direction, by the trace inequality of FD129i §3 with unit strips. Tangential boundary observables are allowed in the marked kernel. Each plaquette occurs at most four times, since it is in four closed unit cubes. Thus the tilted unnormalized integral is at most one, and
$$
                    \log E\exp(\beta H_p/4)\le C\log(2\beta).
$$
Integrating the tail from this inequality, using probability at most one up to $C\log(2\beta)$ for $\beta H_p$, gives $\|\sqrt\beta(U_p-1)\|_4\le C\sqrt{\log(2\beta)}$.

Tile only space into open cubes of side $l$ and use the ordered axial tree and root temporal link in [TP65 (4)](pressure65.md). Each scaled exponential link coordinate after the tree gauge and each scaled temporal deviation from the root has fourth norm at most $Cl\sqrt{\log(2\beta)}$. Indeed commute the single edge through the remaining ordered runs to close the tree paths, or the temporal edge through all three runs to the root. This uses at most $3l$ individual plaquettes with conjugations and inversions preserving chord. The log angle costs at most $\pi/2$ times the chord. Taylor expansion of four unit factors, with common temporal rotations moved through the spatial link, gives an error at most $C\beta^{-1/2}\sum |x|^2$ between the scaled plaquette displacement and the linear one, summing over its scaled coordinates. The absolute error in expected half squared norm is at most
$$
          C\left(\frac{l^2\log^{3/2}(2\beta)}{\sqrt\beta}
                              +\frac{l^4\log^2(2\beta)}{\beta}\right).
$$
Jensen under the true measure bounds its log integral above by the quadratic log integral plus this cost per face, dropping nonnegative crossing costs. The Haar densities in these coordinates are bounded by their values at zero. By the determinant formula [TP65 (5)](pressure65.md) the transverse Gaussian integral is maximized at identity temporal winding, giving $J_I$ there as upper comparison per tile.

For the reverse comparison use TP65 §4. Its penalized Gaussian at identity winding costs $O(l^2 n\log(2l))$ in log determinant. In detail, the linear face covariance is a projection, so each tree coordinate, a sum along a strip of at most $3l$ signed faces with bounded multiplicities, has variance $O(l)$. Penalizing all coordinates at crossing faces by their half squares bounds those variances by one and the determinant cost follows by Hadamard. In the stereographic chart the linearization error obeys the same bound as above and the Haar correction costs $O(l/\beta)$ per variable. Restricting the root time links and the between-tile links to chord $\beta^{-1}$ costs $O(\log(2\beta)/l)$ per site. The rotations they add to the mixed linear faces cost $O(\sqrt l/\beta)$ in second norm. Crossing faces then have bounded mean action. Jensen under this trial measure gives the lower comparison.

Take $l$ of order $\beta^{1/8}$. Both errors per site are $O(\beta^{-1/9})$ including the logarithmic seam term. The same comparison holds at every even time length. Subtract the infinite-time pressure at this **same tile size** and multiply by $n$. By TP65 (5) the surviving term is at most
$$
 \frac{6}{l^3}\sum_{j\in\{0,\dots,l-1\}^3\setminus\{0\}}
                     -\log(1-e^{-c n |j|/l}) \le C n^{-3}.
$$
Indeed expand the logarithm and bound the lattice exponential sum off zero by $C(l/(kn))^3$ at order $k$, by shells. The transverse multiplicity is at most two and the energy is bounded below by $c|j|/l$. This proves (3) with no appeal to a uniform mass estimate.

## 3. Iteration with a moving initial period

Take $R_0$ the first power of two above $\exp(C_* B^6)$ with $C_*$ sufficiently large absolute. Then (2) applies and
$$
                       a_\beta(R_0)\le C B^{-1/12}.
$$
For large $\beta$ use monotonicity from an even period of order $\beta^{1/36}$ in (3). For small $\beta$ use the first bound. Bounded intermediate couplings require only the period-four estimate.

Take $R_{j+1}$ the first dyadic integer above $\exp\exp(C R_j^4)$ as in (2). Since $\log R_{j+1}\ge16\log R_j$ the additive errors at $R_j$ are at most $C B^{-2}4^{-j}$. Iteration gives $a_\beta(R_j)\le C B^{-1/12}\theta^j$. For $R_j\le n<R_{j+1}$,
$$
      \log^* n\le \log^* R_0 +3(j+1),\qquad
      \log^* R_0\le C+C\log B .
$$
Decreasing an absolute $c>0$ proves (1) in this range. For $n<R_0$ the same argument with $j=0$ applies whenever $a_\beta(n)\le C B^{-1/12}$. This covers small coupling and, for large coupling, all periods beyond the even starting period of order $\beta^{1/36}$. Below that period (3) directly gives $C n^{-3}$ after increasing the constant. This finishes the uniform assertion.

## 4. Joint limits and two actual estimates

For any even spatial side $N\ge4$, with no relation between $n$ and $N$, and any even $4\le k\le n$,
$$
       0\le G_{n,N}/N^3\le C e^{-c\log^* k}
                              + C k\log(2+\beta)/N .             \tag{4}
$$
To see the logarithmic cost in (4), extend spatial periods one at a time in the **ordinary log partition per site**. For a direction of even length $N$ the decrease to its infinite-length value is between zero and $C\log(2+\beta)/N$. Indeed in that direction bound the normalized log heat at $N$ by its value at four, using the small-ball lower on the norm from the constant test restricted to the small spatial links and the integral over small normal links, and the upper one on the unnormalized integral. The balls have radius $\min(1,\beta^{-1/2})$ and per-link log price $O(\log(2+\beta))$. The bound is independent of all transverse sizes, so it also bounds the changes when the other two spatial lengths are extended in succession, by taking limits. The infinite-time pressure at spatial side $N$ is at least the bulk $f$ by the same direction comparison. Subtract it from the period-$k$ pressure on that side, multiply by $k$, and use monotonicity to pass to $n$. Thus (4) tends to zero for $n,N\to\infty$ with $\log(2+\beta)=o(N)$, taking e.g. the largest even $k\le\min(n,\sqrt{N/\log(2+\beta)})$.

* For the [FR62 (7)](force62.md) experiment at noise-window slope $a_0>0$ and $N\ge8$, truncate the nonnegative integral of FR62 (1) at $a_0 n$. This gives $3a_0 n J_{N,n}\le 2G_{n,N}/N^3$ for every even $n\ge4$, and (4) controls the right side directly. No large-noise remainder estimate is needed for this direction. After space first $n\limsup_N J_{N,n}\le C a_0^{-1} e^{-c\log^* n}$ uniformly in coupling.
* Let $\mathcal N_{N,\beta}(\epsilon)$ count eigenvalues of the normalized transfer of size at least $e^{-\epsilon N^3}$ with multiplicity. Then $\log\mathcal N_{N,\beta}(\epsilon)/N^3\le n\epsilon+G_{n,N}/N^3$. In particular $\sup_\beta\limsup_{N\to\infty} N^{-3}\log\mathcal N_{N,\beta}(\epsilon)\le C e^{-c'\log^*(1/\epsilon)}$ for small $\epsilon>0$, by even $n$ of order $\epsilon^{-1/2}$, with even sides in the limit. This is an entropy bound near zero **energy density**. It permits arbitrarily small positive individual energies.

For [CR62 (2)](critic62.md), taking $n$ of order $\log N$ at fixed coupling yields $G_{n,N}=o(N^3)$. The required bound there needs a fixed **power saving** against $N^3$. The factor in (1) decays more slowly than every negative power of $n$. No claim about the positive physical rate, identification of a total continuum system or vacuum uniqueness follows.
