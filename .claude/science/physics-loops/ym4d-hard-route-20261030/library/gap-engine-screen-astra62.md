# Repo search

Row 2060, Codex, at `2da7e433d`. Research text, GUIDE role. The row-specific prior file is absent. The brief has no separate “Repo prior work” list.

- Refs searched in Markdown and TeX were `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`) and `pr/10141` (`c73ad7b177d9`). Terms were current variance, dressed move or stiffness, engine screen, Lemma EMB, spin test or bubble near variance, and Schrödinger functional. The narrow dressed-estimate query returned no hits. Neither did Coulomb slice, dressing, gauge or line holonomy near the target terms.
- On main, `research/mass-gap/library/prior/gap-fullread-1.md` §8 records the result of Lüscher, Narayanan, Weisz and Wolff. In their stated angle and size range the abelian SF background minimizes the lattice action up to gauge. Their one-loop coupling differentiates the entire effective action. Row 720, `research/mass-gap/library/gap-phys-seed.md` Q6, leaves the exit from that response to the periodic seed open. Under the same `prior/` path, `gap-small-volume-lit.md` (van Baal §3.3) reports agreement with perturbative running over the measured volumes. `gap-vir-lit.md` §6 records the measured finite-size evolution. `gap-seed-lit.md` S4 treats perturbative cutoff errors. They give no coefficient for a projected score. The November 8 digest, `library/prior/repo-search-2026-11-08.md`, treats retained covariance and tagged currents in the UV construction.
- In this checkout, row 1011, `library/gap-pinned-cell-gauge-max.md` §§3.2–3.4, 4.5, gives the Hessian, the bracket Ward identity, the shell measure and the exact sheet embedding. Row 1009, `library/prior/gap-o4-pinned-cell-read-opus.md`, gives the sheet variance test. Rows 1332/1335 give the size threshold. Rows 2043–2047 are the five drafts identified in `library/gap-crux-skeleton-combined.md` (2048), §§1–3, 7. Row 2044 §3.3 specifies the squared-covariance readout. Row 2047 §4.3 computes the total one-loop coefficient from the charged Gaussian determinant.
- Rows 1244 and 1526/1527 already supply the spin bubble. In `library/gap-mini-solve-aa-opus.md` §2 and `library/gap-agy-seed-approaches-neon-check-astra62.md` §(iv), the hard-shell spin test recovers the variance of the projected spin observable. In Feynman gauge its coefficient is four times the squared adjoint charge times the scalar shell coefficient. Equation (3.5) of `library/gap-agy-seed-approaches-neon.md` uses one curvature plane. Its equality concerns that observable. The choice of current, its overlap with the test, and the sheet restriction enter the present screen.
- The outline index (chunks 04, 08, 10, 19 and `obligations.md`) leads to `YM4_sketch_500.tex` 3986–4004 (B3), 8465–8496 (CF4–6), 11313–11340 (transported Hessian) and 20348–20363 (RF10). RF10 asks for the full coefficient in the actual lattice flow. CA-I, `theorem_0_complete_account_raw_I.tex` 3882–3930, `4.2:lem-one-loop`, cites Bałaban, CMP 109 (1.22), Theorem 3, and CMP 116 (2.41), for the bounded cumulative finite part. Credit Ethan Sussman and Levent Alpoge, with Claude and Codex, for the outline and account at `31a47c543775`. Credit Tadeusz Bałaban for the papers, including the regular-background theorem quoted in `library/lit-balaban.md`. Registry entries C-one-loop, H-OL and OL-TRANSFER concern the complete RG increment. I found no owner there for the two projected currents.

## Screen fixed before calculation

Use the coefficient of $\log(R/a)$ in $\operatorname{Cov}(X,Y)^2/(N\operatorname{Var}Y)$. Here $X$ is the score of the chosen lift of the boundary motion and $N$ is its classical curl energy. Use zero for a zero test. Form A requires a fraction strictly greater than $2/3$. The second cutoff is $1/2$.

**Designs fixed before the symbolic run.** Use a slab with periodic spatial directions. Select one spatial direction $s$ and a Cartan generator $H$. Vary the mean tangential connection on the two time faces. The harmonic extension is affine in time. Design I moves the upper face and uses the Coulomb slice of the reference field. Design II moves the two faces in opposite directions and uses the Coulomb slice of the moving background. Both use the bracket between the temporal potential and the $s$ polarization on the middle half of the slab. This avoids end contact terms. Both also use the left rotation of the $s$-line mean. This last part has a direct test on an EMB sheet, where one link spans the line. The scores include changes of coordinates in the slice. Compute their overlap with each test before dividing by its variance.

## The Gaussian experiment

**PROVED below, by hand, for these two designs.** On a four-dimensional slab the fractions are $2/11$ and $8/11$. The second clears form A by $2/33$. The two lifts have the same classical electric field. Their currents differ already in the mixed temporal and spatial term of a single plaquette.

### Data, units and order of limits

Take $n=R/a$ lattice spacings in time and in each of $m=d-1$ periodic spatial directions. For the formulas take $4\mid n$. Rounding the two ends of a half-slab changes its time fraction by at most $2/n$. Work at the trivial classical field, in its Cartan electric tangent direction. The potential is constant across each spatial slice. A potential constant also in time would have zero curl and could not normalize this test.

Use anti-Hermitian colour matrices and the Wilson metric $\langle v,w\rangle=-\operatorname{ReTr}_\rho(vw)/\dim\rho$ in a faithful unitary representation. Select $\|H\|=1$ in a Cartan subalgebra. Write $J=\operatorname{ad}H$ and $c_H=\operatorname{tr}(J^*J)$. Cyclicity makes $J^*=-J$. For unit imaginary quaternions $[i,j]=2k$ and $[i,k]=-2j$, so $c_H=8$ for $SU(2)$. The two invariant forms $\langle\ ,\ \rangle$ and $-\operatorname{tr}(\operatorname{ad}v\operatorname{ad}w)$ are proportional on a compact simple algebra. Indeed each eigenspace of the self-adjoint map relating the forms is invariant under all brackets, hence an ideal. This gives the formula for every simply connected compact simple group, including groups with trivial centre.

**CITED benchmark.** Use $g_1=11c_H/(24\pi^2)$ per unit of log length. It is $11/(3\pi^2)$ in the $SU(2)$ card units. For the fundamental representation of $SU(N)$, CA-I 3882–3898 gives $c_H=2N^2$. This agrees with RF10. For the general-group conversion, row 2047 §4.3 gives the charged heat trace. Per eigencharge $q$ of $J/i$ its normalized vector and ghost factor is $x\cosh(2x)/\sinh x$, with $x=sqE$ for electric amplitude $E$ in Euclidean space. Its quadratic coefficient is $2-1/6=11/6$. The scalar heat density is $(4\pi s)^{-2}$. Integration with $ds/s$ from $a^2$ to $R^2$ gives $2\log(R/a)$. Two derivatives in $E$, and $\sum q^2=c_H$, give the stated stiffness rate. This credits the full one-loop calculation to its sources.

On each end face use one spatial block per link direction. In a spatial colour frame prescribe the group mean $B_i$ by

$$
  \sum_x \log(B_i^{-1/2} U_i(x) B_i^{-1/2})=0 .
$$

Evaluate the mean on the framed spatial representative specified below. Its derivative in the mean at identity is $-n^m$ times the identity. The coupled frame and mean equations split at the flat field. The mean reads the constant mode. The frame equation on the other modes has derivative $\nabla^*\nabla$, which is invertible there. The inverse function theorem gives the joint local chart once a constant colour frame is chosen. The mean equation is equivalently the zero sum of left logs, conjugated by $B_i^{1/2}$. The account's own plain average has an additional contour-gradient term (outline 8465–8496, CF4–6).

On every slice put $B_s(t)=\exp(\epsilon b_tH)$ for one spatial direction $s$ and $B_i=1$ otherwise. Let $D=b_{t+1}-b_t=1/n^2$. Design I uses $b_t=tD$. Design II uses $b_t=(t-n/2)D$. The first moves one face. The second makes equal and opposite changes on the two faces. Each temporal $s$ plaquette has the same Cartan angle $\epsilon D$. Thus the linear variations cancel on interior links by telescoping. At either end the force is spatially constant and pairs to zero with every zero-mean variation. The spatial plaquettes are flat. This gives a critical background and its classical normalization

$$
 N=n^m\sum_{t=0}^{n-1}D^2=n^{m+1}D^2 .
$$

Indeed the second derivative of $1-\operatorname{ReTr}_\rho\exp(\epsilon DH)/\dim\rho$ is $D^2\|H\|^2$ at zero. The lower-face $s$ holonomy stays at the identity for I. For II it becomes $\exp(-n^2\epsilon D H/2)$. A periodic gauge transformation only conjugates that holonomy. Thus the boundary motions are distinct and have equal curl energy. At $\epsilon=0$ the quadratic form below is positive after gauge and zero-mode fixing. At each fixed $n$ it remains positive in a neighbourhood.

Use the Gaussian coefficient at fixed $n$ first. Scale link fluctuations by $\beta^{-1/2}$ in the Wilson action and keep the quadratic action at the critical point. Then take $n\to\infty$. Set spatial plaquette weights on the time ends to $1/2$, with all other weights one. Integrate nonconstant boundary modes and pin the means. For this saddle take the temporal spatial-zero sector out of the Gaussian inverse. This fixes its flat directions, including the choice of temporal holonomy if the ends are framed. All temporal test legs have $k\ne0$. Homogeneity decouples them from $k=0$. The spatially constant tangential mode has Dirichlet ends. The test on the line mean includes it.

### The two lifts

Write the temporal link as $V_x=\exp(z_t(x)/\sqrt\beta)$. Write the spatial link as $B_i^{1/2}\exp(u_i/\sqrt\beta)B_i^{1/2}$. Use $r=0$ for I and $r=1$ for II. Gauge variations vanish at fixed vertices on a pinned cell. On the periodic spatial slices at nonzero momentum use the orthogonal complement of the spatial gauge gradients at $B^r$. More explicitly, the gradient on direction $i$ is

$$
 D_{r b,i}\xi(x)=
 e^{r\epsilon b_{i,t}J/2}\xi(x+i)-e^{-r\epsilon b_{i,t}J/2}\xi(x),\qquad
 b_{i,t}=b_t\,\mathbf1_{i=s}.
$$

This is minus the tangent of $g_x B_i^r g_{x+i}^{-1}$ in the symmetric link coordinates. For $r=0$ it gives the reference Coulomb frame. For $r=1$ the frame follows the background. Identify the flat transverse space isometrically with the moving one, with purely longitudinal first derivative. For instance, restrict the moving orthogonal projector to the old space and take its polar isometry. Differentiation of $P^2=P$ gives $PP'P=0$, so the polar correction has zero first derivative at zero. At each nonzero momentum the flat scalar normal matrix is $4\sum_i\sin^2(k_i/2)>0$. Invertibility persists near zero at fixed $n$. This justifies the local slice by the inverse function theorem. Simultaneous changes of the reference frames transport all link and colour entries. The construction only needs a local representative on the gauge orbits. In the Gaussian integral the orbit determinant, the chart Jacobian at the saddle and the isometry Jacobian are deterministic functions of the background. Their first derivatives drop out of a centred score.

Use one further frame convention in both lifts. In the old transverse space, let $h$ be the mean of $u_s$ along each $s$ line, in a common background frame. On the periodic flat slab this picks the $s$ component with $k_s=0$. This component is transverse, since the $s$ component of the gradient vanishes there. Rotate $h(t)$ by $\exp(\epsilon b_tJ/2)$ before applying the polar isometry. Leave its orthogonal complement in the reference frame. This rule implements a left rotation of a link that spans the line. Indeed $B^{1/2}\exp(\operatorname{Ad}_{B^{1/2}}h)B^{1/2}=B\exp(h)$. The same rule acts on the one-link lines of EMB. The line term will have no bulk logarithm in four dimensions.

## The current and its test

**PROVED, mixed vertex.** Use $X=\partial_\epsilon S_{\rm Gauss}$ in the pulled-back integral. An overall sign of the score has no effect on the squared bound. Write $u^+=u_s(t+1,x)$, $u^-=u_s(t,x)$, $\bar u=(u^++u^-)/2$, $\Delta u=u^+-u^-$, $\bar z=(z_t(x)+z_t(x+s))/2$, and $\bar b=(b_{t+1}+b_t)/2$. All unmarked site sums below include $x$. The part of $X$ with one temporal and one spatial leg is

$$
 X_{\rm mix}=\sum_{t,x}\big[(1+r)D\,\langle J\bar z,\bar u\rangle+
                           (r-1)\bar b\,\langle J\bar z,\Delta u\rangle\big]. \tag{1}
$$

Here is the link calculation. Differentiate the temporal plaquette
$V_x U^+ V_{x+s}^{-1}(U^-)^{-1}$ in the two temporal links. The insertions pair $z_x$ with the skew part of $U^+(U^-)^{-1}$ and $-z_{x+s}$ with that of $(U^-)^{-1}U^+$. At first order in $u$ both skew parts contain $\Delta u$. At mixed order in $\epsilon,u$ they have opposite terms

$$
 \tfrac{\epsilon}{2}J(b_t u^+-b_{t+1}u^-).
$$

To see this, expand each symmetric spatial link. Its own mixed term is an anticommutator of two skew matrices. Its real trace against $z$ vanishes. The two cross products in the first word are $-b_{t+1}Hu^-$ and $-b_t u^+ H$. Taking skew parts gives the displayed formula. Thus the explicit background derivative contributes $D\langle J\bar z,\bar u\rangle-\bar b\langle J\bar z,\Delta u\rangle$. There is also the zeroth-order kinetic pairing $\sum_i\langle z_x-z_{x+i},\Delta u_i\rangle$. On the moving slice, orthogonality to $D_{rb}z$ gives its derivative as $r(D\langle J\bar z,\bar u\rangle+\bar b\langle J\bar z,\Delta u\rangle)$. This proves (1), including the sign of the frame term. Spatial plaquettes have no temporal leg.

Define $I=\{n/4,\ldots,3n/4-1\}$. Use the bracket test

$$
 Y_0=\sum_{t\in I,x}D\langle J\bar z,\bar u\rangle,\qquad
 Y_h=\tfrac12\sum_{t,x}D\langle J h(t,x),h(t+1,x)\rangle,\qquad
 Y=(1+r)Y_0+Y_h. \tag{2}
$$

The first bracket is $\langle H,[\bar z,\bar u]\rangle$. It is the flat cross-link commutator from the ordered plaquette in Proposition W of row 1011. The second uses the same bracket on two consecutive links of the line mean. This specifies one scalar test per move. Both use the same middle half for $Y_0$ and the whole interval for $Y_h$.

At zero background the temporal variables are independent of the spatial transverse variables. Odd centred Gaussian moments vanish. Therefore $Y_0$ pairs only with (1) and is orthogonal to $Y_h$. To compute the part of $X$ that pairs with $Y_h$, set every fluctuation except $h$ to zero. Wick pairing with centred $Y_h$ kills every term with an independent leg outside this subspace. The longitudinal derivative of the polar isometry contributes zero here. The kinetic dot product pairs longitudinal with transverse, and the spatial curl of a gradient vanishes. In the symmetric chart the remaining plaquettes that vary contain just two $s$ links. Their real trace is unchanged on replacing both links by their inverses. This is the simultaneous sign change of $\epsilon$ and $h$. Hence there is no $\epsilon h^2$ term. Differentiating the extra rotation of $h$ in its free action gives precisely $Y_h$ in (2). In particular $\operatorname{Cov}(X,Y_h)=\operatorname{Var}Y_h$.

## The logarithm and the comparisons

**PROVED, Gaussian slab.** At $k_i=2\pi j_i/n$ write $\hat k_i=2\sin(k_i/2)$, $\lambda=\sum_i\hat k_i^2$ and $P_{ij}=\delta_{ij}-\hat k_i\hat k_j/\lambda$. Use bond midpoint Fourier phases. Expanding the flat action gives

$$
 \tfrac12\sum_{t,x,i}|\Delta u_i-\nabla_i z|^2+
 \tfrac12\sum_{t,x,i<j}w_t|\nabla_i u_j-\nabla_j u_i|^2 .
$$

The cross term vanishes by the transverse constraint. The squared spatial curl on this constraint is $\lambda|u|^2$, by expanding the squares. Thus at $k\ne0$, $z$ has covariance $\delta_{tt'}/\lambda$, and $u_i$ has covariance $P_{ij}G_k(t,t')$. Here $G_k$ inverts the interval form $\sum|\Delta v|^2+\lambda\sum w_t|v_t|^2$. The factor for $\bar z$ at an $s$-bond midpoint is $\cos(k_s/2)$. Contracting independent colour components gives $\sum_{a,b}J_{ab}^2=c_H$. In particular, with $V_0=\operatorname{Var}Y_0$,

$$
 \frac{V_0}{N}=\frac{c_H}{n}\sum_{t\in I}\frac{1}{n^m}\sum_{k\ne0}
 \frac{\cos^2(k_s/2)P_{ss}}{\lambda}
 A_t(k),\qquad
 A_t(k)=\frac{G_k(t,t)+2G_k(t,t+1)+G_k(t+1,t+1)}4. \tag{3}
$$

The part of $\operatorname{Cov}(X,Y_0)/N$ beyond $(1+r)V_0/N$ is given by the same sum with $A_t$ replaced by

$$
 (r-1)\frac{\bar b}{2D}\,[G_k(t+1,t+1)-G_k(t,t)]. \tag{4}
$$

This difference is essential for a fixed frame. Setting it to zero on a finite slab would give an incorrect finite-size answer.

Here are bounds that keep the coefficient in (3) exact. Define $\gamma>0$ by $2\cosh\gamma=2+\lambda$. Substitution in the second difference gives the full-line inverse $g(j)=e^{-\gamma|j|}/(2\sinh\gamma)$, including its unit source at zero. Reflect $g$ evenly at both endpoints and sum its images with period $2n$. The result inverts the interval form. At an endpoint the normal equation is half the even extension of the interior equation, exactly the endpoint weight above. For Dirichlet pins the reflected images take the opposite sign. For $k\ne0$, $\gamma\asymp|\hat k|$ on the Brillouin zone and $n\gamma$ is bounded below. These inequalities follow from $2\sinh(\gamma/2)=|\hat k|$ and the sine bound on $[-\pi/2,\pi/2]$.

On the middle half, $A_t=(g(0)+g(1))/2+O(e^{-c n|\hat k|}/|\hat k|)$. The difference of diagonal entries in (4) is $O(e^{-c n|\hat k|})$. In the diagonal difference the translated images cancel, and differencing a reflected exponential supplies the factor $O(\gamma)$. The remaining geometric series has bounded ratio away from one. Since $|\bar b/D|\le n$, these image and difference errors in the normalized sums are $O(n^{3-m})$. Indeed substitution of $k=2\pi j/n$ bounds each by $C n^{3-m}\sum_{j\ne0} e^{-c'|j|}(|j|^{-3}+|j|^{-2})$. Grouping $j$ in integer shells proves convergence. In particular (4) costs $O(1)$ in four dimensions.

At small $k$, $(g(0)+g(1))/2=(1+e^{-\gamma})/(4\sinh\gamma)=1/(2|k|)+O(1)$. The bulk summand in (3) is therefore

$$
 \frac{1-k_s^2/|k|^2}{2|k|^3}+O(|k|^{-2}).
$$

For $m=3$ the normalized error is bounded, by counting unit cubes in annuli. On a ball the lattice is invariant under coordinate permutations. Thus $k_s^2/|k|^2$ averages to $1/m$ in the radial sum. For $m=3$ that sum, with measure $(2\pi)^{-3}d^3k$, gives $4\pi/(2\pi)^3$ times $\log n$. To check the replacement, compare each unit cube centred at $j$ with the value at $j$. Outside $|j|<2$, the error for $|j|^{-3}$ is at most $C|j|^{-5}$ by Taylor's formula and the zero first moment. The sum of errors is bounded. The partial cubes at the outer sphere contribute a bounded amount. The radial integral is $\int dr/r$. Multiplication by the time fraction $1/2$, the midpoint propagator factor $1/2$, and the transverse fraction $2/3$ gives

$$
 V_0/N=\frac{c_H}{12\pi^2}\log n+O(1) \qquad(d=4). \tag{5}
$$

There is a separate check of the bulk factor in (5). In three spatial dimensions the temporal Coulomb kernel at equal time, with the time delta stripped off, is $1/(4\pi |x|)$ by its unit flux. The equal-time transverse kernel has Fourier transform $P_{ij}(k)/(2|k|)$. The scalar part transforms back to $1/(4\pi^2|x|^2)$. In polar coordinates the integral with regulator $e^{-\eta |k|}$ gives $1/[4\pi^2(|x|^2+\eta^2)]$. For the longitudinal subtraction, an inverse negative Laplacian of the scalar part is $-\log|x|/(4\pi^2)$, by radial differentiation. Its flux tends to zero at the origin, so there is no point source. Taking $\delta_{ij}$ times the scalar part plus the two derivatives of this inverse gives $x_i x_j/(2\pi^2|x|^4)$ off the origin. Integrating the product of the two kernels over an annulus gives $(1/(6\pi^2))\log n$ for one spatial component. Here $\int_{S^2}\omega_s^2=4\pi/3$ by symmetry. The middle half gives the factor in (5). The discrete estimate above controls the ends and the cutoff.

For the line mean write $V_h=\operatorname{Var}Y_h$. Under the free Gaussian integral the change $h(t)\mapsto e^{\epsilon b_tJ/2} h(t)$ preserves volume and all zero pins. Its free energy is constant. Differentiation twice gives the variance as the expected second derivative of its action. A temporal bond contributes $(D^2/4)\langle J h(t),J h(t+1)\rangle$. The spatial bonds have zero angle difference. Thus $V_h/N=(c_H/(4n^{m+1}))\sum_{t=0}^{n-1}\sum_{k_s=0}G_k(t,t+1)$. The reflected Green formula bounds each nonzero-mode entry by $C/|\hat k|$ even at a free end. For the spatially constant mode the Dirichlet inverse is $\min(t,t')[n-\max(t,t')]/n$, as its second difference verifies. Consequently

$$
 0\le V_h/N\le Cc_H n^{-m}\left(n+
             \sum_{k_s=0,\ k\ne0}|\hat k|^{-1}\right)=O(n^{-1})\quad(m\ge3).
$$

The count uses $m-1\ge2$ on that plane. This estimate also identifies the change in the count when the plane is an entire thin sheet.

Put $\alpha=1+r$. Then $\operatorname{Var}Y=\alpha^2 V_0+V_h$. Let $C_n$ be $N$ times the sum (4) at $r=0$, including the prefactor and momentum weight from (3). Applying Cauchy–Schwarz at finite $n$ gives

$$
 B_{\rm CS}^{\rm I}=\frac{(V_0+V_h+C_n)^2}{V_0+V_h},\qquad
 B_{\rm CS}^{\rm II}=4V_0+V_h .
$$

In II the difference term vanishes exactly. The temporal covariance is diagonal in time, so the untested time links do not enter the overlap. For a nonabelian simple group $c_H>0$, and (5) permits division for large $n$. In I the bound on $C_n$ preserves the leading logarithm. The table gives the coefficients of these two lower bounds.

| Dressed move | Coefficient of $\log n$ in $B_{\rm CS}/N$ | $SU(2)$ in card units | Fraction of $g_1$ | Greater than $1/2$? | Greater than $2/3$? |
|---|---:|---:|---:|---|---|
| I. Upper face, reference Coulomb frame | $c_H/(12\pi^2)$ | $2/(3\pi^2)$ | $2/11$ | No | No |
| II. Opposite faces, moving Coulomb frame | $c_H/(3\pi^2)$ | $8/(3\pi^2)$ | $8/11$ | Yes | Yes |

The numerical factors here are rational. In common units $c_H/(24\pi^2)$ the three coefficients are $2,8,11$. Thus $2\cdot 2<11$, $3\cdot2<2\cdot11$, $2\cdot8>11$ and $3\cdot8>2\cdot11$. This is a hand comparison.

## Controls

**PROVED, abelian control.** For $U(1)$, $J=0$. Both terms of (2) vanish identically. Define their lower bound as zero without taking a $0/0$ ratio. The abelian Gaussian Hessian is independent of the Cartan background in the continuum quadratic action. In the Wilson Hessian the first derivative of the cosine weight at zero also vanishes. Thus the zero signal agrees with the current at this order.

**PROVED, five-dimensional control.** Now $m=4$. The bulk integral near zero in (3) is proportional to $\int r^3 dr/r^3=\int dr$. For $c_H>0$ the lattice result is a finite, positive constant times $N$, with an $O(N/n)$ correction. The second derivatives of the bulk summand are bounded by $C|k|^{-5}$ near zero. This follows from $g(0)=1/(|\hat k|\sqrt{4+|\hat k|^2})$ and $e^{-\gamma}=(\sqrt{4+|\hat k|^2}-|\hat k|)^2/4$. The central grid cells cost $O(1/n)$. The midpoint errors elsewhere are bounded by $C n^{-2}\int_{1/n}^1 r^{-2}dr=O(1/n)$. Away from zero the summand is smooth and periodic. Positivity on an open set gives the positive limit. Equations (3), (4) and the line bound transfer this to $B_{\rm CS}/N$. In five dimensions the chosen $D$ gives $N=n$. Thus the unnormalized bound is linear in $n$ up to a bounded remainder. There is no logarithmic term.

**PROVED, thin-box control at Gaussian order.** Use row 1011's box $\{0,1,2\}\times\{0,1\}\times Q(n)$. Let $s$ be the one-link direction and $t$ one of the two long coordinates. Use the flat lower face and zero $(0,s)$ strengths of EMB. Act on the middle sheet. Hold the spectator pins fixed, so fully prescribed plaquettes outside the sheet add no curl energy to the move. EMB identifies the remaining bond weights with the two-dimensional ones, including half weights on tangent boundary bonds. Each free link is a single $q_y$ in direction $s$. Every temporal link is pinned. There are no interior gauge sites. Thus $Y_0=0$, the two slice projectors are the identity on free links, and the line mean is the link itself. Both lifts act as $q_y\mapsto e^{\epsilon b(y)H}q_y$. This is exactly the O(4) left move, including in the presence of the fixed right twists allowed by EMB. An additive constant in $b$ makes no change in its bond differences. This reduction uses the surviving links. Continuing the four-dimensional angular factor down to two dimensions would miss it.

In fact the physical score restricts exactly for arbitrary admitted right twists. With $g_e=q_y U_e q_x^{-1}$ it is $\sum_e \beta_e w_e(b_y-b_x)\langle H,\operatorname{Im}g_e\rangle$. This follows by moving the two left rotations together under the real trace.

For the rate expand the homogeneous aligned sheet at its flat saddle. Rescale the affine profile to $b(t)=t/n$ so its weighted Dirichlet energy is one. All ratios are homogeneous in the move. The linear score sums to zero, since $b$ is harmonic and the spin fluctuations vanish at the square's boundary. Write $q_y=\exp(Z_y/\sqrt\beta)$ at unit Wilson metric. For $U_e=1$, $\operatorname{Im}g_e=(Z_y-Z_x)/\sqrt\beta+[Z_x,Z_y]/(2\beta)+O(\beta^{-3/2})$. Thus the quadratic score on the sheet is $Y_h$ of (2) with $D=1/n$. The scalar test equals the Gaussian current and attains its variance on this sheet.

For completeness the finite square gives the coefficient without a boundary approximation. Let $G$ invert its scalar Dirichlet lattice Laplacian. The rotation identity used for $V_h$ gives $V_h=(c_H/4n^2)\sum_x G(x,x+e_t)$, summing the interior temporal bonds. Dirichlet edges with a pinned endpoint contribute zero. The sine vectors $\sin(\pi it/n)\sin(\pi jz/n)$ vanish at the boundary. Substitution gives eigenvalues $\lambda_{ij}=4\sin^2(\pi i/(2n))+4\sin^2(\pi j/(2n))$ for $1\le i,j<n$. These vectors form a basis by the finite sine orthogonality relation, obtained by summing two geometric series for the product of sines. The temporal nearest-neighbour adjacency has eigenvalue $2\cos(\pi i/n)$. Half the trace of its product with $G$ gives

$$
 \frac{V_h}{N}=\frac{c_H}{4n^2}\sum_{i,j=1}^{n-1}
        \frac{\cos(\pi i/n)}{\lambda_{ij}}
       =\frac{c_H}{8\pi}\log n+O(1).
$$

Indeed near zero the summand including $n^{-2}$ differs from $1/(\pi^2(i^2+j^2))$ by $O(n^{-2})$. Outside a fixed small quadrant it has bounded total. Comparison with unit squares gives $(\pi/2)\log n$ for the positive-quadrant reciprocal-square sum, with bounded error as above. With $c_H=8$ this is $1/\pi$ per unit log length. It agrees with the O(4) gain read in row 1009, equations (3.50)–(3.51). That row's $1/(4\pi)$ for O(3) is half the O(3) one-loop rate. The embedded $SU(2)$ sheet is $S^3$, so O(4) is the applicable control. The uniform pinned-class result in row 1009 uses its augmented conditional current. A positive lower bound for the raw score on that entire class would fail already with all active $\beta_e=0$, by the exact score above.

## What passes the screen

**ARGUED, interpretation for form A.** Keep design II for a test on conditioned blocks. Its chosen current lower bound clears $(2/3)g_1$. Design I misses even $g_1/2$ with its specified test. This failure gives no upper bound after optimization over other test currents. The $SU(2)$ cutoffs are $22/(9\pi^2)$ and $11/(6\pi^2)$, respectively.

There are two distinct quantities in the stiffness identity. The Hessian of the negative log integral is the mean direct second derivative minus the current variance, with the density Jacobian included in the action. Only their difference is invariant under an interior change of variables. Row 1244 makes this point in a Gaussian model. Here the distinction can be seen in (1): for $r=1$ the mixed term is linear in $z$ at fixed $u$. Completing the square in a term $\lambda |z|^2/2+\epsilon\langle z,T u\rangle$ removes its first derivative from the marginal score and adds $-\epsilon^2|Tu|^2/(2\lambda)$ to the marginal action. At zero, $\mathbb E(Y_0\mid u)=0$. One must keep track of which temporal links survive conditioning on cell boundaries.

The coefficient also detects the choice of lift and test support. The same proof with an interior window of time fraction $w$ gives the raw fraction $4w(1+r)^2/11$. For example, $w=3/4$, $r=1$ gives $12/11$. This explains the scope of row 2044's one-loop ceiling. The full running coupling measures the net response. A projected score variance can exceed that response. The rankings above use the registered $w=1/2$ only.

**GUESSED, remaining physical step.** On the calibrated trajectory a dressed class might retain enough of design II's signal after conditioning. A proof of P4 would have to bound the direct term, the conditional variance and the frame and boundary costs on that same class. With this particular coefficient the available margin is $(2/33)g_1$ per unit log length. The Gaussian slab supplies no such band estimate, no closure under tiling and no exit into a gap criterion.

## Exact checks and replay

The hand derivation supplies the analytic statements and all rate comparisons. The finite checks use integers and rationals only. In `ym4d-engine-screen/verify.py` the ordered quaternion word gives all 216 mixed basis coefficients. Rational inversion of a nine-node interval recovers (3) and (4) at $\lambda=2$. The reference-frame correction in that example is $-23/21728$ at unit colour factor. A direct Wick trace and an independent rotation identity give the same sheet variances at sides 3, 4 and 5. These are finite checks of the formulas. The logarithmic coefficient comes from the proved shell estimate.

`ym4d-engine-screen/Screen.lean` imports only `Init`. It encodes the face word, the $SU(2)$ charge, the tridiagonal inverse certificate, the four-interior-site Wick trace and the strict fractions. The intended trusted base is the Lean 4.36.0 kernel and its imported `Init` environment. The file uses kernel reduction and requests the axiom lists. Python, floating point and a compiled decision procedure have no role in a kernel proof.

Run `sh ym4d-engine-screen/replay.sh` from the lane. The script pins the required version, one Lean job and one BLAS thread. The local Python checks passed. The wrapper then exited 1 because this laptop supplied no Lean executable. `ym4d-engine-screen/replay.txt` records the complete run. The timed replay took 0.08 seconds. **Formal replay is open** pending the lead's 4.36.0 run and inspection of its axiom output. No computed proposition is counted as kernel-checked here. No independent reader has checked the full derivation.

## Summary

One electric plaquette distinguishes the two lifts. Following the moving Coulomb frame doubles its mixed bracket coefficient and quadruples the projected variance. For the middle-half test the fractions of $g_1$ are $2/11$ and $8/11$. Both yield zero in four-dimensional $U(1)$, a finite bulk coefficient without a logarithm in five dimensions, and the full $1/\pi$ Gaussian gain on the aligned $SU(2)$ sheet. This is a research screen. P4 and the mass gap remain open.

RESULT: Row 2060, Gaussian P-b. Design I fails both cutoffs at 2/11. Design II passes both at 8/11, with margin 2/33 above form A. The three controls pass at the stated scope. Exact Python checks passed. Lean replay is pending. No status granted.
