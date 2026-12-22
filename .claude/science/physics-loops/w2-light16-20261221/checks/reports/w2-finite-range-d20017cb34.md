# Independent check of the finite-range argument

This review takes Theorems A–C and Lemmas 1–7 of `w2h.md` as premises. It checks their use in `w2-finite-range.md` against the contract in `GOAL.md`.

**Bottom line.** Lemma 8 is right. The induction can use a loss exponent $P$ independent of $R$. D(1) and D(3) survive with the clarifications and repairs below. **D(2) is wrong as written.** The form comparison survives, but a change of basis small in every rapid norm conflicts with the first energy moment of a finite-range Hamiltonian. Keeping a fixed finite number of spatial moments gives the comparison and field control actually needed. The final table separates the claims and the steps of their proofs.

## Sources and conventions

Source identifiers are SHA-256 prefixes. This directory has no Git metadata.

| File | SHA-256 prefix |
|---|---|
| `w2-finite-range.md` | `cdf8c46d3d8d585d` |
| `w2h.md` | `da6c0ba3b3defaf5` |
| `GOAL.md` | `b771ada10e811c8c` |
| `paper.txt` | `fd1a4d109f2f6857` |

Line numbers without a filename refer to `w2-finite-range.md`. I use the coarse three-dimensional ball norm of `w2h.md` 167–171. Bounds are for an exhibited decomposition and are uniform in the torus size. A **rapid** family has all its moments bounded uniformly in volume. Having any preassigned finite list of moments is a different assertion. Throughout, a unique zero vector means a one-dimensional kernel. A gap or a comparison of excitation energies refers to energies relative to the appropriate vacuum.

The review is analytic. I checked the supplied texts locally, using the relevant parts of Craig S2A, S2F and especially S6B for comparison. I did not recheck the premises of A–C, reproduce the P16 table, run a numerical scan or use Lean. The four source hashes were unchanged at the end. The open obligations are listed in Section 5.

## 1. Propagation and the filter

### Lemma 8 (19–28) — right

Here time denotes duration, and the time-dependent norms on the right are suprema. I obtained the bound by summing an influence matrix on sites. One may skew-symmetrize each generator term. For its ball $Z$ put
$$
 M_{uv}(t)=2\sum_{Z\ni u,v}\|G_Z(t)\|.
$$
Take $g=\sup_t\|G_t\|_6$. A row-sum proof using only $g$ would be borderline. Centers at distance $d$ from a fixed site can each put their entire budget into their one ball of radius $d$, of norm $(1+d)^{-6}$. With a growing finite cutoff this gives a logarithmic row sum. The site sum in Craig uses a higher input order (paper.txt 14931–14964).

Instead the $\ell^2$ operator norm is at most $Cg$. With $\mathcal M$ the centered ball maximal function,
$$
 |\langle v,Mv\rangle|\le 2\sum_{z,d}\|G_{z,d}\|\,|B_d(z)|^2(\mathcal M|v|(z))^2
 \le Cg\|v\|_2^2 .
$$
The usual maximal inequality is uniform here. A disjoint greedy subfamily of balls with average above a threshold has triples covering the level set, giving weak $(1,1)$ by uniform doubling. Apply this to the part of the function above half the threshold and integrate the level-set bound to get strong $(2,2)$. Alternatively use order 7 for a direct row-sum proof since $\sum_z(1+d(z,u))^{-4}$ is uniformly bounded. Both routes fit the stated $p$.

For completeness the path bound follows by the commutator integral inequality. Starting from a support $X$, evolve away terms acting within the current support by unitary conjugation. The source for a commutator with a remote operator is bounded by the sum over overlapping $Z$ of $2\|G_Z\|$ times the commutator bound starting from $Z$. Iterating picks a site in each overlap and is dominated by time-ordered matrix products of $M$, with the initial factor $2\|B_X\|$ times the remote norm. Evenness allows this disjoint-support argument in the CAR algebra. There is no Hilbert-space dimension factor.

Truncate at $h=\lfloor r^{1/4}\rfloor$. A path from radius $r/4$ to an omitted short ball touching the boundary needs at least $r/(4h)$ propagating steps for $r\ge32$. Weight each step by $e^2$. The exponential series is bounded by $\exp(C\tau g - r/(2h))$. The input volume and the sum over omitted boundary terms together cost at most $C(1+r)^6 g\|B\|_0$ before the Duhamel time integral. Long terms touching the ball have total norm at most $C(1+r)^3(1+h)^{3-p}\sup_t\|G_t\|_p$, by splitting centers at distance $2r$ and summing the tail in the exterior. The omitted input costs $C_p (1+r)^{-p}\|B\|_p$.

Below $r\lesssim 1+(\tau g)^{4/3}$ bound the approximation errors by $2\|B\|_0$. Above this radius the short contribution has an $\exp(-r^{3/4}/4)$ factor. The weighted long tail is summable when $k+3+(3-p)/4<-1$. Differencing adjacent ball approximations and including the first term gives the claimed polynomial with, for example, $p=4k+30$ for integer orders. All counts only decrease on small tori. This proves the lemma independently of the borderline estimate.

### Filtered operator (34–40)

Write $u\in S^9$ for the reference, reserving $s(\ell)$ for the kinetic matrix. In this paragraph $L$ denotes the low one-body space. The nonscalar generator has zero rows and columns on $L$, by the constant low extension in `w2h.md` 191–197. Thus sandwiching it by $f\oplus1$ leaves it unchanged. Register compression preserves that assertion, and a scalar in fermion space stays independent of the low CAR algebra after compression. Also $fm=m$. The term with $1-f^2$ acts only on $L$, even at the cutoff where it vanishes. It commutes with the entire evolution. These are **right**.

**The equality (37) is wrong with the given normalization.** Let $E_{\mathrm{var}}(n)=\min q(H_{u,\mathrm{var}})$, independent of $u$ by symmetry. Undo the split inside each conjugation. The operator on the right of (37) is
$$
 q(H_{\rm low})+\int W_{u,Q}\big[q(H_{u,\rm var})+\textstyle\sum Q_j\big]W_{u,Q}^*\,du
 = H_Q+E_{\rm var}(n)\mathbf1 .
$$
See `w2h.md` 131–133, 182–185 and 232. The var lift is traceless and nonzero, so its minimum is strictly negative on every torus. Restore $-E_{\rm var}\mathbf1$ to the right of (37), or work consistently modulo constants, always centering each Hamiltonian by its **own** bottom in inequalities. The shift has bounded energy density. It does not spoil locality or the gap.

**“For any such $\phi$” (39) is wrong.** Real and even suffice for the algebra and symmetries. Rapidity needs more regularity. Choose a smooth even bump $\zeta$ supported in $|\ell|<1/4$, one near zero, and $\phi(\ell)=f(\ell)+\zeta(\ell)(1+|\ell_1|)$. This is a bounded continuous real even multiplier. It does not change the generator or mixing relative to $f$. Therefore $I[\phi]-I[f]$ is exactly the low quadratic with symbol $-\zeta^2(1+|\ell_1|)^2s(\ell)$. This has a cusp on $\ell_1=0$ at small nonzero $\ell_2$. A rapid quadratic must have rapidly decreasing matrix elements. Extract them by anticommuting a field at one endpoint with the commutator at the other. Only balls covering both contribute. Uniform bounds on the antiperiodic grids would pass to the ordinary Fourier coefficients by Riemann sums, forcing a smooth symbol. This counterexample works for every $Q$.

**Repair and domain of the estimates.** Use smooth periodic multipliers with the needed weighted $\ell^1$ kernel moments. Bounded sets for convergence in all orders mean bounded in each such moment. Supremum bounds on symbols alone do not do this. A filtered field at a core site is a sum of translates with those coefficients. Expanding only for estimates, attachment of two such legs is bounded at each moment by products of kernel moments and core interaction moments. Keeping a zero of $\phi$ removes that CAR mode from the entire even algebra generated by the filtered inputs, including the exponential. The reference average commutes with Spin(10) by a change of variables, and the filters preserve coarse translations. On the repaired domain the Lipschitz bound (40) follows by differentiating on the line segment of multipliers. In addition to the differentiated input one gets a time integral of a commutator of evolved interactions. A commutator costs only finitely many more moments by counting overlapping balls, and Lemma 8 controls the two evolutions. Compression on a product of registers contracts each local norm, with no factor depending on $Q$.

### Truncation (42–43, 63, 80) — separate the locality and the zero-mode claims

For a fixed polynomial the **finite range is right**. The core dependence on the rotors must be truncated too. A product projection on the registers restricts a supported operator to the same support, including after exponentiation on those registers. For degree bounded by $d$ the support radius is at most $C(1+D^2+D+d)$ in coarse units, also if balls wrap. Pair both endpoints and their adjoints when cutting kernels, preserve the Nambu symmetry, choose centers covariantly, and average the omitted rotor variables with product invariant measure. These choices give bounded even terms, the stated group symmetry and coarse translation invariance. Use the torus distance and antiperiodic signs for fermions. The bounds do not assert that finite-volume coefficients obtained from projectors are numerically identical for all $n$.

**There is an important ambiguity in “inside” on line 42.** The protected-family use requires a restriction of the **unfiltered core labels**, independent of the multiplier. Here is a precise prescription. Index the compressed generator terms by the endpoints of the unfiltered kernel and the retained rotor neighborhood (scalar terms have just their local labels). Cut these data at $D$. For the evolution at $x$ select the cores in $B_{D^2}(x)$ and *then* attach the entire field
$$
 \ell_\phi(y)=\sum_z\widehat\phi(y-z)\ell(z)
$$
on each indicated leg. Do the same attachment for the input at $x$. The selection is fixed on changing $\phi$. This is an implementation of the truncation if “inside” refers to the kernels listed before filtering. Its evolution for a smooth nonpolynomial $\phi$ need not have finite spatial support, which causes no problem.

If “inside” means spatial restriction of the **filtered** generator, the inference of exact decoupling and the differentiation on 80 are **wrong as a prescription**. Cutting the field to the ball replaces its multiplier by a partial Fourier sum. For instance $1-\cos\ell_1$ has a zero at zero and retaining just the central coefficient gives 1. More directly, a nonzero bounded-radius partial sum of the protected multiplier cannot vanish on an open ball, or on all sufficiently fine grids there. The central coefficient is nonzero for large $r$ because the protected symbol tends to $f$ of positive mean. Alternatively retaining only whole terms with spatial support inside drops terms with infinite tails altogether and can change the selection discontinuously at a polynomial. Neither rule proves the asserted filtered dependence. I use the core prescription below. If exact containment is wanted at the polynomial endpoint, select whole terms using the support of the fixed $\phi_r$, take $D^2$ much larger than its degree plus $D$, and freeze those labels for the smooth interpolation. The text needs to specify a fixed restriction of this kind.

**Convergence is right on rapid bounded sets with that prescription.** Here is a uniform estimate underlying both 43 and the later differentiation. From the gapped extension in `w2h.md` 191–197, kernels, their simplex derivatives and local trace densities have arbitrary polynomial tails in distance and in dependence on remote data. Conditional averaging is contractive. These bounds persist after cutting at $D$ by telescoping the local averages at successive radii up to $D$. Summing over endpoints costs fixed powers of radius. Stronger moments absorb them. The resulting core errors tend to zero faster than any inverse power of $D$ at each fixed order. All of this is before the bounded register compression. Attaching full filters preserves the bounds uniformly on the indicated sets. Duhamel and Lemma 8 then control replacement of the full interaction by this cut interaction.

For the extra restriction at $x$, the retained and unrestricted evolutions both have the same uniform moment bounds. Omitted cores are centered far away (distance at least $D^2-O(D)$), with only tails reaching the input. For a direct estimate, decompose the evolved input around $x$ by Lemma 8's ball construction. In the Duhamel commutator with a term at $z$ the radii must sum to at least $d(x,z)$. For an output moment $k$ use the enclosing radius at most twice this sum when the balls meet, spend another $4$ powers to sum over $z$, and any desired extra powers for the tail. The same centered estimate before and after the insertion applies to the restricted evolution. This proves convergence in the interaction norms. A differentiated input or generator has one leg replaced by $\dot\phi$. The same argument with one insertion yields a bound $C_k\|\dot\phi\|_{h(k)}$ on bounded sets of sufficiently high moments, uniformly in $D,Q,n,u$. No factor counting all sites of $B_{D^2}$ is needed. Line 43 cannot be read as convergence in all moments on a mere sup-norm ball of multipliers.

**Counterexample to uniformity on a sup-norm ball.** Even with the core prescription take $\phi_N(p)=\eta(p)\cos(Np_1)$, with $\eta$ a smooth even bump supported inside $|p|<1/4$ and one near zero. These are bounded even in the unweighted Fourier $\ell^1$ norm. Test the difference by the expectation of $\{[c(p),\,\cdot\,],c^\dagger(p)\}$ in the normalized trace, where $c$ is the normalized $\ell$ plane wave. A bound at ball order 7 gives a uniform $C^1$ extension of this test, by counting both sites and one displacement as in the first energy-moment test below. For $I[\phi_N]$ the answer is exactly $-\phi_N^2\sigma\cdot p$ on the patch because all supplied $\ell$ legs there commute with the full generator and there is no mixing. For $I_D[\phi_N]$ the answer is $\phi_N^2$ times a matrix trigonometric polynomial of degree bounded in terms of $D,K$ alone. The two graded derivations each extract one full multiplier and an endpoint phase. The remaining operators may depend on $N$, but these endpoint labels lie in one fixed core neighborhood, also for exponentials by Duhamel. The coefficients are bounded at fixed $D$ by local norms, with the two plane-wave normalizations cancelling the center sum.

Fix any $D$ and take a large-volume subsequence for each $N$ so the finite coefficient lists converge. On the line $p=(t,0,0)$ inside the plateau, a Pauli component of the difference is $\cos^2(Nt)(P_N(t)+t)$ with bounded-degree periodic $P_N$. The line itself is absent from the antiperiodic grids. The identity follows in the limit by density of the full grids. A uniform derivative bound would force this difference to be $O(1/N)$ by the spacing of its zeros. At $t=j\pi/N$ this forces $P_N(t)$ to approximate $-t$ with error $O(1/N)$. Compactness of the bounded coefficient lists would give a periodic trigonometric polynomial equal to $-t$ on an open interval, impossible by analyticity. Thus uniform convergence in 43 is **wrong** if “bounded” means bounded symbols or just one zeroth moment.

### Polynomials and (1) (45–48) — right

Use ordinary Fourier truncation of the smooth periodic targets. In a neighborhood of the origin $z_i=\sin\ell_i$ are coordinates. The monomials $z^\alpha$, $|\alpha|<R$, span the jets through degree $R-1$ by triangularity. Subtract the jet error with this fixed finite basis and average over the cubic group with the scalar or vector action and the required parity. The jet being matched is already equivariant. This proves simultaneous convergence at every fixed derivative order for each fixed integer $R$. “Order $R$” here means at least $R$, as required by (1). Integrate the $R$th derivatives of the errors on the segment from zero to $\ell$ inside $|\ell|\le1/4$. Both target jets are exact on that whole ball. This gives (1), including order $R$ itself, with $e_r$ a constant times the $C^R$ error. There is no uniformity requirement as $R\to\infty$.

## 2. The initial frame and lowering the mass

### Starting scale (61–70)

At $\mu_0=1/8$ the cutoff multiplies errors supported where $f=0$ and $(1-f^2)S=\ell$, including the outer boundary. Thus the multiplier limits are **right**. The literal Hamiltonian limit in 69 is **wrong by the constant in (37)**. Up to that constant it is the indicated joined operator, in every fixed moment, uniformly in $n,Q$ with the core restriction above.

**The centered starting bound is right for this join**, with fixed $0<a\le1/8$ and a usual smooth cutoff. It requires more than the statement of C. A spectral gap alone would only compare with $1-|o\rangle\langle o|$ in a vacuum frame and would not give $cN$. Nor does C treat “any fixed symbol giving a gap”. Here is a way to use precisely its construction.

1. For the original $\kappa T_e$ join, the output of `w2h.md` 249–253 is a product comparison. After the fixed frame $T$, the corrected average kills $o$ and dominates $c'N$. The *unitary part* of Lemma 6 for the last perturbation gives a further rapid frame and a centered bound $(c'/2)N$. The correction radius in that proof is separate from the jet order $R$ here.
2. Interpolate the original $\kappa$ linearly to $a\mu_0\theta(\ell/\mu_0)$ on the low factor. In $|\ell|\le\mu_0/4$ both endpoints are positive constants, and outside it the kinetic energy is at least $\mu_0/4$ up to the low boundary. The change is zero in a neighborhood of that boundary. Negative projectors therefore have a smooth Kato rotation extendible by the identity on the rest. It is rapid at this fixed scale. In the rotated frame each centered quasiparticle energy is bounded below by a fixed positive multiple of the old one. The rest operator is unchanged and nonnegative after centering. This gives the desired product comparison for the new join without any general hypothesis on other gapped symbols.
3. Conjugate the small initial error by this frame. It tends to zero in each fixed moment by Lemma 8. One may normalize it as $\lambda d$ with $\lambda\to0$ and bounded moments for $d$ by a diagonal choice through the countable moment orders (or use just the orders needed by Lemma 6). Lemma 6 gives the claimed $U_0,b_0$ after subtracting the new ground energy. The frame bounds used at any fixed order and a positive lower bound for $b_0$ can be taken uniform for sufficiently large cutoffs.

**Uniformity needed from the proof of C.** In using its stronger intermediate conclusion one must address an extra quantifier at `w2h.md` 244–247. Strong convergence of compressions on a fixed ball for a *fixed* operator does not by itself give the supremum over $n$. The local kernels here allow a compactness argument.

* Work with local multiplication kernels before compression. Approximate the spectral projector of $H'_X$ and its first simplex derivatives by polynomials in $H'_X$ and insertions of $\partial H'_X$. The uniform gap and bounded spectral interval permit a common approximation. For example take a smooth compactly supported function equal to the spectral step on the allowed spectrum, truncate its Fourier integral with the first time moment, and approximate the bounded-time exponentials by Taylor sums. Duhamel bounds the derivative error in operator norm. Truncate the smooth hopping kernels first to a sufficiently large fixed range with the same error control. Products and the fixed-site trace giving the phase density preserve the approximation, with trace cost only the fiber dimension. This avoids using continuity in the orientation data at singular lists.
* On a fixed ball the approximants now use finitely many nearby interpolation data, with the same functions for every sufficiently large torus, up to a local choice of boundary signs. Conditional expectation over omitted variables preserves this approximation. There are finitely many smaller tori. For fixed reference $e$ this gives uniform local approximability of the restricted generators in the time-integrated operator norm, hence of their evolutions and inverses by Duhamel. The product-frame free rotations have the same property by periodizing smooth kernels. Restricted uncompressed evolutions act initially on a finite-dimensional fermion space times constant rotors. For each fixed local model $\Pi_Q\to1$ strongly on the ball gives strong convergence of the compressed evolution and its inverse there by the bounded Dyson expansion. Uniform approximation or a finite net makes this uniform over $n$ on that input space and on compact sets of output vectors. Embed the register spaces into the rotor space for this argument.
* For the second reference the compact group orbit in `w2h.md` 245–246 now works uniformly. Use covariant restrictions of the exact generator, whose commutator and curvature are independent of the auxiliary extension on low. Localize the other factors with the same ball estimates and use their uniform bounds. In the expression $\|A_{u,x}D_u^* W_{u,Q}^*W_{e,Q}D_e o\|$ the $Q$-dependent middle pair acts before $D_u^*$, so continuity of the geodesic choice at $-e$ is unnecessary. First choose the localization error, then the ball, then $Q$. At $Q=\infty$ Lemma 4 kills the full expression. This supplies the uniform local estimate needed to invoke the correction and averaging argument.
* A null set in joint data cannot simply be discarded at an arbitrary fixed reference. For the one-reference good sets use rotation invariance and transitivity to get zero exceptional probability in the other variables for every fixed reference. For two fixed linearly independent references the remaining random columns in Lemma 1 are independent of their span almost surely in the rank sense, since unused corners supply a continuous random direction. Equivalently use the equality of vacuum vectors for almost every pair, Fubini and simultaneous rotation to fix a first reference, then a common intermediate generic reference for any two fixed ones. This gives equality as $L^2$ vectors. Coincident references are harmless, and at antipodes one can also use the intermediate reference and choose any bounded-speed semicircle for $D_{-e}$. Bounds in the reference are uniform, and averages need only almost-everywhere identities. No configuration-wise common conull set for uncountably many reference choices, or norm convergence of $\Pi_Q$ on the full torus, is required.

### Step (i) (65, 74–78) — wrong for the full stated cutoff class, right with a size condition

For $x=|\ell|/\mu\in(1/4,1/2)$ the new mass is zero. Choose $a=1/8$ and a smooth radial $\theta$ satisfying 65 with a bump of height 10 at $x=3/8$. The ratio of centered single-excitation costs there is
$$
 \frac{x}{\sqrt{x^2+a^2\theta(x)^2}}<\tfrac12.
$$
This strict violation holds on an open annulus and thus at allowed antiperiodic momenta for large even $n$. Line 76 bounds the old mass by $a\mu$ without a bound on $|\theta|$. A nonzero amplitude is needed for the uniform joined gap. I use the intended positive choice. These choices are free in the existential construction, so this is easy to fix.

Take $0<a\le1/8$ and $0\le\theta\le1$, or impose $a\|\theta\|_\infty\le1/8$ for the comparison with $a>0$. For $x\le1/8$ both cutoffs equal 1 and the excitation ratio is at least $1/2$. Outside this region the old energy is at most $\sqrt{2}|\ell|$ and the new at least $|\ell|$. Along the path the core has mass at least $a\mu/2$ and the exterior has kinetic magnitude at least $\mu/8$. The Clifford anticommutation makes the absolute Nambu energy scalar on each fiber. Transport of its negative subspace thus compares the *centered* lifts by comparing the costs of all occupied quasiparticles, even with degeneracies. No factor $1/2$ comparison of negative uncentered ground energies is used.

The Kato generator is a smooth function of $\ell/\mu$ supported in $|\ell|\le\mu/2$. A smooth compact rescaled symbol of amplitude $A$ has coefficients bounded by $C_j A\mu^3(1+\mu|z|)^{-j}$ by integration by parts. Summing and periodizing with signs gives weighted kernel norm $C_k A\mu^{-k}$ for $j>k+3$, also when the patch misses the grid. One can center each quadratic at its first endpoint. Thus the added generator costs $C_k\mu^{-k}$. With the nonnegative rest unchanged, the new product bound is $b_\mu(\mu/2)N$ in the order of frames $YU_\mu$ claimed.

## 3. Lowering the protection (80–88)

### Multiplier, filter and power counting

With whole filtered legs the factor $|\ell|\le\mu/2$ is free throughout this interpolation. All differentiated inputs vanish there, including at equality. An evolved insertion stays in the complementary even algebra. Consequently the joined mass can be omitted in the **time evolution of the insertion**, even though it is essential for the gap argument.

Rescale $\ell=\mu v$ on the two cutoff supports. For each Taylor error $u_r=\phi_r$ or $u_r=\kappa_r-\ell$ there, every derivative in $v$ through order $R$ of $u_r(\mu v)$ is bounded by $C_R e_r\mu^R$. Higher derivatives have the extra factor $\mu^j$, $j>R$, and use smooth convergence in addition to (1). If desired enlarge $e_r\downarrow0$ by a diagonal majorant so each fixed higher derivative error is at most $C_{j,R} e_r$. For example require errors through order $m$ to be at most $1/m$ beyond successive thresholds, then take $1/m$ on the corresponding intervals and enlarge to cover (1). The Fourier estimate of step (i) gives $C_{k,R}e_r\mu^{R-k}$, stronger than the loss in 67. The mass symbol costs $C_k\mu'^{1-k}$. These symbol estimates and the finite-order reading of (2) are **right**.

Here is explicit bookkeeping for the crucial quantifier in $P$. Write $J_k=\|\cdot\|_k$, and take integer orders upward as needed. Choose $c$ at least the order required by Lemma 5 and at least 8. Put
$$
 p(k)=4k+30,\qquad j=p(c),\qquad d=p(j).
$$
Let $h\ge d$ be the finite order in the multiplier norm sufficient at **output order $d$** for $I_D$ and its first differential. It is fixed before specifying $R$. To see this, attaching the two legs before the evolution requires only the output moment by submultiplicativity of the distance weight. For two overlapping balls a commutator at order $k$ costs at most $k+4$ on both inputs. Keep the first center, split according to which radius is larger, and use either the volume of possible second centers or the summable tail $(1+\mathrm{distance})^{-4}$. The same bound holds for a single input centered at $x$. Conjugating such an input costs $p(k)$ by the ball proof of Lemma 8. One Duhamel insertion uses at most two conjugations and one commutator, with core restrictions fixed at $x$. Thus one may overestimate $h$ by iterating $k\mapsto p(k+4)$ three times from $d+4$. There is no dependence on jet order in this count.

Take $R\ge h+4$ for now. The unjoined interpolating Hamiltonian $H^0(t)$ has $J_d\le C_R$, since every filter input needed through order $h$ has a uniform bound. The annulus estimate gives $J_d(\dot H^0)\le C_R e_r\mu^{R-h}$. More generally, for a prescribed order above the available uniform bounds, the basic inputs have at worst $C_{m,R}\mu^{-m}$ growth in each order $m$, the differentiated one carries $e_r\mu^R$ in addition, and the same finite composition of polynomial estimates gives a loss depending only on the prescribed order. This explains the fixed-order assertion (2). It does not make the loss bounded as the order increases.

For an independent filter derivation choose an even real Schwartz function $\varphi$ of integral one with smooth Fourier transform supported in $(-1,1)$, and set $w'=\delta_0-\varphi$, $w(-\infty)=0$. With $\alpha_v$ evolution of the insertion, integration by parts gives
$$
 F=i\int w(\nu v)\alpha_v(\dot H^0)\,dv,\qquad
 Y=\dot H'+[H',F]=\int \nu\varphi(\nu v)\alpha_v(\dot H^0)\,dv .
$$
Thus $Y$ has no vacuum-to-excited entries above the threshold. The sign is for $\dot U=FU$. This is also the filter convention in paper.txt 4357–4388. Rescaling gives the moment factor $\nu^{-d-1}$ for $F$ and $\nu^{-d}$ for $Y$ when $\nu=b_0\mu/16$ (reduce $b_0$ if necessary). Using the unjoined evolution and Lemma 8,
$$
 J_j(F)+J_j(Y)\le C_R e_r\mu^{R-h-d-1}.
$$

In the whole preparation, include the current partial step. As soon as $R\ge h+d+1$, the new generator is bounded in $J_j$ by a constant independent of the previous frame and number of steps. Earlier mass rotations cost at most $C_j\mu^{-j}$ and duration is $O(1+|\log\mu|)$. Use **one** application of Lemma 8 to this concatenation. Bounding duration by $C/\mu$ gives
$$
 J_c(U^*YU)\le C_R e_r\mu^{R-P},\qquad
 P=h+d+1+j+j^2 .
$$
This is an overestimate, sufficient to prove that **$P$ really can be independent of $R$**. Neither the order needed on a previous frame nor the polynomial loss increases upon another halving. The finite orders used here play the role of the explicit finite orders in paper.txt 14992–15040.

### Closing the induction and choosing the cutoffs

While the gap exceeds $\nu$, the filter transports the simple vacuum. In its moving frame $C(t)=U(t)^*(H'(t)-E(t))U(t)$ and $\dot C(t)$ both kill $o$. To bound $\dot C$ subtract the expectation in $o$ from **each term** of $U^*YU$. The sum of the subtractions is $\dot E$ by the eigenvalue derivative formula. Each local norm increases by at most a factor 2. Treating the extensive scalar as one local term would lose uniformity. Lemma 5 now gives
$$
 |\langle v,\dot C v\rangle|\le C_R e_r\mu^{R-P}\langle v,Nv\rangle .
$$

The following order works. Fix $K$, the cutoffs and the positive join amplitude as above. Choose $Q$ sufficiently large for the original C product comparison, or keep the uniform family above that threshold. Fix the moment orders and $P$ independently of all polynomial degrees, then $R=P+12$. With this $R$, use uniformly bounded smooth approximants and their tails. The initial comparison holds with common $b_0$ and finite-order frame bounds for all sufficiently large $r,D$. In particular the constants used to bound $F$ and its effect in the old frame can be fixed **before** requiring $C_R e_r\le b_0/100$. Increase $r$ to meet that condition and take $D$ beyond the initial threshold. Alternatively fix a sufficiently large core cutoff first and then increase $r$ when cores are selected before filtering. Nothing requires a volume-dependent choice. Choosing $Q$ last also works with the uniform version of the C estimate, but a pointwise gap $g(Q)>0$ in the bare statement of C would not justify that order.

At the start of step (ii) the bound is $b_\mu\mu N/2$. During it the loss is at most $(b_0/100)\mu^{12}N$. With $b_\mu\ge b_0/2$ the remaining coefficient exceeds $b_0\mu/16$. Since $N\ge1$ off $o$, a first loss of gap is impossible on any finite torus. At the endpoint take
$$
 b_{\mu/2}=b_\mu-(2b_0/100)\mu^{11}.
$$
The total subtracted is bounded by $(2b_0/100)\mu_0^{11}/(1-2^{-11})<b_0/2$. This proves the scale-by-scale product bound. **The gap argument in (ii) is right**, with the earlier domain and normalization corrections.

### All orders in the preparation (74, 84–88)

The inference “much smaller than allowed” at 86 is **wrong as an all-orders inference**. A bound $C_k e_r\mu^{R-k''(k)}$ does not imply $C_k\mu^{-k}$ unless the losses beyond $k$ are covered. The polynomial estimate used in the text loses more and more orders. The proof above needs the preparation only through $j$. There is also a way to recover the full *single-scale preparation* assertion, distinct from the infinite composition in D(2).

After the cutoffs have been chosen, fix them. Set $m=1/\mu$ and group coarse sites into boxes of sides between $m$ and $2m$ (one box if the torus is smaller). Use the ball norm on this box lattice. Write the unjoined path as $H_{\rm fin}+V$. Both $V$ and $\dot V$ have per-original-center moments with weight $(1+\mathrm{radius}/m)^k$ bounded by $C_k\mu^R$ for **every** $k$. Indeed the only differences of legs or kinetic inputs are rescaled smooth patches of that size. With $D,r$ fixed the core at each center is finite. Truncate the attached fields at distances $2^a m$ and telescope in $a$. Their tails have arbitrary powers of $2^{-a}$, with the factor $\mu^R$ for a difference or derivative leg. Write a difference of evolutions by Duhamel with one such insertion. When truncating a different leg the small insertion is still present. The unitary norm bound and the fixed finite number of cores give the stated moments. Constants here may depend on $D,r$ because this argument is **after** the smallness choice.

In the interaction picture of $H_{\rm fin}$, evolution for time $ms$ carries those terms to terms of box moments at most $C_k m^3\mu^R(1+|s|)^{q_k}$. To see the uniformity, the finite-range path expansion gives a boundary error bounded by a polynomial in input and output volumes times $\exp(v m|s|-c\,\mathrm{buffer})$ for a buffer in original sites. Keep a buffer $C m(1+|s|)$, then difference restrictions with successive extra box widths. The excess exponential absorbs powers of $m$ from the volumes, higher input moments absorb the initial radius in boxes, and the inner restriction costs only the original norm. Summing centers in one box costs $O(m^3)$. Box supports can be enlarged by a fixed number of boxes in converting between the two distances. This proves the estimate without a dimension-dependent constant.

The interaction-picture generator in rescaled time has an extra $m$, hence box moments $O_k(\mu^{R-4}(1+|s|)^{q_k})$. Lemma 8 on boxes for time $|s|$ now costs only a polynomial in $1+|s|$ at each order, since $R\ge4$. Apply it to the evolved insertion of $\dot V$. In the filter integral the change of variables $v=ms$ costs one more $m$, and $w(b_0s/16)$ has every polynomial moment. Therefore $F$ has box moments $C_k\mu^{R-4}$. Recenter each box term at one original site and enlarge radii by $C m(1+\mathrm{box\ radius})$. This gives
$$
 J_k(F_\mu)\le C_k\mu^{R-4-k}\qquad\text{for every fixed }k.
$$
It proves the generator bounds in 74 for the concatenation *down to* $\mu$, since the earlier steps are at larger scales and there are $O(1+|\log\mu|)$ unit intervals. It does **not** imply summable moments of every order in the opposite tail *from* $\mu$ to zero.

## 4. Conclusions of Theorem D

### D(1) — right

Choose the first dyadic $\lambda\le\mu_0$ with $2\lambda<\delta_n=\sqrt3\pi/(Kn)$. Then $\lambda\ge\min(\mu_0,\delta_n/4)$. Taking an arbitrary still smaller dyadic would not prove the stated rate. At this scale both changes vanish on the entire grid, and the product lower bound gives a simple ground state and gap at least $b_0\lambda/2\ge c/n$ for a fixed $c>0$. This uses antiperiodicity in all three directions. The group is connected semisimple, so its one-dimensional representation on the ground line is trivial. The construction with the repaired cutoff and whole polynomial legs has the other locality and symmetry properties on 52. This is an existence claim and those choices are available.

### D(2), relative comparison — right with a finite number of controlled moments

Let $S_\mu$ be the step-(ii) transport in the physical frame. Its generator is identical on the joined and unjoined problems by the complementary-algebra observation above. It commutes with Spin(10) and coarse translations by the **unjoined** formula. The Kato mass rotations and product preparations are not part of $S_\mu$.

Integrate the form estimate in the moving product frame and use $C(0)\ge b_0\mu N/4$. Undo the common initial frame to get
$$
 (1-\epsilon_\mu)\mathcal J_0\ \le\ S_\mu^*\mathcal J_1S_\mu\ \le\ (1+\epsilon_\mu)\mathcal J_0,\qquad
 \epsilon_\mu\le(4/100)\mu^{11},
$$
where $\mathcal J_0,\mathcal J_1$ denote the two centered joined endpoints of (ii). The test on a low vacuum in 95 has to be done **after** returning to physical factors. The product preparation need not respect the low/rest split. The joined low Hamiltonian is identical at both ends. Testing on its vacuum compares the two centered rest operators, and adding back the same nonnegative free unjoined low operator preserves the inequalities. The rest at the starting endpoint has a unique vacuum and gap at least $b_0\mu/4$, since any smaller rest excitation would also be a joined excitation. Thus one can take $H_\mu=H_\mu^0-\min H_\mu^0$ and $g_0\le b_0/4$, decreasing it also below $1/2$ for convenience.

Multiply these bounds in order down to the first inactive scale on each torus. The sums of the errors are geometric and the products give $1\pm C\mu^{11}$, in particular $1\pm C\mu^{10}$. This is an exact form comparison, with no additive extensive error. For the transport $D_\mu$ the estimates above give $\int J_j(F)\le C\mu^{12}$ summed over the steps (the power can be larger). It even fits on a unit time interval by giving step $\lambda\le\mu$ length $\lambda/(2\mu)$ and dividing its generator by that length. This retains an $O(\mu^{10})$ bound through order $j$ uniformly in $n$. In particular the spectral and field estimates below are available.

### D(2), rapid generator — wrong on the stated class

There are two distinct problems. First, the inference on 94–99 would require bounds at **all** spatial orders for a tail with an unbounded number of scales as $n$ grows. A bound at each individual scale followed by a geometric sum of the *energy* errors proves no such thing. Even the improved bound $\mu^{R-4-k}$ is not summable down the scales for $k\ge R-4$. The finite-order treatment of the transport and of odd fields in paper.txt 15029–15064 and 15092–15125 does not make this upgrade.

Second, there is an obstruction to **any** such dressing. I give two tests because “size” is not defined separately from rapidity. On the natural reading of $O(\mu^{10})$ in every rapid norm the first test covers all the polynomial choices of the construction. If the constants in higher orders are allowed to diverge as $\mu\downarrow0$, the second test still supplies a counterexample within the stated class.

#### First test. The first energy moment

Use the normalized column $c(p)$ of physical $\ell$ annihilators at fine momentum $p$, as in 95–100, with $c(v,p)=v^\dagger c(p)$. Write $S(p)=(\sigma\cdot p)\otimes1_{16}$. For each small dyadic $\mu$ and each torus let $\Omega$ be the vacuum of $H_\mu$. By the form inequalities it is an exact ground vector of $\widetilde H=D_\mu^*H_{\rm fin}D_\mu$. Its occupied projector on the low modes is $P(p)=(1+S(p)/|p|)/2$. The argument needs the physical free factor, as does line 100.

For an even operator $K_1$ define a matrix in this **same state** by
$$
 B_{K_1}(p)_{ab}=\langle\Omega,\{[c_a(p),K_1],c_b^\dagger(p)\}\Omega\rangle .
$$
Three facts suffice.

1. $[B_{\widetilde H}(p),S(p)]=0$ for $|p|\le\mu/2$ on the grid. Indeed its matrix element between $v,w$ before taking this commutator is
$$
 \langle c(v,p)(\widetilde H-E)c^\dagger(w,p)\rangle
 -\langle c^\dagger(w,p)(\widetilde H-E)c(v,p)\rangle .
$$
The first term vanishes if either spinor is occupied and the second if either is empty. This uses only the vacuum, even if $\widetilde H$ couples excitations of the two factors.
2. The grid function $B_{K_1}$ extends to a periodic trigonometric polynomial with $\|B_{K_1}\|_{C^s}\le C_s J_{s+6}(K_1)$. In the double Fourier sum a term on a radius-$r$ ball requires both sites in that ball, with at most $C_K(1+r)^6$ pairs. Take shortest fine displacements with the wrap sign. Each derivative costs at most $C_K(1+r)$, and the plane-wave normalization cancels the sum over centers. Use the same linear extension for both operators. For $H_{\rm fin}$ the degree is bounded independently of $n,\mu$ since the range is fixed. Duhamel, the overlapping-ball bound and Lemma 8 applied to the small rapid generator give $J_s(\widetilde H-H_{\rm fin})\le C_s\mu^{10}$ in every order. Hence their two $B$ matrices differ by $O_s(\mu^{10})$ in every $C^s$ norm. This uses no estimate on the distance between two many-body vacuum vectors.
3. At small grid momenta $B_{H_{\rm fin}}(p)=-\sigma\cdot\kappa_r(p)\otimes1_{16}+O(|\phi_r(p)|)$. The kinetic term follows from CAR. In the other term the first commutator extracts the whole multiplier from one leg, as detailed below, and the second field has norm one. The estimate holds in *any* normalized state. In particular the linear term in the continuum grid limit is $-S(p)$ since the even filter vanishes at zero and the kinetic jet agrees through first order.

For fixed $\mu$ take a subsequence of even $n\to\infty$. Uniform bounds in each $C^s$ give smooth subsequential limits of both extensions by compactness and a diagonal argument. Call the limit of $B_{H_{\rm fin}}$ alone $B_\mu^{\rm bare}$. It is a periodic polynomial of bounded degree. The commutator in fact 1 vanishes on the entire open low ball in the limit, by density. Therefore **every fixed Taylor coefficient at zero** of $[B_\mu^{\rm bare}(p),S(p)]$ is $O_s(\mu^{10})$ by fact 2. No estimate from differences on an isolated finite grid is being used.

Now take a subsequence $\mu\downarrow0$ on which the finitely many bounded coefficients of $B_\mu^{\rm bare}$ converge. The resulting polynomial $B_*$ has $B_*(p)=-S(p)+O(|p|^2)$ by fact 3. All Taylor coefficients of $[B_*(p),S(p)]$ vanish. This is a real analytic function on $\mathbb R^3$, hence it vanishes identically. Subtract its value at $p$ from its value at $p+2\pi e_i$. Periodicity of $B_*$ implies $[B_*(p),\sigma_i\otimes1_{16}]=0$ for every $i$. Such a matrix is scalar on spin, incompatible with the linear term $-S(p)$.

This rules out D(2) even with specially tuned polynomial jets if the generator is $O(\mu^{10})$ in every rapid norm. It only requires convergence to zero in each such norm. The finite-order repair escapes the argument precisely at the Taylor coefficients of unbounded order.

#### Second test. Even rapidity at each fixed scale can fail

Suppose only a sufficiently low fixed moment is small enough for line 99, and allow each higher uniform-in-$n$ moment to depend arbitrarily on the fixed $\mu$. This version cannot be deduced for the polynomial families allowed on 45–48 either.

**Allowed data.** For each $R$ choose an odd $m>\max(R,2)$ and real $\gamma_r\ne0$ tending to zero. Prescribe these extra jets for *every* finite $r$.
$$
 \kappa_r(p)=p+\gamma_r b(p)+O(|p|^{m+1}),\qquad
 b(p)=(p_1^m,p_2^m,p_3^m),\qquad
 \phi_r(p)=O(|p|^{m+2}).
$$
Here $p$ is fine momentum. The jets have the required parity and cubic symmetry. The finite-jet construction above through order $m+1$ realizes these choices with smooth convergence and (1). There is no restriction correlating the first nonzero errors of the two symbols. Fix any finite $r,D,Q$ with the filtered legs of the construction. All constants in the following small-$p$ argument may depend on them.

**Actual vacuum near zero.** Write $c(p)$ for the normalized column of $\ell$ annihilators, $c(v,p)=v^\dagger c(p)$, and
$$
 P(p)=\tfrac12(1+\sigma\cdot p/|p|),\qquad
 P_\kappa(p)=\tfrac12(1+\sigma\cdot\kappa_r(p)/|\kappa_r(p)|)
$$
tensored with the flavor identity. These are the occupied projectors for the two negative-sign kinetic matrices. One has
$$
 \|[I_D[\phi_r],c(v,p)]\|+\|[I_D[\phi_r],c(v,p)^\dagger]\|
 \le C|\phi_r(p)|\,\|v\|.
$$
Indeed each local summand gives an odd commutator bounded by $C|\phi_r(p)|/(Kn)^{3/2}$ for unit $v$. Commuting through a filtered leg extracts precisely this factor by CAR. For an exponential integrate the commutator with its generator, still on a fixed ball. The other factors are bounded. Squaring the norm of the sum via the anticommutator leaves only overlapping pairs of balls, at most $C n^3$ pairs. No small global operator-norm perturbation has been assumed.

Let $\Psi$ be any ground vector of $H_{\rm fin}$. For a positive-energy spinor the annihilator obeys
$$
 (H_{\rm fin}-E+|\kappa_r(p)|)\,c(v,p)\Psi=[I_D,c(v,p)]\Psi ,
$$
and the occupied spinor has the same equation for its creator. Positivity of $H_{\rm fin}-E$ proves
$$
 \|c((1-P_\kappa)v,p)\Psi\|+
 \|c(P_\kappa v,p)^\dagger\Psi\|
 \le C|p|^{m+1}\|v\| .
$$
This argument does not need a gap independent of $n$.

**A smooth invertible matrix forced by D(2).** Fix a sufficiently small *positive dyadic* $\mu$ so the lower comparison factor is positive. The inequalities identify the vacuum exactly, $\Psi=D_\mu\Omega$, where $\Omega$ has the exact filled Weyl sea on $|p|\le\mu/2$. Here we use the physical $\ell$ factor in 95–100. A bare list of Weyl energies in an unspecified basis would not imply the two-point claim. Define
$$
 A_{ab}^{(n)}(p)=
 \langle\Omega,\{D_\mu^*c_a(p)D_\mu,c_b(p)^\dagger\}\Omega\rangle .
$$
The asserted small rapid evolution implies $\|A^{(n)}-1\|\le C\mu^{10}$, by the odd-field estimate below. The conventional size here is a unit-interval generator bound or the integrated bound. For the latter, reparametrize by accumulated norm at the finite order used in each estimate. Arbitrarily long evolution with only a pointwise speed bound would not imply line 99.

For this fixed $\mu$, uniform rapidity also makes these matrices restrictions of trigonometric polynomials with uniformly bounded derivatives of **every** order. In the double site sum defining $A^{(n)}$, the anticommutator at $y,z$ is $O_{k,\mu}((1+d(y,z))^{-k})$ for every $k$, by localizing the evolved odd field at $y$ before reaching $z$. The ball proof of Lemma 8 works with an odd input and even generator. Take shortest displacements with the antiperiodic wrap sign. The normalization cancels the number of choices of the first site and all displacement moments are bounded. Along a subsequence of even $n\to\infty$ the extensions therefore converge smoothly to $A(p)$, invertible near zero by smallness and density of the grids. No convergence assumption about the rest vacuum is involved.

For $|p|\le\mu/2$, the empty reference annihilators and occupied reference creators kill $\Omega$. Test the anticommutator between an occupied physical spinor and an empty reference spinor, and conversely. In each test one term vanishes and the other has the preceding vacuum bound. This gives
$$
 \|P_\kappa A^{(n)}(1-P)\|+\|(1-P_\kappa)A^{(n)}P\|\le C|p|^{m+1}.
$$
Pass to the limit away from zero. Multiplying the resulting approximate intertwining identity by $2|p|$ yields
$$
 A(p)(\sigma\cdot p)A(p)^{-1}
 =\sigma\cdot\frac{|p|\kappa_r(p)}{|\kappa_r(p)|}+O(|p|^{m+2}) .
$$
The left side is smooth at zero. On the right the homogeneous correction of degree $m$ is
$$
 \gamma_r\,\sigma\cdot\left(b(p)-p\,\frac{\sum_i p_i^{m+1}}{\sum_i p_i^2}\right).
$$
It is not a polynomial. At the complex point $(1,1,i\sqrt2)$ the denominator vanishes and the numerator sum is $2+(-2)^{(m+1)/2}\ne0$. Equivalently the polynomial identity that divisibility would imply fails there. Taking Pauli components recovers each vector component. A smooth function must have a polynomial Taylor term of degree $m$ along all real rays. Higher-order errors cannot change that term. This is a contradiction.

Thus an admissible choice of polynomial families defeats even this weaker rapid-generator conclusion **for every** $R,r,D,Q$ in that family. The obstruction applies even with a different rest operator with the stated physical free factor. For the weaker reading alone, whether specially coordinated polynomial jets can evade this second example is **undecided** here. The text gives no such condition or argument. The repair proved above is to require a fixed sufficiently large finite number of moments, chosen before $R$. It suffices for D(1) and D(3).

### D(3) — right as a scaling statement

The fixed-order comparison suffices. Here are the limits and the necessary qualifications to 98–101.

**Spectrum.** Take a dyadic $\mu\asymp L^{-1/2}$, rounding the choice on 98. Center the energies. In any joint sector of the coarse translation group and Spin(10) the two ordered eigenvalue lists, counted with multiplicity, are bounded term by term by the same relative factors. Indeed the transports commute with the group, so min-max applies to each isotypic subspace. If either list has energy at most $B/L$, the partner in $H_\mu$ lies below $g_0\mu$ and below $\mu/2$ for large $L$. Its rest factor is the vacuum and all excitations come from the exact free sea. Conversely every free state of that energy uses only the retained modes, since excitation costs add and are $|p|$. The rescaled differences are $O_B(\mu^{10})$. This excludes extra levels at that resolution. A limiting eigenvalue at a window endpoint can move across the endpoint. Multiplicities refer to the matched lists or isolated clusters. Sharp counts through such an endpoint can differ at finite size.

Momentum means coarse translation momentum, initially relative to the vacuum. Below this window the sum of the magnitudes of the momenta is $O(B/L)$, so no reciprocal-lattice folding ambiguity survives. In the canonical translation convention the vacuum also has zero momentum. The initial paired product is even at each site and invariant. The uniform free paths, $W_{e,Q}$, the covariantly centered positive terms and corrections of C, and the subsequent continuation generators commute with coarse translations. At a fixed finite $n$ removing a mass on the decoupled factor does not close its gap because $p=0$ is absent. The filled unjoined sea has cancelling momenta $p,-p$. The unique rest line is a Spin(10) singlet. Thus there is no lost multiplicity or symmetry character from a spectator vacuum. The group labels include the conjugate representation for holes.

For example $L=Kn$ in fine units gives convergence of the discrete rescaled spectrum on the unit antiperiodic torus. More generally the level comparison is uniform in $n$ with the free problem on the **same** grid. It is not a volume-independent list of continuum eigenvalues for arbitrary unrelated $n,L$. For $Kn/L\to\infty$ the grid becomes continuous and one uses spectral tests or distributions.

**Fields without all-order locality of $D_\mu$.** For any even generator $F$ at radius $r$, let $B_x=[F_{x,r},\ell(u)]$. Then $B_x$ is odd on the ball and
$$
 \|B_x\|\le2\|F_{x,r}\|\,\|u|_{B_r(x)}\|_2 .
$$
The anticommutator of $\sum_x B_x$ with its adjoint has only overlapping pairs. Bounding products by half the sum of squares gives
$$
 \left\|\sum_x B_x\right\|^2
 \le C(1+r)^3\sum_x\|B_x\|^2
 \le C(1+r)^6 \sup_x\|F_{x,r}\|^2\,\|u\|_2^2 .
$$
Sum the square-root bounds in $r$. Order $j>4$ suffices. Differentiate $D(t)^*\ell(u)D(t)$ and integrate the commutator bound. Unitarity removes the outer conjugations. Hence
$$
 \|D_\mu^*\ell(u)D_\mu-\ell(u)\|\le C\mu^{10}\|u\|_2 .
$$
This estimate also justifies the small anticommutator matrix used above. It does not require the unsupported rapid tails of the errors on 99. A small point norm alone plus some unspecified tails would not prove the stated anticommutator sum with its small prefactor.

**Two-point limit.** Set $A=D_\mu^*(H_{\rm fin}-E)D_\mu$, $B=H_\mu$. The positive comparison factors give the same vacuum ray. Inverting $1+LA$ between the two bounds with $1+(1\pm\epsilon)LB$ gives resolvent difference at most $\epsilon/(1-\epsilon)$, uniformly in $L,n$. Approximate a continuous spectral test vanishing at infinity by polynomials in $(1+x)^{-1}$ on the compactified positive half-line. This proves norm convergence for the time-smeared evolutions, since a Schwartz time test has precisely such a Fourier transform. No norm convergence of unsmeared unbounded-time evolutions follows or is needed.

Use smooth rapidly decaying spatial tests with the fine-lattice normalization $L^{-3/2}u(y/L)$, periodized with the boundary signs, or the corresponding tests on a fixed rescaled torus. Their $\ell^2$ norms stay bounded and the tail outside $\mu/2$ is smaller than every inverse power of $L$ by Fourier decay and $L\mu\asymp\sqrt L$. The tail assertion requires scaling tests and need not hold for arbitrary $\ell^2$ vectors. Replace the two fields by the preceding commutator estimate and remove that tail. In the remaining exact free factor the particle and hole energies are $|p|$ with the projectors of $-\sigma\cdot p$. With $q=Lp$ this gives the free unit-speed two-point distribution with unit residue. For $Kn/L\to\infty$ the Fourier sums are Riemann sums, with bounded projectors and a single measure-zero discontinuity at zero. For fixed rescaled size one gets the corresponding antiperiodic torus distribution. For general spacetime tests, the field norm is bounded by the time integral of the spatial $\ell^2$ norm, uniformly controlled by Schwartz seminorms after rescaling. Density of sums of separated tests then gives the same limit. This proves the W2.3 scaling interpretation used in `w2h.md` 199–201. It does not assert an exact free propagator at a fixed nonzero lattice momentum or a stable particle there.

## 5. What remains under GOAL.md

* **T1.** The premises concern the supplied S16 model for sufficiently large odd $K$. They leave P16 at $K=19$ conditional on the paper's bound. The Clifford map and its covariance are input in `w2h.md` 32–33. The representation decomposition and charge argument at 126–127 address the singlet obstruction for Spin(10) and the indicated U(5) charges. SU(5) alone leaves the singlet pairing available. D supplies no new exact-arithmetic construction or verification of P1. Theorem A quantifies over fields of Lemma 1, with the generic-data convention at 93. A null set is irrelevant for a multiplication operator but cannot establish a specified interpolation for every exceptional orientation in the literal P2 test. A convergent subsequence of generic fields on a fixed finite lattice preserves the Lipschitz and gap bounds, without prescribing a unique equivariant extension at singular data. The exact P3 decoupling belongs to the smooth model.
* **Fluctuating field and finite register.** B and C give the exact low tensor factor and a gapped complement on the stated finite tori, with rapid interactions. Only the smooth model has that exact conclusion from these theorems. For the strictly finite-range construction the surviving result is a unique symmetric finite-volume vacuum, a lower bound of order $1/n$, a relative spectral comparison below a scale-dependent rest threshold, and the free scaling two-point function. It gives no exact free factor of $H_{\rm fin}$ on a fixed momentum ball, no exact equality of the whole spectrum below a fixed positive energy with the free list, and no volume-independent gap for the full system. The claimed all-orders small change of basis fails. If the finite-range obligation demands literal retention of the exact B/C splitting, it remains open. The weaker infrared reading has the finite-range construction described above.
* **Thermodynamic scope.** The comparison controls the joint scaling limits described in D(3). It does not prove uniqueness or purity of an infinite-volume vacuum among all ground states, or a local-limit theorem for every observable. A bounded range and common cutoff choices allow torus-dependent coefficients. Producing one exactly periodized rule independent of the size would require specifying or replacing the finite-volume kernel construction. The constants $K_0,Q_0,R,r,D,g_0,c$ are not numerically certified here.
* **Tick.** Local terms can involve many modes on many sites. Blocking to bounded diameter does not give a layer of disjoint nearest-neighbor two-site gates. There is no certified NN-a decomposition, R-GEN implementation or proof of stationarity under a tick. A general small symmetric gadget or gate error need not have a high-order zero at the Weyl point. A number term $\ell^\dagger\ell$ is allowed by Spin(10), even though an invariant pairing is excluded. No stability result for such errors or preservation of an additional particle-hole symmetry has been proved here. Craig's separate antiunitary is described in paper.txt 1762–1788. This is an ungauged, one-family, supplied Hamiltonian construction. Nothing here derives it from the assembly axioms or adds dynamical gauge fields.

## Verdicts

The verdicts distinguish an assertion from the specific proof step when an independent derivation repairs that step. Real kinetic and cutoff functions are understood for self-adjointness. The existence results use the fixed core restriction and the allowed bounded positive join described above.

| Statement | Verdict | Independent path used | Failing step or none |
|---|---|---|---|
| Lemma 8 | right | Site influence matrix, maximal inequality, weighted path sum | None |
| Low rows, $fG_uf=G_u$, $fm=m$, commutation | right | Constant low projector and CAR factorization after compression | None |
| Exact identity (37) | wrong | Undo both kinetic pieces under the integral | Missing $-E_{\rm var}(n)\mathbf1$ on the right |
| Rapidity for any real even multiplier | wrong | Continuous low-momentum cusp and extraction of quadratic coefficients | 39 omits regularity |
| Filter covariance, full-leg property and Lipschitz estimate on rapid bounded sets | right | Invariant average and one differentiated leg | None |
| $I_D$ finite range for polynomial legs | right | Count retained cores and attach finite kernels | None |
| Uniform convergence on rapid bounded sets with fixed cores | right | Local conditional averages and remote commutator tails | None |
| Uniform convergence on a ball of bounded symbol values | wrong | Oscillatory low filters against a two-field test | 43 needs control of higher kernel moments |
| Protected-family use of 42 without a fixed interpretation of “inside” | undecided | Track the multiplier through restriction of a smeared field | Physical cutting can destroy zeros. Select cores before filtering |
| Polynomial symbols and (1) | right | Local sine coordinates, jet correction, Taylor remainder | None |
| Exact limiting operator in 69 | wrong | Compute the two limiting symbols and the reference shift | Same missing constant as (37) |
| Centered starting bound, 69–70 | right | C's corrected product comparison, gapped low rotation, Lemma 6 | None for this join. C's statement alone is insufficient |
| Step (i) on the stated cutoff class | wrong | Transition-annulus single-excitation ratio | 76 needs a bound on $a\lVert\theta\rVert_\infty$ |
| Step (i) with the bounded join | right | Kato rotation and comparison of centered quasiparticle costs | None |
| Step (ii), (2), gap continuation and choice of $R,r,D,Q$ | right | Fixed-order Duhamel estimates, two polynomial evolution bounds, first-loss argument | None with fixed filtered legs. $P$ is independent of $R$ |
| Step (ii), inference of all orders from 84–86 | wrong | Compare the losses $k''(k)$ with $k$ | 86 controls only the preselected orders |
| Preparation bounds in 74 for fixed cutoffs | right | Rescale to boxes of width $1/\mu$ in the finite-range interaction picture | None after the separate box estimate |
| D(1) | right | First inactive dyadic scale and triviality of the vacuum character | None |
| D(2), relative inequality, rest gap and symmetries | right | Undo the initial frame, test the joined vacuum, compose relative bounds | None |
| D(2) as a whole, including the rapid generator | wrong | First energy moment and independent occupied-spinor obstruction | 94–99 do not control all moments. The required smoothness conflicts with periodicity |
| D(3), low spectrum including labels | right | Sector min-max on the same antiperiodic grids | None for convergence of levels and clusters |
| D(3), W2.3 scaling with $Z=c=1$ | right | Odd commutator bound, resolvent comparison and Fourier scaling | None after replacing the unsupported rapid-tail step on 99 |
