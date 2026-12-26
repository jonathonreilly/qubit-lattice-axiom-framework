# A shrinking Wilson curvature difference and the ambiguity of leading logarithmic running

26 December 2026 UTC. OpenAI/gpt-6.3-astra/max gap-20261226-206b. Working supplement to [the point test](matching206b.md) at 05061e9e4680d3020c3b750010f38170bfee39c5. No empirical inputs. Under the stated Wilson hypotheses the first result gives a nonzero **gapless** point match on a separate power trajectory. The second shows why even the leading coefficient of logarithmic running does not single out a gapped match if the dyadic upper holds there. Neither determines the interacting trajectory.

## 1. A dyadic upper on a power trajectory

Use the same jointly ergodic volume-first laws for ordinary four-dimensional isotropic pure SU(2) as in [the point test §1](matching206b.md), probability Haar, exponent $\beta$ times the sum of half traces. Import the face and rectangle second norms of [MA53 §3](match53.md) on these stationary Gibbs laws, the axial and swap inputs of [vacuum205b](vacuum205b.md), and the local cube, Haar differentiation and Green estimates of [W10.2–5](ward10.md). Every link variation below is inside a finite box with a larger free margin, conditional on the remaining links. There is no derivative of a phase selector. Write $\lambda=\sqrt\beta$.

At a vertex $x$ let $B(x)$ be $\lambda/4$ times the sum over $a,b=\pm1$ of $ab$ times the imaginary holonomy of the square based at $x$ with successive steps $a e_1,b e_2,-a e_1,-b e_2$. Write $U_{x,y}$ for the straight path on axis 3. With $d\ge1$ an integer use the reading
$$
 X_d(x)=\operatorname{Ad}(U_{x,x+de_3})B(x+de_3)
        -\operatorname{Ad}(U_{x,x-de_3})B(x-de_3),\qquad
 F_d(x)=\operatorname{sinc}|X_d(x)| ,
$$
with $\operatorname{sinc}0=1$. It is the average of $e^{iq\cdot X_d}$ over a uniform unit color $q$. The conjugations give a common base. Each of the first two reflections changes the sign of the clover, and reflection 3 exchanges the terms. Thus $F_d$ is gauge invariant and even under every axial reflection. Use $f_d=F_d-EF_d$.

Let $m,\beta\to\infty$, $d=o(m)$, and assume
$$
              m^{12}\log^2(2\beta)=o(d^3\sqrt\beta).                \tag{6}
$$
In particular $d=1$ and $\beta=m^{24+\epsilon}$ work for every fixed $\epsilon>0$. The physical diameter of the reading shrinks. For each fixed $T>0$, $l=\lfloor Tm\rfloor$, and $i=0,1,2,3$, the axial returns are
$$
 E[f_d(0) f_d(le_i)]
   =\frac{e^{-v_d}}6\frac{16d^4}{\pi^4 l^{12}}
      (a_i^2+o(1)),\qquad
 (a_0,a_1,a_2,a_3)=(-4,8,8,20),\qquad 0\le v_d\le4.                \tag{7}
$$
Here $v_d$ is the one-color Gaussian variance specified below. Hence the largest axial return at $m$ is positive and the normalized maximum at $Tm$ tends to $T^{-12}$. In particular the dyadic test holds with $A=12,B=1$. The time return without permuting the axes is $T^{-12}/25$ after that normalization. The matched buffered space is nonzero with simple vacuum by the point test, and this time return gives zero positive edge. A positive wait gives a finite nonzero vector, with relative return ratio across any fixed further time tending to one as the prior wait grows.

### Comparing only two marks

For these separations the actual two-point covariance is
$$
 e^{-v_d}\left(\frac{\sinh k_d(le_i)}{k_d(le_i)}-1\right)
       +O\big(d\log^2(2\beta)/\lambda\big),                        \tag{8}
$$
with the quotient continued at zero. The lattice Fourier multiplier for $k_d$, on the principal four-cube with probability Haar, is
$$
 4\sin^2(dp_3)\cos^2(p_1/2)\cos^2(p_2/2)
 \frac{|e^{ip_1}-1|^2+|e^{ip_2}-1|^2}{\sum_{j=0}^3|e^{ip_j}-1|^2},
 \qquad v_d=k_d(0).                                                \tag{9}
$$
The additive error in (8) has to be smaller than the vanishing leading term in (7).

Here are the comparison details, modifying [MP112 §3](match112.md) for point differences and much longer paths. Take dyadic $R\in[\beta,2\beta)$, which dominates $l,d$ by (6). For one or both marks take a shifted dyadic tree on a box of side $16R$ containing the radius-$3R$ neighborhood of zero. For example use lower corner $-4R-J$ in each coordinate with independent $J$ uniform in $\{0,\ldots,4R-1\}$. Move along increasing axes between successive cell corners. Each path is monotone with no repeated edge. A neighboring pair in the interior has probability $O(1/s)$ of first joining at dyadic cell size $s$, since it crosses a boundary at pitch $s/2$. Upon canceling common prefixes, sorting the tails and the closing step costs $Cs/\lambda$ in second norm for the resulting loop chord. Indeed the sum of the square roots of run lengths is $O(\sqrt s)$ and each interchange of lengths $a,b$ costs $C\sqrt{ab}/\lambda$ by the rectangle bound, each original pair crossing at most once. Thus with $G_x$ the tree transport, $V_e=G_x U_e G_{x+e}^{-1}$ in direction notation, the grid mean of $\|1-V_e\|_2$ is $O(\log(2R)/\lambda)$.

Restrict the grid so each mark and its base lie in a single cell of dyadic side in $[128d,256d)$. This has probability bounded below by a union bound over both boxes and the four axes. The grid estimate persists. Move every plaquette to its positively oriented lower corner, reversing the cycle when necessary. The factor $ab$ compensates the sign exactly under the reversal. Replacing the connectors from the common base to these corners by the tree connectors costs $O(d/\lambda)$ in mean on each scaled vector. For this, cancel the common trunk, compare the two tails to the axis path with at most two extra sides, and sort as above. Multiply the resulting chord by twice the scaled plaquette magnitude and apply Cauchy with the face moment. A common rotation per mark leaves the color integral invariant. Thus in the common frame the deterministic scalar coefficients are the difference of two translates of the four-corner average of the positive 12 face. The averaging has Fourier modulus $|\cos(p_1/2)\cos(p_2/2)|$.

Fix the unit colors independently before integrating them. Write $f$ for the resulting one- or two-mark deterministic color coefficients, with $\|f\|_1\le4$. Take $h=\chi_R d_{\rm ext}^*\Delta^{-1}f$ and $b=\chi_R d_{\rm ext}\Delta^{-1}f$, where $d_{\rm ext}$ is the forward exterior derivative and $\chi_R$ the cutoff of W10. The same Green bounds applied separately around each mark give
$$
 \|h\|_1+\|b\|_1\le C d\log(2R),\qquad
 \|f-d_{\rm ext}h-d_{\rm ext}^*b\|_1\le Cd/R.
$$
Indeed the first Green differences have size $C(1+|x|)^{-3}$, costing $O(d)$ within $O(d)$ of each mark. Farther out the opposite signs give $Cd|x|^{-4}$ by second differences. Only a cutoff derivative on the outer annulus remains in the second estimate. On the support of $f$, the form $d_{\rm ext}h$ agrees with the exact projection of $f$ onto curls.

In the characteristic equation of W10, the action and cube errors per coefficient of $h,b$ are bounded by $C/\lambda$ plus a constant times the sum of the nearby $\|1-V_e\|_2$. These are the local products of a scaled face and a transport error in [W10.3–4 and the paragraph preceding W10.8](ward10.md). After grid averaging they cost $Cd\log^2(2R)/\lambda$. The Haar divergence costs $C\|h\|_1/\lambda$. In differentiating the test, the direct face error costs at most $C\|f\|_1\|h\|_\infty\log(2R)/\lambda$ after averaging. For the derivative of a tree path, bound the sum of $|h_e|$ along it by $\|h\|_1$ using the absence of repeated edges. The two differentiated conjugating factors give a commutator with the face, so their cost is $C\|f\|_1\|h\|_1/\lambda$ using the scaled face moment. Thus the scalar characteristic function at argument one differs, in grid mean absolute error, from $\exp(-\langle d_{\rm ext}h,f\rangle/2)$ by $O(d\log^2(2R)/\lambda+d/R)$ after integration of the first-order equation. Its coefficient is nonnegative and uniformly bounded by $\|f\|_1^2$. Nothing requires the entire tree holonomy to approach identity.

The projection symbol for a 12 face is the last fraction in (9), by taking wedge with the forward-difference vector and its adjoint. For two unit colors the characteristic exponent is $-v_d-k_d(le_i)q_1\cdot q_2$. The dot product is uniform on $[-1,1]$. For one color it is $-v_d/2$. Integrate and subtract the product of the two means, keeping the same error. This proves (8).

### Leading coefficient and surviving error

Let $K$ be the inverse transform of (9) without the first factor $4\sin^2(dp_3)$. For nonzero lattice $x$,
$$
 K(x)=K_0(x)+O(|x|^{-6}),\qquad
 K_0(x)=\pi^{-2}(|x|^{-4}-2(x_1^2+x_2^2)|x|^{-6}).
$$
The error after a unit centered second difference in coordinate 3 is $O(|x|^{-8})$. To see both statements subtract the leading symbol $(p_1^2+p_2^2)/|p|^2$ times a smooth cutoff equal to one near zero, supported inside the principal cube. On an annulus of radius $r$ about zero the remainder and its order-$j$ derivatives are $O_j(r^{2-j})$ by Taylor expansion, or $O_j(r^{4-j})$ after the difference multiplier. Summing the annular Fourier bounds $C_N r^{4+q}(1+r|x|)^{-N}$ with $q=2,4$ proves the errors as in W10. The uncut continuum symbol gives $-(\partial_1^2+\partial_2^2)(4\pi^2 |x|^2)^{-1}=K_0$ away from zero by the fundamental solution of the four-dimensional Laplacian, normalized by flux on the unit sphere. The complementary high-frequency symbol contributes rapid decay away from zero by the same annular integration by parts over $r\gtrsim1$, also after a unit spatial difference by translation.

Now $k_d(x)=2K(x)-K(x+2de_3)-K(x-2de_3)$. A centered second difference with step $2d$ is a triangular sum of unit second differences of total weight $4d^2$. Taylor expansion on $K_0$ therefore gives
$$
 k_d(le_i)=-4d^2\partial_3^2K_0(le_i)+O((d^2+d^4)l^{-8})
          =-\frac{4d^2 a_i}{\pi^2 l^6}+o(d^2l^{-6}).
$$
All four coefficients are nonzero. The bound $0\le v_d\le4$ follows from (9). The leading term in (8) is $e^{-v_d}k_d^2/6$, with relative error $O(k_d^2)$. The additive error divided by $d^4/l^{12}$ is $O_T(m^{12}\log^2(2\beta)/(d^3\sqrt\beta))=o(1)$ by (6). This proves (7).

For $d=1$ this reads an operator of fixed lattice support and needs a diverging normalization of order $m^6$. For $d\to\infty$ there is a choice $d=o(m)$ under $m^9\log^2(2\beta)=o(\sqrt\beta)$, by taking $d$ slightly smaller than $m$. The comparison does not address logarithmic running. For example there the displayed bound on the relative error diverges for every $d=o(m)$.

## 2. How close a gapless calibration can be

There is a different implication at $\beta_m\asymp\log m$. Assume **only** [the point test (2)](matching206b.md) on its indicated laws and nonzero denominators, with supports enclosed at stride $w_m=o(m)$. Then there are spacings $1/m'$ on a subsequence with
$$
 \frac{m'}m\longrightarrow0,\qquad
 \frac{\log m'}{\log m}\longrightarrow1,                            \tag{10}
$$
for which the same couplings, phases and readings, renormalized at $m'$ and including their axis permutations, have a nonzero simple-vacuum point completion with **no positive gap**. In particular if $\beta_m/\log m$ converges to a positive constant, it is the same constant on (10). This changes the physical units by a diverging factor. It does not refute a gap on the original finer prescription of the relation between coupling and spacing.

**Fixed-cutoff consequence suggested by the integrating lead.** Even just (2) at $k=1$ gives an upper bound on the centered lattice edge $g_{\rm lat}$ of the chosen infinite-volume law, before taking the point limit. On the maximizing axis the spectral representation implies
$$
 e^{(m-\lfloor m/2\rfloor)g_{\rm lat}}\le
       \frac{\max_i c_{m,i}(1/2)}{D_m},
 \qquad m g_{\rm lat}\le 2\log(B2^A)+o(1).
$$
Here $m$ is integer, and by permutations all the axial edges agree. The spectral measure belongs to the centered subspace since the raw mean vanishes. Thus a proposed lower $g_{\rm lat}\ge\gamma/m'$ for a fixed positive $\gamma$ on this same law and all slower growing cutoffs $m'$ with the same leading logarithm fails if $m'/m\to0$. This argument alone could pick up disappearing overlap. The next step instead produces a nonzero gapless match.

For integers $l>w_m$ let $D(l)$ be the largest of the four sign-corrected axial returns at that lattice separation, with the original reading held fixed. It is nonincreasing by positive transfer. Put $D_j=D(\lfloor 2^{-j}m\rfloor)$. By diagonal extraction choose $K\to\infty$ so slowly that $K=o(\log m)$, $2^K w_m=o(m)$, and $D_K/D_0\le 2^{(A+1)K}$ by (2), absorbing the fixed prefactor. The $K$ nonnegative increments of $\log_2 D_j$ thus sum to at most $(A+1)K$.

Set $H=16(A+1)$. At most $K/16$ starting indices have **some** following interval of increments with average exceeding $H$. Indeed greedily take the leftmost bad index, choose a witnessing interval, skip the starting indices it covers, and repeat. These intervals are disjoint and their total length is at most $K/16$. Reverse the order for intervals ending at the index. Hence a positive fraction of all indices $K/4\le j\le3K/4$ obey both
$$
 D_{j+k}/D_j\le2^{Hk},\qquad D_{j-k}/D_j\ge2^{-Hk}
$$
whenever the respective indices exist. Take $m'=\lfloor2^{-j}m\rfloor$. The first inequality gives the short dyadic upper at $m'$ with $B'=1$ and $A'=H$ since nested downward dyadic floors agree. The second gives a lower at each fixed late dyadic lag $2^k$ since $2^km'\le\lfloor2^{-(j-k)}m\rfloor$. This proves (10) and the point hypotheses on the same law. Match all four copies together. Their largest time return at each fixed $2^k$ is at least $2^{-Hk}$. A positive edge on their centered span would give an exponential upper on all four, a contradiction. At least one orientation is nonzero and detects arbitrarily low positive energies. The vacuum argument excludes a centered static component.

**Precision and heat.** Given *any* tolerance $r_m\to\infty$ one may also take $K=o(r_m)$. Then $\log m-\log m'=j\log2+o(1)$ tends to infinity more slowly than $r_m$. Even if $\beta_m=a\log m+b\log\log m+O(1)$ with $a>0$, the recalibration has the same displayed expansion through error $o(r_m)$, while the bounded remainder need not persist. A fixed multiplicative window on the inverse spacing excludes (10). For a fixed cutoff an estimate at period $P$ with factor $e^{-\gamma P/m}$ has exactly the factor $e^{-(\gamma m'/m)P/m'}$ in the other units. The exponent in those units can vanish. Recomputing a thermal test at $P'\sim C m'\log(s/m')$ also changes the periods used in the original test. No uniform exponent or transfer of a physical rate between these limits has been assumed. Only a claim with premises actually covering the recalibrations would be contradicted.

The same counting proof works on any dyadic interval if the total log loss is bounded by a constant times its length. For example at fixed large $\beta$ take the $d=1$ mark and start near $\beta^{1/25}$, where (7) controls every axis. A lower $D(M)\ge M^{-A_0}$ for a fixed $A_0$ at $M\asymp e^{c\beta}$ would supply many intermediate gapless matches at logarithmic running, using the middle half of that interval. No such lower follows from (8). At the actual calibrated endpoint one still needs a dyadic upper or another nonzero match, totality and a physical edge on the same sequence. A heat criterion purported to imply a positive edge for **all** calibrations with only the same leading logarithm must confront (10).

**Overlap and sources.** [WG65 §4](window65.md) has a bounded smeared mark with a power-eight tail. [MP112 §3](match112.md) uses a smooth compensated packet of physical width and estimates absolute errors for the fixed target. Here the point mark can have fixed lattice width, its unnormalized covariance vanishes at every positive separation, and the derivative of the tree is charged by the summable finite-box potential before comparing to the much smaller denominator. This is a separate control and does not extend the packet range of [MA56 §5](match56.md). For the scale selection compare the Pliss argument in José F. Alves, Christian Bonatti and Marcelo Viana, [§3, Lemma 3.1, pp. 15–16](https://w3.impa.br/~viana/out/mexpanding.pdf#page=15), inspected in the primary text. The finite interval count above uses weak bounds and both orders, with its own proof. Main searches for Pliss, hyperbolic times and dyadic counting returned no code hits. Open PR searches returned consolidation titles or none. [Finite diagnostics](matching206b-extra.py) only. Independent and formal review open.
