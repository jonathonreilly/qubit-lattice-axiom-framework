# PG121. Conditional Poisson law for negative Wilson plaquettes and a failed motion test

21 December 2026 UTC. Same-lineage working argument. Independent verification open. This addresses the transition window left undecided by [GM119 (3)](matching119.md). We obtain a Poisson approximation with the true finite-box mean in a selected phase. Neither its subexponential prefactor nor an empirical interpretation is assumed.

## 1. Count in the transition window

At each coupling use one stationary, jointly translation-ergodic, infinite-volume-first Wilson Gibbs law as in [MA63](match63.md). The supplied action is four-dimensional pure isotropic SU(2), probability Haar, cost $\beta h_p$ with $h_p=1-\operatorname{ReTr}U_p/2$. Use MA63's reflection and infrared inputs including [MA54](match54.md), [LR114i (2)](likelihood114i.md) on arbitrary finite face sets, and GM119's variational cost, fillings and one-face rate, with the uniform constants there. The full LR114i likelihood bound is unnecessary.

In a cube of dyadic side $m$ count the unit faces with negative half trace, each **geometric face once**. Call the count $N$, write $\lambda=E_\mu N$ and keep the exterior $\mathcal E$ including boundary links but no link having an endpoint strictly in the interior. With $E_*$ as in GM119,
$$
 \boxed{\quad \frac{\beta_m}{\log m}\longrightarrow \frac{4}{E_*}
 \quad\Longrightarrow\quad
 E_\mu\,d_{\rm TV}\left(\mathcal L_\mu(N\mid\mathcal E),
                          \operatorname{Pois}(\lambda)\right)=o(1).\quad}       \tag{1}
$$
Total variation uses the supremum over count events. This is an average over exterior pins. It gives absolute errors, including when $\lambda$ drifts. In particular the exterior prediction of the gate $G=1_{\{N=0\}}$ of [CQ111](calibrate111.md) differs from $e^{-\lambda}$ by $o(1)$ in first norm.

**Uniform bounds with a fixed collar.** Write $A_a$ for negativity at a face $a$, $p=\max_a\mu(A_a)$ over orientations. Then $p=m^{-4+o(1)}$ by GM119 (2). There is a fixed $D$ such that for the full exterior $\mathcal T_a$ beyond distance $D$ from $a$,
$$
 \|\mu(A_a\mid\mathcal T_a)\|_2\le m^{-15/4+o(1)},\qquad
 \mu(A_a\cap A_{a'})\le m^{-15/2+o(1)}
           \quad\text{if }A_{a'}\in\mathcal T_a .                         \tag{2}
$$
Here the exponents are deliberately weakened. Take a small fixed $\eta>0$, a starting radius $r_0$ with $E_{r_0}>E_*-\eta$, and call a sphere good if $rY_r\le\eta$ in GM119's notation. Take a fixed last radius with $\eta\sum_r 1/r>36E_*$. Then by LR114i (2) on the disjoint spheres, the event $B$ of no good radius has probability at most $C_\eta e^{-3\beta E_*}$. At each good radius the conditional interior normalizer is at least $c_\eta e^{-(C+1)\beta\eta}$ by the inward filling and a fixed product Haar neighborhood as in GM119. The constrained interior action before multiplying by $\beta$ is at least $E_* - 2\eta$ after removing pure surface faces. Choose $\eta$ so that $E_*-(C+3)\eta\ge15E_*/16$. Enlarge $D$ beyond all these spheres, allowing for endpoints. Sum over the fixed radii, using that goodness at each radius and any event of $\mathcal T_a$ are measurable in that radius's exterior. This gives
$$
 \mu(A_a\mid\mathcal T_a)\le C_\eta e^{-15\beta E_*/16}
                                  +\mu(B\mid\mathcal T_a).
$$
The last term costs at most $\sqrt{\mu(B)}$ in second norm. For a distant pair multiply by $1_{A_{a'}}$ before averaging and pay at most $\mu(B)$ for the exception. This proves (2).

**Two close defects.** For distinct faces within the fixed distance cutoff, enlarged to include the preceding margins,
$$
                  \mu(A_a\cap A_{a'})\le m^{-4-\epsilon}             \tag{3}
$$
for fixed $\epsilon>0$ eventually. The four elementary three-cubes incident to the first face have disjoint lists of five other faces. The partner can occur on at most one list. Each of the other three lists has total geodesic angle at least $\pi/2$ by the cube identity and the triangle inequality. Reduce each list to sum $\pi/2$ and use convexity of $1-\cos$ there. The two negative faces and the lists thus cost at least
$$
 J=2+15(1-\cos(\pi/10))>1+\pi^2/8\ge E_* .
$$
Repeat the good-sphere argument starting beyond both faces and all lists. The constrained interior pays $J$ even after omitting pure surface faces. Take $(C+1)\eta<J-E_*$, then take the new finite list long enough for the same exceptional exponent. This proves (3) uniformly in the finitely many close placements.

**Conditioning and concentration.** Partition into cells of side $w=2^{\lfloor(\log_2 m)/4\rfloor}$. Keep all links except those with an endpoint strictly inside a cell. The free link sets are conditionally independent given this skeleton since each plaquette meeting a free link lies within one closed cell. Retain only faces at depth at least $D+2$ inside a cell. At most $C_Dm^4p/w=o(1)$ defects are discarded in expectation. Let $N_z$ count the retained defects in cell $z$ and $q_z=\mu(N_z>0\mid\text{skeleton})$. By (2)–(3),
$$
 \sum_z E\binom{N_z}{2}\le C_D m^4m^{-4-\epsilon}
                      +C m^4 w^4 m^{-15/2+o(1)}=o(1).             \tag{4}
$$
The conditional Wilson rule makes the $q_z$ translates of one gauge-invariant boundary reading of width $w$. Gauge changes at the boundary preserve both integrals by change of interior variables. By (2), projection onto the skeleton and the union bound, $\|q_z\|_2\le w^4m^{-15/4+o(1)}$. Hence $\sum_z E q_z^2=o(1)$.

Apply MA63 (1) to the centered reading at stride $w$. For $K=m/w$ the sum polynomial has supremum at most $K^4$ and squared integral $K^4$. The weight $1/\max_i\sin^2(\theta_i/2)$ integrates to $O(K^{-2})$ inside the principal cube of radius $1/K$, and is $O(K^2)$ outside. Thus
$$
 \left\|\sum_z(q_z-E q_z)\right\|_2\le C K^3 w^4 m^{-15/4+o(1)}
                                      =m^{-1/2+o(1)}.              \tag{5}
$$
Also $\sum_z E q_z=\lambda+o(1)$ by (4) and the discard estimate.

Given the skeleton the occupied-cell indicators are independent Bernoulli variables. For a probability $u$ the distance to a Poisson of mean $u$ is $u(1-e^{-u})\le u^2$ by comparing the masses at zero, one and above. Independent couplings and summation therefore cost at most $\sum_z q_z^2$. Two Poisson means cost at most their absolute difference by adding an independent Poisson increment. Use (4) for multiple counts, (5) for the random mean, average and project onto $\mathcal E$ by convexity. This proves (1). Conditional independence alone would allow a mixed Poisson law.

The same conclusion holds on a fixed finite union of translated axis-aligned cubes of side $m$, counting faces of the union of the lists once. Use one grid and retain complete cells inside the union. The fixed number of extra boundary strips costs at most $O(m^3w p)=o(1)$ expected defects. For cells straddling an internal box boundary keep only grid cells contained in at least one box. The estimates of the sum polynomial still hold up to constants. Take the exterior outside all the cubes.

## 2. A gate cannot restore motion to the dyadic mark

Keep the prescribed dyadic sinc $f$, gate, reflection, smoothing and buffer of [RC113](robust113.md). Under the above inputs and [QT121 (1)](quarter121.md), the centered reflected norm and the two-delay difference tend to zero whenever
$$
                            \beta_m=o(m^{1/4}).                    \tag{6}
$$
With just [TR121 §6](transport121.md) in place of QT121 the result holds for $\beta_m=o(m^{1/5})$.

Pass to subsequences on which $\beta_m/\log m$ converges in the extended half-line. Below $4/E_*$ the gate vanishes in first norm by GM119 (3), with the elementary finite-energy bound for bounded couplings. Above it, the gate differs from one by $o(1)$ in first norm by the same result, so the ungated theorem applies.

In the remaining window the sinc is supported strictly inside the gate cube. Use TR121 §§3–4 with $b$ dyadic comparable with $m^{1/2}$ and $L$ there of order $(1+\beta)\log m$. The errors (5), (7), (8) there vanish. Temporarily omit all gate faces using a selected link from the coarse runs. This changes the gate in first norm by at most $C (m/b)^4 Lp=o(1)$. The reduced gate is measurable given the complement of the selected links. This is the only measurability of the multiplier needed for the conditional rotations of TR121 (6). Its deletion, Taylor and concentration errors are unconditional first-norm bounds against any such multiplier of modulus at most one. Restore the omitted faces at the same cost. With $a_m$ the deterministic factor of TR121 (9), uniformly for exterior $|H|\le1$,
$$
 E_\mu(HG f)=a_m E_\mu(HG)+o(1)
             =a_m e^{-\lambda} E_\mu H+o(1).                      \tag{7}
$$
Imposing the full gate inside the redraw itself would change its conditional law.

Apply (7) twice to the disjoint reflected and translated gate boxes, also at zero extra delay. This gives the product of the corresponding means up to $o(1)$ uniformly in the smearing placements, proving (6). Thus the prescribed moving soft minimum of RC113 (2) requires $1+\beta_m\gtrsim m^{1/4}$, by passage to a subsequence if the ratio has lower limit zero. The implication uses the stationary Gibbs lower. No transfer of (1) to arbitrary finite tori is inferred.

**Decision and falsifiers.** Retire either prescribed dyadic mark for logarithmic tuning on these hypotheses. Test a different observable with several transport paths against motion in the same law that furnishes the heat. The population supremum over readings in CQ111 remains a separate question. Different intensities in a mixture would defeat (5) without the centered infrared estimate. Counting faces twice would defeat (1) by parity at bounded positive limiting intensity. An independent hidden two-state factor of physical rate $S^{-2}$ changes neither count nor packet but defeats a uniform spectral loss. No interacting match or positive edge follows.

[Finite checks](gate121.py) examine the cube incidences, the cost margin, powers, coupling and two failed controls. Main and open PR searches for Wilson Poisson negative plaquette found no matching proof, including the broad recovery hit #10172. The independent Bernoulli step is Le Cam's elementary Poisson approximation, proved directly here. No external assertion about Yang–Mills is used.
