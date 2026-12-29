# WT261. A transported variation on the three Wilson cuts

29 December 2026 UTC. Use [CT260](triangle260.md) with its unchanged strong coupling and common outgoing links. Write $V=s^3$, $b\ge2$ and take $s,h$ even with $\min(s,h)\ge1024 R$, $R$ the dyadic ceiling of $b^{5/16}$. Use the ordinary isotropic four-dimensional SU(2) Wilson law, probability Haar, $H_q=b(1-\operatorname{Tr}U_q/2)$ on each face and both spatial half weights. Use [PW260 §1](power260.md), [CT260 §1](triangle260.md) and, for the sharper estimate, only the ordinary mean part of [DA33.1](divergence33.md), with its stated inputs. [Finite controls](ym261signed.py).

There are absolute $c,C>0$ and a common function $B_s(w)$ such that for $A=P,Q$, $0\le w\le c$,
$$
 \left|G_A(w)-B_s(w)+\frac{27Vw^3}{64b}\right|
 \le C\frac{Vw^3}{b}\big(\delta_b+w\big),\qquad
 \delta_b=b^{-5/8}\log^K(2b).                                      \tag{1}
$$
Here $K$ is a sufficiently large fixed power from DA33.1. Without that mean input, replace $\delta_b$ by $1$. In particular the common part through **all orders** on this disk costs no signed error. On [UV235 §1](outside235.md) with $s=6h$, $h/m$ tending to a positive constant, the signed cost vanishes through
$w=o((b^{13/8}/(V\log^K(2b)))^{1/3})$ and is $O(\epsilon^3)+o(1)$ at $\epsilon$ times this scale. The old scale was $(b/V)^{1/3}$. The path and the two ordinary endpoints remain exactly those of CT260.

## 1. A local remainder relative to flat links

Freeze the links and let $L(w)=\log E_k e^{wU_{\bar A}}$ on the CT260 orbit. Define $B_s$ by this log when all $L_i,X_i$ there are identity. Reversing the three-cycle only relabels rows. Write $c_{i,e}=\operatorname{Tr}U_{i,e}/2$ for the three **correct** temporal faces at $e$ and put
$$
 D=\sum_e(1-\prod_i c_{i,e}),\qquad
 J=\sum_{q\in\mathcal C} H_q ,
$$
where $\mathcal C$ contains those temporal layers and the spatial faces of their incoming rows. Then
$$
 \left|L(w)-B_s(w)+\frac{w^3}{16}D\right|
 \le C w^4 J/b+C V w^4 2^{-s/16}.                                   \tag{2}
$$

To prove this, telescope the log by deleting one wrong term at a time in a fixed order on the induced sets of CT260 §1. Each log ratio has modulus bounded by an absolute constant on an absolute complex disk, also when every $L_i,X_i$ is a quaternion with complex coordinates of modulus at most two. Indeed extend conjugation of quaternions by changing the three signs, extend the dot bilinearly and keep rotations real. Each wrong term is still bounded by an absolute constant. In the connected-component recursion of CT260 only the constant in $|g_i|\le C|w|$ changes. Thus each degree-$n$ coefficient is bounded by $C_1^n$ uniformly in the volume.

Such a coefficient depends only on terms within graph distance $n-1$ of the deleted one. Give the terms separate scalar variables. A monomial missing the deleted term cancels. A disconnected support has zero coefficient in the log since, setting all other variables to zero, the expectation factors over the components. Returning to a common variable proves the localization. This argument does not sum an absolute bound over ordered cumulants.

For $4\le n<s/16$ this neighborhood fits in a nonwrapping spatial box of radius $2n$. Gauge the three $X_i$ independently to coordinate trees there, transforming the corresponding $L_i$ by the same endpoint changes. Right invariance of the rotations leaves each ratio unchanged. Each framed $X_i$ link differs from identity by at most the sum of plaquette chords on a filling in this box. Indeed commute a last step through the later coordinate segments of the tree path, then cancel retracings. The corresponding $L_i$ costs just one additional correct temporal chord. The sum of squared deviations on the neighborhood is therefore bounded by a polynomial in $n$ times the sum of $H_q/b$ in the enlarged patch.

The coefficient is invariant under simultaneous quaternion conjugation, so its derivative at identity vanishes on every imaginary direction. Each real deviation of a unit quaternion is quadratic in its chord. Cauchy on the coordinate polydisk bounds all first and second partials along the real segment from identity by $C_2^n$, since coordinates on the segment have modulus at most one. Taylor and Cauchy–Schwarz thus bound the difference from the flat coefficient by $C_3^n$ times the patch sum. Each face is charged by only polynomially many such neighborhoods at order $n$. For all $n\ge s/16$ retain the uniform $2 C_1^n$ per difference without any filling. On shrinking $c$, the two geometric series give (2), using [CT260 (2)](triangle260.md) through degree three. In particular the possibly winding terms have not been treated as flat.

## 2. The tilted product of three traces

Let $E_0$ denote the ordinary normalized law of geometry $A$ and use $E_t$ for its tilt by $e^{-tD}$, $0\le t\le1$. The required estimate is
$$
 \frac{27}4-C\frac{\log(2b)}b\ \le\ \frac bV E_tD
 \ \le\ \frac{27}4+C\delta_b .                                     \tag{3}
$$
For the upper, $E_tD$ decreases by its variance and $D\le\sum_{i,e}(1-c_{i,e})$. Apply DA33.1 to the $9V$ faces on the ordinary tori of periods $h,3h$ or $2h,2h$. The upper alone uses this input.

For any one temporal or spatial layer $\mathcal R$, $\log E_0\exp(\frac12\sum_{q\in\mathcal R}H_q)\le CV$. For a temporal layer reduce its coupling by half. For a spatial layer remove one of the two spatial half weights. In each case the modified transfer divided by the old Perron root has norm at most $e^{CV}$ by the one-link integral and cap lower of PW260 §1, with projection of norm one. Keep a different ordinary factor in trace norm at cost $e^{CV}(1+b)^{9/2}$ there. All other ordinary factors are contractions and the normalized trace is at least one. Here $\log(1+b)\le CV$. Hölder gives $\log E_0 e^{c_0 J}\le CV$ for an absolute $c_0>0$. Since $0\le D\le J/b$, Jensen gives $E_0 e^{-tD}\ge e^{-CV/b}$. The same layer moment is thus at most $e^{CV}$ under the tilt. By spatial translation invariance this proves $E_t H_q\le C$ for **every** face, even far from the cuts.

## 3. A variation that includes the tree

Fix one correct face $p=(i,e)$, rooted at its base vertex $o$, and $L=\lceil b^{1/4}\rceil$. On the infinite lattice let $d$ be the real forward curl and $v^*=d^*\Delta^{-1}e_p$ for the componentwise positive lattice Laplacian. Then $dv^*=P e_p$ with $P$ the orthogonal projection onto exact two-forms in Fourier space, $P_{pp}=1/2$. Indeed at nonzero frequency wedging with the forward difference vector followed in the projection formula by its adjoint gives rank three out of six. Symmetry after integration gives the diagonal. For $r$ the distance from $o$, $|v^*|\le C(1+r)^{-3}$ and first differences are $O((1+r)^{-4})$. To see these bounds split the Fourier multiplier on smooth annuli of radii $u=2^{-j}$ near zero. The symbol of $d^*\Delta^{-1}$ has derivatives of order $k$ bounded by $C_k u^{-1-k}$ there. A further difference gains $u$. Rescaling and integrating by parts six times bounds each piece by $C u^3(1+ur)^{-6}$ or $C u^4(1+ur)^{-6}$, respectively. The smooth remainder decays faster. Sum over $j$.

Cut off $v^*$ by a scalar equal to one on radius $L$, zero beyond $2L$, with first differences bounded by $C/L$. Write $v$ for the result, placed in a nonwrapping box around $p$. The squared curl error is $O(L^{-4})$ by summing the tail and cutoff shell. Orthogonality therefore gives
$$
 2(dv)_p-\|dv\|_2^2=1/2-O(L^{-4}),\qquad
 \sum_e (1+r_e)^2 v_e^2\le C\log(2L).                               \tag{4}
$$

Take the coordinate-ordered tree from $o$ in a box containing the support and incident plaquettes. Let $G_x$ be its path product to $x$. For a fixed unit imaginary quaternion $I$, orient tree edges outwards, changing signs of cochains when reversing orientations. On each varied edge $f=x\to y$ take the left derivative with velocity $v_f G_x^{-1} I G_x/\sqrt b$. Denote the sum by $X$. Each coefficient is independent of its own link, hence $X$ is divergence free for product Haar. Moreover all the transported axes are constant under the flow. Inductively the new path product to $x$ equals $\exp(u I\sum_{f\in[o,x]}v_f/\sqrt b)G_x$ at flow time $u$. This is why varying tree links causes no derivative of an axis in $X^2$.

In the **initial** tree frame each link on this flow is multiplied on the left by $\exp(u v_f I/\sqrt b)$. At radius $r$ the framed link has expected squared chord from identity at most $C(1+r)^2/b$ under $E_t$. The tree loop is filled by at most $C(1+r)$ squares by the same last-step commutations as in §1. Use the triangle inequality in squared mean and the layer bound above.

Write $S=\sum_q H_q+tD$ and $Y=-\sqrt b\operatorname{Re}(I U_p)\prod_{j\ne i}c_{j,e}$. The two other traces are outside the support, and replacing their product by one in $XY$ costs $O(1/b)$ in mean since the differentiated factor is bounded. As in [AX253 (3)](axial253.md), each differentiated real word for the remaining first derivative or for $X^2H_q$ has two equal $I$ insertions. A term with just one other imaginary perturbation has zero real part by cyclicity. The real deviations and products of two deviations cost at most a constant times the sum of the four squared link chords. Thus
$$
 E_t XY=(dv)_p+O(1/b),\qquad E_t X^2 S=\|dv\|_2^2+O(\log(2L)/b).
$$
Indeed the second error sums $C(1+r_f)^2 v_f^2/b$ by bounded incidence. The additional $tD$ has second derivative bounded absolutely by $C\|v\|_2^2/b$, since each trace is bounded by one and each product has only three factors.

Haar integration by parts and $E_t(Y-XS)^2\ge0$ now give $E_tY^2\ge2E_t XY-E_t X^2S\ge1/2-C\log(2b)/b$. Sum over three orthogonal axes and use
$$
 2(1-\prod c_i)\ge 1-\prod c_i^2\ge\sum_i(1-c_i^2)\prod_{j\ne i}c_j^2 .
$$
The last sum is the probability of exactly one failure in independent trials with success probabilities $c_i^2$. Summing on $3V$ edges gives the lower in (3), without a fourth moment under the product tilt.

## 4. Restore the ordinary law

Put $t=w^3/16$. By orbit invariance $G_A=\log E_0 e^{L(w)}$. For the lower use Jensen in (2), $E_0J\le CV$ and (3) at zero. For the upper bound the log expectation of the nonconstant terms by
$$
 \tfrac12\log E_0 e^{-2tD}+\tfrac12\log E_0 e^{2Cw^4 J/b}.
$$
Integrate (3) up to $2t$ in the first term. The second is $O(V w^4/b)$ by the exponential moment and convexity, shrinking $c$ as necessary. The winding error is absorbed since $b2^{-s/16}$ is bounded. This proves (1) without exponentiating a mean error as if it were pointwise.

**Decision and failure test.** At the indicated enlarged cutoff $w_*$, the remaining term is exactly
$\int_{w_*}^b (E_{P,w}U_Q-E_{Q,w}U_P)\,dw$ with CT260's normalized laws. The local series loses uniform summability before reaching this interval in full. For [SW259 (4)](sweep259.md) it would suffice at each large-coupling mesh endpoint to keep this term above $\log(8/9)+2\eta$ by a fixed margin covering (1), with $-\log q\le\eta$ on the mesh. The bounded-coupling part still needs its own control. Independent tensor copies multiply the log cost. A single level $x=e^{-gh/m}$ contributes $(1+x^2)^2/((1+x)(1+x^3))$ to $p_h$, tending to one both for large positive physical duration at fixed $g>0$ and for $g\to0$ at bounded duration, regardless of stationary mass. A continuous sweep from zero to near-unit excited weight crosses $x=2-\sqrt3$, whereas a static extra vacuum leaves the ratio unchanged. A massless grid still fails [GA30.5](activation30.md) by its small modes. This extension establishes neither the full signed comparison nor a physical gap or interacting match.

**Source scope.** The score square is related to Aapo Hyvärinen, [Theorem 1 and footnote 1, Appendix A (14) and Lemma 4](https://www.jmlr.org/papers/volume6/hyvarinen05a/hyvarinen05a.pdf#page=3). His Euclidean identity uses differentiable scores, differentiable data density, finite squared scores and a vanishing density-times-model-score boundary term. The compact Haar computation here is direct. Sourav Chatterjee, [Theorems 2.1 and 2.3, proof in §17 through Lemma 17.7](https://arxiv.org/pdf/1602.01222#page=46), gives a bulk asymptotic on $U(N)$ boxes as size tends to infinity and bare coupling tends to zero. Its per-volume remainder supplies no differentiated SU(2) seam bound. The common orbit follows CT260, continuing the [round 260 reading record](sources260.md). Searches on main and open PRs for Wilson transported curvature, Coulomb dipole Wilson, Wilson plaquette Ward variance and Wilson thermal seam interpolation gave no matching proof. Same-family working argument only.
