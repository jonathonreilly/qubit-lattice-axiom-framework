## Repo search

Row 2067, research at `c4d642118`. PROVED marks a hand proof within its stated scope. CITED marks prior work. ARGUED and GUESSED mark interpretation and open inputs. No status is granted.

I searched Markdown and TeX on `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`) and `pr/10141` (`c73ad7b177d9`). The narrow terms M5-P, dressed slab, net stiffness, net logarithmic response, conditional SF determinant and transverse pass band gave no hits. Searches for a one-link electric circle with slab stiffness, or a Haar-preserving Fourier shear, also gave none. Broader terms included Schrödinger functional, Schur score, staple, conditional column, midpoint curvature and plaquette Fisher information.

- **CITED.** Lüscher, Narayanan, Weisz and Wolff define the coupling from the full slab action and prove uniqueness up to gauge of its Abelian minimum in their angle and box range. Their scale calculation is at one loop. Row 720 Q6 identifies the boundary matrix element and leaves its periodic seed open. The main hits are `research/mass-gap/library/prior/gap-fullread-1.md` §8 (row 714) and `research/mass-gap/library/gap-phys-seed.md`.
- **CITED.** PRs 10114/10133 give bare flat-sector coercivity and a six-plaquette zero-staple core with a negative covariance term quadratic in the coupling. Their soft-block calculation leaves the rough exterior average open. See `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MANUSCRIPT_RG.md` lines 199–225.
- **CITED.** Row 1011 gives the extension-independent Hessian and a separately frozen two-dimensional sheet. Row 1383 gives the conditional-variance identity for a block score and distinguishes the bare reference from a running ceiling. Row 1565 removes the pure wall term and identifies its incident time plaquette. Sources are `library/gap-pinned-cell-gauge-max.md` §§3.2, 4.5, `library/gap-short-step-variance-fable.md` §2 and `library/gap-band-cut-covariance-astra62.md` line 58.
- **CITED.** Rows 1526/1527 square a half-kernel for the neutral midpoint law and move both ends together. Row 1945 gives the Wilson one-link conditional tilt on the three-sphere. Row 1351 bounds a column endpoint interaction with its exterior normalizer and uses rows 1348/1350's positive polynomial cores for masses. Rows 793/795 use prefix-controlled Haar multiplications. See `library/gap-agy-seed-approaches-neon.md` (2.1)–(2.4), `library/gap-staple-interval-astra62.md` §“The one-link check”, `library/gap-blockstep4-astra62.md` (17), (21), and `library/gap-trf-check-opus.md` lines 82–86.
- **CITED.** Row 2060 separates the score projection from the net response. Row 2064 gives the prescribed-trace Gaussian gain $g_1\log L$ in bulk and more than $(35/44)g_1\log L$ at pinned walls in its stated limits. For a unit generator $H$ in its Wilson metric, row 2064 gives $g_1=11\,\operatorname{tr}((\operatorname{ad}H)^*\operatorname{ad}H)/(24\pi^2)$. In SU(2) the unit quaternion $i$ sends $j$ to $2k$ and $k$ to $-2j$ by commutator, giving squared Hilbert–Schmidt norm eight. These Gaussian inputs have GUIDE status. See `library/gap-engine-screen-astra62.md` and `library/gap-net-screen-astra62.md` (1), (6), (7b).
- **CITED.** The November 8 digest, `library/prior/repo-search-2026-11-08.md` §2, identifies the free terminal covariance in `pr/10141:research/ym4d/library/tp1.md`. Ethan Sussman and Levent Alpoge, with Claude and Codex, give the same-normalizer DLR layer identity and state the RF10 lattice coefficient obligation in `YM4_sketch_500.tex` lines 2510–2540 and 20338–20369 (index chunks 02, 19). In their supplied account at `31a47c543775`, CA-I cites Tadeusz Bałaban, CMP 109 (1.22), Theorem 3, and CMP 116 (2.41), for bounded cumulative one-loop error (lines 3882–3930). CA-II lines 27042–27079 gives the flow law under H7 and the stated flow inputs. CA-III lines 108223–108249 takes clustering or a gap as input to reflected decay. See the three `theorem_0_complete_account_raw_*.tex` files and `library/lit-balaban.md`. The registry separately assigns the RF10 increment. I found no prior assignment there for the interacting slab gain. The row-specific prior file is absent. The brief has no separate list of hits.

## A finite-coupling doubling with an explicit margin

**PROVED.** Let the electric spatial direction have period **one link**, let the other spatial periods be any two integers at least two, and let the time height be $2a$. Use $L=2$, $h=a$, and the disk of row 2064. Give each Wilson plaquette coupling $\beta\ge1$. The tangential electric-direction links on both outer walls and on the child midpoint start at one. The transverse links on all three planes can be arbitrary pins, with the midpoint pins released in the parent. Move the electric-direction links on the two outer walls to $\exp(\mp a^2 EH)$, where $H$ is a unit imaginary quaternion. If $\mathcal H_h$ and $\mathcal H_{2h}$ denote the two negative-log Hessians divided by the common four-volume, then
$$
 \mathcal H_h-\mathcal H_{2h}\ \ge\ \beta+\frac14-\sqrt{\beta^2+\frac1{16}}
 \ \ge\ \frac7{32}\ >\ \left(\frac23+\frac1{12}\right)g_1\log 2,
 \qquad g_1=\frac{11}{3\pi^2}. \tag{1}
$$
This is a single interacting step on a collapsed spatial circle. Both transverse periods and $a$ drop out of the bound. The order-one scale band of P4 requires a growing electric period and repeated steps.

**Proof.** Write $n$ for the number of sites in the transverse plane and $\alpha=a^2$. The four-volume is $2n\alpha^2$. At $h=a$ the largest transverse difference frequency is at most $2\sqrt2/a<2\pi/a$. Thus the child keeps the entire physical midpoint. In root-frame coordinates fixing it is equivalent to fixing a representative of its gauge orbit for this integral.

Use the positive exponent $\beta\sum_p x_p$, with $x_p$ the real part of the unit plaquette quaternion. The additive Wilson constant drops out. Every term supported entirely on an outer wall gives the same function of $E$ to both free energies, so it cancels in their difference. In the remaining exponent $A(E)$ only the $2n$ time–electric plaquettes depend on $E$. The Hessian of $-\log\int e^{A(E)}$ is $-\mathbb E A''-\operatorname{Var} A'$ at zero, by differentiating twice. The integrations are on compact groups and the integrands are smooth.

Write $z_r$ for the electric-direction midpoint link over transverse site $r$. Its endpoints are the same site. The temporal factor at zero source is thus the trace of a conjugate of $z_r$ or its inverse. Its real part is $x_r=\operatorname{Re}z_r$ for *every* choice of temporal links. At either wall its second derivative is $-\alpha^2 x_r$, since $H^2=-1$. At the child pin $z_r=1$, each trace equals $\cos(\alpha E)$ before any integration. The child therefore has reduced stiffness exactly $\beta$ after removal of the common wall term. In the parent, keeping the variance with its favorable sign gives
$$
 \mathcal H_{2h}^{\rm red}\ \le\
 \frac{\beta}{n}\sum_r\mathbb E x_r . \tag{2}
$$
The expectation uses the full parent law at $E=0$.

Hold all links except $z_r$ fixed. Two temporal and four transverse plaquettes contain it, each with a single occurrence. The transverse periods exclude self-neighbours, including when a period equals two and the two oriented plaquettes have the same other site. The conditional density is proportional to $\exp(v\cdot z_r)$ on the unit three-sphere, with $|v|\le6\beta$. This follows by moving the other unit quaternions around each real trace. Inversion also preserves real linearity in the four coordinates. At $v=0$ the mean vanishes. For $t=|v|>0$ the mean vector is parallel to $v$. Its component $m(t)$ along $v$ is nonnegative by pairing $u$ with $-u$. Here $u=z_r\cdot v/t$ has density proportional to $(1-u^2)^{1/2}e^{tu}$ on $[-1,1]$. The density follows by writing the surface element as $\sin^2\theta\,d\theta\,d\Omega_2$ with $u=\cos\theta$. Integrate the derivative of $(1-u^2)^{3/2}e^{tu}$, whose endpoint values vanish. This gives
$$
 3m(t)=t\,\mathbb E(1-u^2)\le t(1-m(t)^2),\qquad
 \mathbb E[x_r\mid\mathrm{others}]\le m(t).
$$
Here $\mathbb E u^2-(\mathbb E u)^2\ge0$. Thus $m(t)^2+m(t)/(2\beta)\le1$. Completing the square and inserting the positive root in (2) gives the first bound in (1). The difference $\sqrt{\beta^2+1/16}-\beta$ equals $(1/16)/(\sqrt{\beta^2+1/16}+\beta)$ and is at most $1/(32\beta)$. This gives $7/32$ for $\beta\ge1$. For the last comparison, the inscribed regular hexagon gives $\pi>3$. The first four terms in the exponential series at $7/10$ sum to $12013/6000>2$, so $\log 2<7/10$. Hence $(3/4)g_1\log2<77/360<7/32$, and $3/4=2/3+1/12$.

**PROVED, finite source.** The gain also has a sign before taking the Hessian. For $i=f,p$ (child, parent) set $D_i(E)=\tfrac12\log[Z_i(E)Z_i(-E)/Z_i(0)^2]$. At the central child pin of (1), for every real $E$,
$$
 D_p(E)-D_f(E)\ \ge\
 2n(1-\cos(\alpha E))\left(\beta+\frac14-\sqrt{\beta^2+\frac1{16}}\right). \tag{1a}
$$
Remove the common outer-wall factor from both sides. In the parent the log of the microscopic weight ratio has form $B+C$ at $E$ and $B-C$ at $-E$, where $B=2\beta(\cos(\alpha E)-1)\sum_r x_r$. This follows by expanding each outer link as $\cos(\alpha E)\pm H\sin(\alpha E)$. Cauchy–Schwarz gives $(\mathbb E e^{B+C}\mathbb E e^{B-C})^{1/2}\ge\mathbb E e^B\ge e^{\mathbb E B}$, where the last inequality is convexity. At the central child pin the log ratio is exactly $2n\beta(\cos(\alpha E)-1)$. Subtract and use the conditional bound on $\mathbb E x_r$. Dividing the resulting quadratic coefficient by $V/2=n\alpha^2$ recovers (1). This proof keeps the full normalization at both signs of the source.

**PROVED, rough midpoint allowance.** In the same geometry each child $z_r$ may instead be any specified $w_r$. Subtract from the first lower bound in (1) the explicit quantity
$$
 \frac{\beta}{n}\sum_r(1-\operatorname{Re}w_r)
 +\frac{\beta^2}{n}\left(\sum_r|\operatorname{Im}w_r|\right)^2. \tag{3}
$$
The direct child term is $\beta\sum_r\operatorname{Re}w_r/n$. Given the full midpoint, the two half slabs are independent, by the product Wilson weight with the midpoint spatial action shared between the halves. In either half the magnitude of the nonconstant wall score is bounded by $\beta\alpha\sum_r|\operatorname{Im}w_r|$. A variance is at most the second moment. Sum the two prices and divide by $2n\alpha^2$. This proves (3) with all transverse pins still arbitrary. It gives an open set of electric-direction pins with a strict margin at each finite regulator. No estimate on its Wilson probability is required for (1) or supplied by (3).

## What a symmetric midpoint actually measures

**PROVED.** Take an ordinary, uncollapsed finite spatial torus of any size, or the preceding thin torus. Put one parent between time walls a distance $2h$ apart, with any integral $h/a$. Prescribe one smooth outer pin curve, evaluated at $E$ on one wall and at $-E$ on the other. The midpoint stays fixed in the linear electric move. The action and the plaquette strengths are reflected between the halves. Let $z$ be the full spatial midpoint, $w$ any of its retained mode sets, and $K_E(z)>0$ the half-slab integral with its deformed outer pin. Split the midpoint spatial weight equally between the halves. Time reversal inverts the temporal links and fixes the tangential midpoint. With $d z$ the inherited Haar volume, the parent's integral is exactly $\int K_{-E}(z)K_E(z)\,dz$. The child uses the same integrand at fixed $w$, integrating only its other coordinates. The compact coordinates constructed below give this formula even at an individually prescribed rough $w$.

Write $d\mu=K_0^2\,dz/\int K_0^2\,dz$ and $J(z)=-\partial_E^2\log K_E(z)|_0$. Let $V$ be the common four-volume. Pointwise in $z$ the first derivative of $\log(K_{-E}K_E)$ vanishes. Its second derivative is $-2J(z)$. Thus the exact signed step is
$$
 G(w)=\mathcal H_h(w)-\mathcal H_{2h}
   =\frac{2}{V}\{\mathbb E_\mu[J\mid w]-\mathbb E_\mu J\}. \tag{4}
$$
The same identities hold for any compact group under these reflection assumptions. No independence across transverse momenta is used. At a prescribed classical trace (4) compares two averages of a one-wall curvature. The variance *inside* that curvature still matters. Averaging $G(w)$ over the reached midpoint law gives exactly zero. A positive lower bound on this matched-pin difference for almost every midpoint is therefore false, at any coupling. An upper envelope on the child can still exceed the parent by a positive amount. Row 2064 also reads a prescribed classical trace. These are distinct P4 questions. In the thin example with symmetric walls, (1), continuity and positive Haar density even force a negative value on another open set of midpoint pins.

**Attempt on an ordinary spatial period.** Already at $h=a$ the distinction in (4) can be located. With a flat child midpoint and flat starting walls, the temporal links in each half have weight proportional to $\exp(\beta\sum_{r,i}\operatorname{Re}(\tau_{r+i}\tau_r^{-1}))$. This follows by substituting the pinned spatial links in the time–space plaquettes. For an electric bond put $U_r=\tau_{r+s}\tau_r^{-1}$, up to a common orientation convention. Direct differentiation gives the reduced flat-child stiffness
$$
 \frac{\beta}{n_3}\sum_r\mathbb E\operatorname{Re}U_r
 -\frac{\beta^2}{n_3}\operatorname{Var}
       \left(\sum_r\operatorname{Re}(H U_r)\right), \tag{5}
$$
where $n_3$ counts the spatial sites. For the parent the one-link argument still bounds each mean electric plaquette by $\sqrt{1+1/(16\beta^2)}-1/(4\beta)$ when each middle link occurs once per incident plaquette. At one-link period $U_r=1$ identically. On an ordinary period the first expectation in (5) and the current variance have to be paid. When all three spatial periods are at least two, the *same* bound applies to the mean of each bond in the direct term of (5). Condition on all temporal spins except $\tau_r$ in the child spin law. Its six incident spatial bonds give a linear tilt of length at most $6\beta$, and its specified bond is a unit linear test. Apply the one-link argument again and subtract the nonnegative variance in (5). Thus even an exact value of (5) combined only with this parent cap cannot certify a positive decrement. A sharper estimate must use the difference of responses. At greater $h/a$ both terms are responses of interacting half slabs. This is where the proof of (1) stops.

## A bound on ordinary four-dimensional slabs

**PROVED.** On the elementary doubling $a\mapsto2a$, take electric period at least three links and transverse periods at least two. Give the plaquettes coupling $\beta>0$. The outer electric links start at one and the transverse walls may be rough. In the parent, every time–electric plaquette $p$ at a wall satisfies
$$
 \mathbb E[x_p\mid\text{all links outside its three free edges}]
 \ \le\ \sqrt{\frac{8\beta}{8\beta+9}}. \tag{5a}
$$
Consequently $\mathcal H_{2a}^{\rm red}\le\beta\sqrt{8\beta/(8\beta+9)}$ with the actual, unconditioned parent law. For $\beta\ge1$ the resulting reduction from the bare value $\beta$ exceeds $3/10$. This bounds one cost in the ordinary geometry. It supplies no lower bound on the ordinary child stiffness (5).

**Proof.** Orient the three free links along the boundary of the plaquette. Absorb the fixed fourth link in the first or last variable. Call the resulting group variables $U_1,U_2,U_3$. Inversions and fixed translations preserve Haar. The target plaquette is $x_p=\operatorname{Re}(U_1U_2U_3)$. Each remaining plaquette meets at most one selected edge, with a single occurrence. In fact the two temporal links can share only the strip across their $s$-edge. The period of at least three excludes a second strip on the other side. A spatial edge and either temporal edge fix their single time–space square. The transverse periods exclude a spatial self-neighbour. Each selected edge has at most five *other* incident plaquettes. The conditional law therefore has exponent
$$
 \beta\operatorname{Re}(U_1U_2U_3)+\sum_{i=1}^3 v_i\cdot U_i,\qquad
 t_i=|v_i|\le5\beta .
$$
All $v_i$ can depend on the exterior. No alignment is assumed.

Here is the estimate for any number $k$ of such independent one-link factors before adding the product interaction. Let $f(q)$ be the Haar density of $q=U_1\cdots U_k$ with unnormalized product weight $\exp(\sum_i v_i\cdot U_i)$. For a unit imaginary generator $H$, let $D_H$ differentiate $q\mapsto e^{EH}q$. For any real $d_i$ with $\sum_i d_i=1$,
$$
   -D_H^2\log f(q)\ \le\ \sum_i t_i d_i^2. \tag{5b}
$$
To see the full conditional normalizer, introduce prefixes $P_i=U_1\cdots U_i$, $P_0=1$. Successive left translations give product Haar on $P_1,\ldots,P_k$. Set $P_k=q$ and integrate all shorter prefixes. In evaluating $f(e^{EH}q)$ move $P_i$ by left multiplication by $\exp((d_1+\cdots+d_i)EH)$. Each free prefix still has Haar measure. Now $U_i(E)=P_{i-1}^{-1}\exp(d_iEH)P_i$. The direct second derivative of its exponent term is $-d_i^2 v_i\cdot U_i$. Subtracting the conditional score variance in the negative log Hessian proves (5b). Its best right side is $\gamma=(\sum_i1/t_i)^{-1}$ if every $t_i>0$, by weighted Cauchy–Schwarz and $d_i=\gamma/t_i$. If some $t_i=0$, put the whole move on that factor and use $\gamma=0$. The prefix argument also holds on a compact Lie group for factors with upper negative-log curvature bounds $t_i$ in all unit translated directions of a bi-invariant metric.

For the true conditional product law write $p(q)\propto e^{\beta x}f(q)$, $x=\operatorname{Re}q$, $m=\mathbb E_p x$. With the three standard unit imaginary generators $e_j$, put $y_j=(\operatorname{Im}q)_j$. Then $D_{e_j}^2 x=-x$ and $D_{e_j} y_j=x$, by quaternion multiplication. Haar invariance gives $\int D_{e_j}F\,dq=0$ for smooth $F$. Apply it first to $pD_{e_j}\log p$, then to $p y_j$. Together with (5b) this gives
$$
 \mathbb E_p (D_{e_j}\log p)^2\le\beta m+\gamma,\qquad
 m=-\mathbb E_p(y_jD_{e_j}\log p).
$$
Sum the second identity and use Cauchy–Schwarz on the three-component vectors. Since $\sum y_j^2=1-x^2$,
$$
 3m^2\le(\beta m+\gamma)(1-\mathbb E_p x^2)
       \le(\beta+\gamma)(1-m^2).
$$
The preceding Fisher bound ensures $\beta m+\gamma\ge0$. Taking $d_i=1/3$ gives $\gamma\le5\beta/3$, hence (5a). The only remaining moving outer terms are the time–electric plaquettes. Their second derivatives are $-\alpha^2 x_p$. Subtracting the parent variance proves the stated bound on $\mathcal H_{2a}^{\rm red}$. Rationalization shows the deficit is
$$
 \beta\left(1-\sqrt{8\beta/(8\beta+9)}\right)
 =\frac9{8+9/\beta+\sqrt{8(8+9/\beta)}} .
$$
It increases with $\beta$ and is at least $1-\sqrt{8/17}>3/10$ for $\beta\ge1$, since $800<833$. The local plaquette bound applies at greater slab heights as well whenever the three chosen edges remain free and other observations only read the exterior. The normalized full step at those heights includes their different wall speed, the other face responses and the child subtraction.

**PROVED, all ordinary spatial periods and the bare entry.** The period-two case has a second time–electric plaquette containing the two selected temporal links, with the other electric-direction edge fixed in the conditional integral. Denote the two temporal positions in the three-edge path by 1 and 3. Each other occurrence is still single. Use the prefix proof on the entire exterior weight with the target plaquette removed. The direct curvature of a term with both temporal links is bounded by its strength times $(|d_1|+|d_3|)^2$, by differentiating the product of the two unit-speed-scaled rotations. Thus for arbitrary plaquette strengths in $[0,b]$, the price for the exterior is at most $b[5\sum_i d_i^2+2|d_1d_3|]$. The same bound covers the period-at-least-three case. Taking $d_1=d_3=5/16$, $d_2=3/8$, gives $15b/8$. If the target strength is $s\le b$, repeat the proof of (5a) with $\beta m+\gamma$ replaced by $s m+15b/8$. Every mean is at most $\sqrt{23b/(23b+24)}$.

In particular take flat outer walls, all three spatial periods at least two, and $b\ge1$. The outer spatial plaquettes stay flat under the homogeneous Cartan move, so the full and reduced stiffnesses agree. Each child time–electric plaquette has direct cost at most its strength times $\alpha^2$ and the midpoint is fixed. For every child midpoint pin, the incoming ceiling $b$ is valid. For the ordinary parent we have the cutoff-independent implication at this bare step
$$
 \mathcal H_a(w)\le b\quad\hbox{for every }w,\qquad
 \mathcal H_{2a}\le b\sqrt{\frac{23b}{23b+24}}
        < b-\frac3{10}< b-g_1\log2 . \tag{5c}
$$
Indeed $b(1-\sqrt{23b/(23b+24)})$ equals $24/[23+24/b+\sqrt{23(23+24/b)}]$, increasing for $b>0$. At $b=1$ it exceeds $3/10$ because $2300<2303$. Also $g_1\log2<77/270<3/10$ by the proof of (1). No estimate of the Wilson probability of a midpoint is used. All remaining links and the entire parent variance are accounted for in this upper bound. Its reference is the **bare ceiling** $b$. An incoming running ceiling $x<b$ requires a new bound with $x$ on the right. Row 1383 already explains why a one-time saving against a bare reference cannot be iterated. Equation (1) is the separate result for a difference of *two measured stiffnesses*.

## A compact boundary space for the interacting integral

**PROVED.** On a finite slab with periodic spatial directions and full pinned outer tangential links, one can represent every internal face by independent SU(2) Haar coordinates *for the reference volume*. Each physical transverse Fourier component at the homogeneous background has one group coordinate per independent real mode and polarization. Keeping a subset of these coordinates defines a smooth marginal at **every** pin, including rough pins. Moving a constant electric background changes just one type of coordinate. The same construction at all heights makes sewing an exact Haar integral. The Wilson density in these variables is generally coupled.

Here and below $s$ is the electric spatial direction and $y$ runs over the two transverse directions. Use the disk and aligned heights of row 2064. Fix the transverse tree, root, Fourier basis and coordinate maps at each spatial mesh before looking at any Wilson weights. For example, order edges and frequencies lexicographically and always take the first available nonzero pivot. This chooses a nonlinear completion of the boundary tangents in row 2064.

**A group change of variables.** Identify SU(2) with unit quaternions. Write $v^\circ$ for the imaginary part. For imaginary $x$ set
$$
 C(x)=(1+x/2)(1-x/2)^{-1}.
$$
The squared norm of $1-x/2$ is $1+|x|^2/4$. Thus $C$ is rational with no real pole, commutes with conjugation, has unit norm, and $C(x)=1+x+O(|x|^2)$. The update $v_i\gets C(c v_j^\circ)v_i$ for $i\ne j$ and its inverse preserve product Haar by integrating $v_i$ first. Its derivative at the identity adds $cX_j$ to $X_i$. Permutations of coordinates also preserve Haar. These operations realize any nonsingular real mode matrix up to constant row scaling. Indeed, row additions, swaps and scalings reduce an invertible matrix to the identity by pivot elimination. In the reverse factorization, move each diagonal scaling to the output end by rescaling shear coefficients and permuting its entries. Omit the final diagonal. This preserves the kernel for every selected set of rows. Record the nonzero scalings as the units of the tangent variables. Algebraic input matrices give algebraic coefficients. The maps and their inverses are global.

**Transverse links.** At each $(t,s)$ transport to one root along a fixed transverse spanning tree. In this frame the tree links are one. Each chord is a freely variable group element. To check the volume formula, keep the original tree edge variables as additional coordinates. With them fixed, changing the other links by their two endpoint transports preserves each Haar measure. Gauge invariance removes the tree variables from the action when the temporal and $s$-links are transformed too. With full outer pins, make these changes at internal sites and transform the incident links consistently. Keep the root frame as the convention for colour on each section.

Let $d$ be the forward difference on the connected transverse graph, $d^*$ its transpose with counting measure. Extend the chord links $u$ by one on the tree. Set
$$
 \xi=(d^*d)^{-1}_{0}d^*u^\circ,\qquad k_y=C(\xi_y-\xi_0),
$$
where the inverse acts on mean-zero functions. The right side of the equation for $\xi$ has mean zero. The identity $\langle f,d^*df\rangle=\|df\|^2$ gives the inverse there. Use $k_y$ as one more change of frame, acting on a link from $y$ to $y'$ by $u\mapsto k_y u k_{y'}^{-1}$. Its derivative on transverse links at one is $P=1-d(d^*d)^{-1}_{0}d^*$. On tangent fields zero on the tree, $P$ is a bijection onto divergence-free fields. A gradient zero on the tree is zero. Conversely one can subtract a gradient from any field to kill its tree entries, and $P$ kills that gradient. For storage apply the preceding group changes to the *original chords*. Use as rows the real Fourier coefficients of $P$ on the tree-zero space in a basis of its image. This construction gives an explicit inverse on the whole group. Its derivative reads those coefficients up to their fixed units. Keep entire conjugate frequency pairs. On a rectangular torus one may use real algebraic basis matrices by using roots of unity and solving linear equations in each frequency space.

**Links along $s$.** Express them in the corrected endpoint frames. At fixed $(t,s)$ call them $g_y$. Let $m$ count the transverse sites and let $0$ be the root. Set
$$
 v_y=g_0^{-1}g_y\quad(y\ne0),\qquad
 b=g_0 C\!\left(m^{-1}\sum_{y\ne0}v_y^\circ\right).
$$
First form the differences with $g_0$ held fixed. Then right-multiply $g_0$ with the differences held fixed. This proves the product Haar formula and gives the inverse. At $g_y=B\exp X_y$, $b=B(1+\bar X)+O(\|X\|^2)$ and $v_y=1+X_y-X_0+O(\|X\|^2)$. Apply group changes to the differences alone with the matrix taking $X_y-X_0$ to the nonconstant real Fourier coefficients of $X$. This matrix is invertible because a field with zero nonconstant coefficients is constant. Common left multiplication of the $g_y$ changes only $b$ at *every* configuration. A root gauge change at either end transforms $b$ as a link and the difference modes by conjugation at the far end. The transverse chord maps commute with root conjugation. A prescribed root frame therefore suffices. A colour test transforms with the frame.

**Sewing and the Gaussian comparison.** Keep $b$ and the low transverse coordinates on each selected internal face. A parent drops whole planes and more coordinates on each remaining plane. Integrating the deleted coordinates is Fubini with product Haar, with the entire inherited weight present. The marginal is positive and smooth at every pin since a positive smooth density on a compact product is integrated over a fixed compact factor. The conditional density is the ratio of the two marginals. It includes correlations between momenta and between faces. The coordinate-volume loss is zero.

At $g_y=B$, all difference modes equal one and $b=B$ for every constant $B$. The root subtraction in $k_y$ fixes a possible zero-mode error. On an already divergence-free perturbation let $\chi$ be the infinitesimal tree gauge, with $\chi_0=0$. The tree field is $X-d\chi$, so $\xi=-\chi+\bar\chi$ and $\xi-\xi_0=-\chi$. The two changes of frame cancel at every $y$, including on the $s$-links at both endpoints. Thus physical nonconstant modes create no spurious constant tangent. For a general input the transverse derivative is the Coulomb projection with its induced endpoint action on the $s$-links. At nonzero transverse momentum this gives precisely the retained and released tangent spaces of row 2064. To check the volume factor, order transverse coordinates first and $s$-coordinates second. The linear change *from the Coulomb representative* reads fixed Fourier rows on each diagonal block. Its units are independent of the electric field $E$. The changes of $s$-links induced by putting the transverse links in that frame are already in the representative. A residual frame constant in $y$ changes only the zero mode at the homogeneous field. Left translation identifies the tangent volume at $b=B$ with that at one. The background is stationary on the internal links, since opposite electric plaquettes have equal force and the spatial plaquettes are flat. The second derivative of any internal coordinate thus multiplies zero in the action Hessian. In the raw Gaussian integral with linearized constraints, a constant nonsingular row scaling changes the density by an $E$-independent factor. This proves equality of the constrained Gaussian $E$-Hessians for the nonzero transverse modes, with the identical outer data. Use row 2064's common zero-sector prescription and spatial-density limit for its comparison. The finite-coupling Wilson integral keeps the actual zero modes. This proves closure under marginalization as measures. Bounds on the strengths and roughness of the measures produced by P1 remain open.

## A paid approximation for the full Wilson Hessian

**PROVED.** At each finite regulator one can bound the loss from cutting off the plaquette expansion in the *normalized net step*, uniformly over the actual pins. This does not require a lower probability bound for a pin. It leaves a signed, finite integral to bound. In particular it does not estimate the difference between the interacting law and the Gaussian.

Choose either level. For a pin $w$, reconstruct the microscopic configuration from $w$ and the remaining Haar variables $u$. Move the retained electric means by left multiplication as above. One may extend the move to additional means in the integral because their Haar volume is preserved. Let $\theta_e=a(t-t_0)$ on a moved $s$-link and zero on a fixed link. The source on the raw link is a rotation at speed $|\theta_e|$ about a frame that depends only on unchanged transverse links. This follows from the inverse mean and difference map. It also holds for an inverse link by unitary invariance. Put $A(E)=\sum_p\beta_p x_p(E)$, summing over plaquettes $p$. Take $0\le\beta_p\le\beta_{\max}$. Write $X=A'(0)$ and $Y=A''(0)$. For a plaquette $p$ let $b_p$ sum $|\theta_e|$ over its link occurrences, counting repeats. The first and second derivatives of a unit quaternion rotation have norms $|\theta_e|$ and $\theta_e^2$. The product rule and multiplicativity of the norm give
$$
 |X|\le B_1=\sum_p\beta_p b_p,\qquad |Y|\le B_2=\sum_p\beta_p b_p^2.
$$
In these coordinates the exact stiffness at this pin is $(-\mathbb E Y-\operatorname{Var}X)/N$, for the prescribed normalization $N>0$. Any term supported only on the pin is included. A change of variables on the unobserved coordinates fixing the pin curve preserves its integral for every $E$.

Let $P_0$ count the plaquettes. At zero source replace each shifted weight $e^v$, $v=\beta_p(1+x_p)$, by $T_{m-1}(v)=\sum_{k=0}^{m-1}v^k/k!$. Use this product to form the three normalized moments of $Y,X,X^2$. **Keep the original marks $X,Y$.** This approximates the Wilson Hessian without differentiating a truncated weight. For an integer $m\ge\max(1,12\beta_{\max})$, the relative omitted mass of each factor is at most $2^{-m}$. Indeed the exponential Taylor remainder divided by $e^v$ is at most $v^m/m!$. Integrating $\log s$ from $1$ to $m$ gives $m!\ge(m/e)^m$, and $e<3$ by comparing $1/k!$ with $2^{1-k}$ for $k\ge2$, strictly for $k\ge3$. Thus $ev/m\le1/2$.

Pointwise the truncated product is below the Wilson product and loses at most a fraction $\rho=P_0\,2^{-m}$, by the product inequality $\prod_i(1-d_i)\ge1-\sum_i d_i$ for $d_i\in[0,1]$. Take $\rho<1$. After conditioning on *any* pin, the true probability is a mixture with weight at least $1-\rho$ on the normalized truncated probability. Subtract the two positive unnormalized densities to see this. Expectations of any real test then differ by at most $\rho$ times its range. The range of $Y$ is at most $2B_2$. For the variance use $\operatorname{Var}X=\min_{|c|\le B_1}\mathbb E(X-c)^2$. At every such $c$ the test lies in $[0,4B_1^2]$. The two minima therefore differ by at most $4\rho B_1^2$. With tildes for the three-moment approximation this proves
$$
 |\mathcal H-\widetilde{\mathcal H}|
       \le \frac{P_0\,2^{-m}}{N}(2B_2+4B_1^2). \tag{6}
$$
For two levels add their two bounds. In particular each may be made at most $g_1\log L/264$ by choosing $m$ at that mesh from (6). The total allowance $g_1\log L/132$ is then independent of mesh, face volume and pin when (6) is applied with a known positive lower bound for $N$ on those pins. For the volume normalization $N=V$ it is known exactly. The required degree and work can grow with the cutoff. This price pays only for Taylor truncation.

**How to certify the remaining finite integrals.** For algebraic pins, algebraic move data and algebraic couplings the integrands of all four unnormalized moments (including mass) are rational functions of unit quaternions with algebraic coefficients. Keep an enclosing interval if a coupling is specified only within one. The pin map, its inverse and the rotation jets at zero use rational operations. Positive lower bounds for all denominators follow by induction. For $x=P/Q$, $Q\ge d>0$ and $P$ imaginary, the Cayley denominator is $4Q^2+|P|^2\ge4d^2$. Sums and products can use products of already positive denominators. Upper bounds come from sums of absolute polynomial coefficients on the unit cube. Thus for a denominator $d\le Q\le D$, a polynomial reciprocal of $k$ terms,
$$
 D^{-1}\sum_{j=0}^{k-1}(1-Q/D)^j,
$$
has uniform error at most $d^{-1}(1-d/D)^k$. Multiply by the bound for its numerator. The shifted truncated mass is at least one before taking any reciprocal of an integral.

Integrate each polynomial term with product Haar. A monomial on one sphere is zero if any coordinate power is odd. For even powers $2r_i$, with $r=\sum_{i=0}^3 r_i$, its normalized integral is $\prod_i(2r_i-1)!!/[4\cdot6\cdots(2r+2)]$, using empty products equal to one. To verify the formula, use a four-coordinate density proportional to $\exp(-|x|^2/2)$. One-coordinate integration by parts supplies each double factorial. Polar coordinates separate angle from radius. Radial integration by parts multiplies the previous even radial moment by $4+2(r-1)$. This gives the denominator. Refining the geometric remainder gives arbitrarily narrow enclosures of the normalized response on a specified finite slab. These hand bounds specify a finite calculation. No such calculation of a full-size physical slab is counted here. A finite enclosure becomes computational proof only after its arithmetic, error bounds and input enclosures have been replayed in Lean.

## Finite check and trusted base

**ARGUED, diagnostic.** On an ordinary period of at least three, take the three free edges of (5a), set all exterior links to one and set $\beta=1$. Then $v_i=5$ in the real quaternion direction for all three edges. The exact-rational program encloses this particular mean strictly between $514/1000$ and $519/1000$. The program integrates one conditional law by character convolution, independently of the Fisher inequality. No reported theorem depends on the program output.

In the basis $\chi_j(\cos t)=\sin((j+1)t)/\sin t$, one has $2x\chi_j=\chi_{j-1}+\chi_{j+1}$ with $\chi_{-1}=0$. The characters are orthonormal by the Haar angle density $2\sin^2t/\pi$. The one-bond convolution is the one in the Sussman–Alpoge outline, GL3, lines 2195–2215. For finite polynomials the product rule needed here has a direct check. At angles $\theta,\phi$ the real part of $qv^{-1}$ is $a+bu$, where $a=\cos\theta\cos\phi$, $b=\sin\theta\sin\phi$, and $u$ is the dot product with a uniform direction on the two-sphere. A band of height $du$ has area $2\pi\,du$, so $u$ is uniform on $[-1,1]$. Integrate $\chi_j(a+bu)$ using the primitive $T_{j+1}/(j+1)$, $T_k(\cos t)=\cos(kt)$. Its endpoint difference gives $\chi_j(\cos\theta)\chi_j(\cos\phi)/(j+1)$, also at $b=0$ by continuity. Thus convolution of three identical central factors having coefficients $A_j$ has coefficients $A_j^3/(j+1)^2$.

Use Taylor degree 31 in the shifted weights. Let $A_j$ and $B_j$ be the character coefficients for strengths five and one, scaled in each polynomial by the common $2^{31}31!$. Put $w_j=A_j^3[32!/(j+1)]^2$. The mean for these weights is
$$
 \frac{\sum_{j=0}^{31}w_j(B_{j-1}+B_{j+1})}
      {2\sum_{j=0}^{31}w_j B_j},
$$
with missing coefficients zero. At degree $d$ the scaled Taylor polynomial equals $2d$ times the previous scaled sum plus $[2s(1+x)]^d$ for strength $s$. This gives the two small integer recurrences used in the scripts. By the Taylor and mixture argument of (6), the true mean differs by at most $2(3\cdot10^{32}+2^{32})/32!$. The mark has range two. No raw samples are involved.

Run `sh ym4d-p4-slab/replay.sh` from the lane. The Python check passed using integer and rational arithmetic. The wrapper then stopped because Lean 4.36.0 was unavailable in the checkout environment. `ym4d-p4-slab/SlabP4.lean` supplies typed, closed comparisons for the finite calculation and constants. Its intended trusted base is the Lean 4.36.0 kernel with Init, using kernel reduction only. It prints the axioms on replay. The analytic estimates are hand proofs. No kernel result or independent review is claimed here. `ym4d-p4-slab/replay.txt` records the local run.

## The missing estimate and the consumer

**GUESSED, open.** Fix the calibrated Wilson sequence, an allowed dilation $L>1$, the filter, electric moves, and the positive additive P2 normalizations. Before refining the cutoff, fix a seed tolerance $\delta$ with strict room below $(q-1)/81$, $q\ge256$, and the admissibility rule of C12. A reference side must have $N_*=n_0L^{K_*}$ with $n_0>0$ even, fixed before the finer cutoffs. Here $N_*$ is a side in lattice units, distinct from the move normalization $N$ above.

Equation (7) restates the missing P4 lemma. There must be $\eta>0$ and $K_0$, independent of mesh, such that for every required calibrated $K\ge K_0$, every aligned step $R\mapsto LR$ from the specified start up to first exit, every propagated ceiling $x$ prior to exit, and every parent in the class initialized by P3 and reached by P1, the following implication holds. A propagated bound $H\le xN$ on its child class must give
$$
 H_{\rm parent}/N_{\rm parent}+\ell_{\rm step}
    \ \le\ x-(2/3+\eta)g_1\log L. \tag{7}
$$
Here $H$ is the unnormalized full free-energy Hessian along the prescribed pin curve. $\ell_{\rm step}\ge0$ is the total *additional* loss per unit parent normalization for restricting the class, discarding events, changing normalization or comparing geometries. Each such loss needs an upper bound. If all are accounted for inside $H$ and $x$, set it to zero. If using the version requiring strengths throughout $[0,\beta_K]$, the same constants must cover the strengths P6 calls for. For an annealed class the premise and conclusion must use its inherited Wilson weights, with the mass and response of discarded events charged. The supremum implication (7) can hold without a positive matched-pin increment at each child.

One exact version of the missing test on just the reflected one-parent geometry and the prescribed classical pin $w_0$ is
$$
 \frac{2}{V}\{\mathbb E_\mu[J\mid w_0]-\mathbb E_\mu J\}
     \ \ge\ (2/3+\eta)g_1\log2+\ell_{\rm step}
$$
uniformly in those $K,R$ at $L=2$. This is exactly that pin comparison by (4). Writing it or evaluating (6) at successively finer single cutoffs does not prove it. Equation (1) pays it for a microscopic one-link electric circle, at central midpoint and with the volume normalization, in the absence of extra class losses. Its lower bound uses the equality of the two temporal transporters in each electric plaquette. Equation (5) identifies the additional term when that constraint is removed. For rough parent traces even the reflected two-half symmetry need not hold. Global coordinates pay the seam-volume issue, but no bound here pays the interacting curvature on those backgrounds.

**ARGUED, conditional use.** This stiffness differs from the cubic defect. To feed form A, P3 must start the very class propagated by P1, with P2 controlling its normalizations. A gain rate $c>(2/3)g_1$ would give a size exponent $1/c<3/(2g_1)$ if the start costs at most $\beta_K+O(1)$ and the exit level and size factor are fixed. Indeed at most $\lceil(\beta_K+O(1)-x_{\rm exit})/(c\log L)\rceil$ such decrements are required. M4 must then bound the actual untwisted cubic defect $\Phi=q^4\log Z(N_*^4)-\log Z((qN_*)^4)$ by the reference seed tolerance (for example $\delta/2$) at an admissible exit side. The partition functions in this expression have the same calibrated coupling. M2b with Theorem T, rows 1332/1335, would carry that defect to the finer cutoffs with strict room remaining, on the C12 side. Theorem CUB needs the good indices frequently on its chosen sequence for ExpClusters, as fixed by row 2048, `library/gap-crux-skeleton-combined.md` §0a, corrections C6, C12 and C15. Neither the exit nor the carry follows from a bound on slab stiffness alone.

## Summary

**PROVED.** On an ordinary flat-wall slab of height $2a$ with all spatial periods at least two, every child midpoint has stiffness at most the bare ceiling $b$. For $b\ge1$ and arbitrary plaquette strengths in $[0,b]$, the parent has stiffness below $b-3/10$. The estimate shares the variation of an actual wall plaquette over three links. It holds at every exterior field. On a one-link electric circle, the difference of the two stiffnesses themselves exceeds $(3/4)g_1\log2$ for every $\beta\ge1$, with actual transverse Wilson interactions and an explicit rough-pin allowance. The finite-source inequality (1a) gives the same sign at the identity electric midpoint.

The compact coordinates give exact sewing of the full joint boundary measure. The reflected midpoint identity (4) identifies the missing ordinary-scale comparison as a contrast of one-wall curvatures. Its average over the midpoint vanishes. The upper bound (5c) spends the bare ceiling once. I have no estimate that starts from the lower running ceiling at the next step and retains the margin through the calibrated band. P1 strength control, P2/P3 on the reached class, M4 and M2b remain necessary for this route to the cubic consumer. The fixed-exterior rational diagnostic passed locally. Lean replay is pending.

RESULT: Row 2067, partial. An ordinary flat-wall Wilson slab saves more than 3/10 against the bare stiffness ceiling in one elementary doubling for b >= 1. On a one-link electric circle at the identity electric midpoint, the net gain exceeds (3/4) g_1 log 2 in the a-to-2a step for beta >= 1. A cutoff-uniform gain from one running stiffness to the next on ordinary calibrated slabs, the cubic seed and the mass gap remain open.
