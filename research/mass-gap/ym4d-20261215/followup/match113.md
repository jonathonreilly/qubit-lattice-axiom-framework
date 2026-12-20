# MC113. A single heat bound and a phase at the original crossing

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, matching probe, input 86505186a7. Working argument awaiting independent verification. No empirical or framework premise.

## 1. Claim and limits

Use the ordinary isotropic four-dimensional pure Wilson SU(2) law of [CQ111 §§1–4](calibrate111.md), including its **original** first crossing (5) and the nonstatic difference (1), on the periodic four-cube of side $s=m^{12}$ at spacing $1/m$. Put $S=s/m$. Include the crossing mark in the algebra of bounded, translation-smoothed local gauge-invariant families there, with all products and geometric images. Take a common subsequence for a countable system or a common free ultralimit for all these families. Write $R$ for the full transfer including temporal integration, both spatial halves and normalization by the actual Perron value, $Z_t=\operatorname{Tr}R^t$ and $G_t=\log Z_t$.

For even $B=2u$, $B/m\sim C\log S$, $C>0$, suppose on the chosen sequence
$$
 G_B\le S^{\gamma+o(1)},\qquad G_B=o(S/\log S),\qquad 0\le\gamma\le1 .
 \tag{1}
$$
The second bound is automatic for $\gamma<1$. Both concern the **same period**. The heat estimate is open. Then on the diagonal limit the spectrum in every axial reflected space avoids
$$
                         (0,g),\qquad g=(3-\gamma)/C .              \tag{2}
$$
The raw translation-invariant algebra is the full source of the zero projection. One can select a **single** phase with the calibrated difference at least $\delta/2$, a simple vacuum and (2) on its entire indicated reflected completion. In particular its complement is nonempty and its norm contracts by a factor at most $e^{-gD}$ on every further physical interval $D>0$ after any wait. No lower bound on the smallest positive cutoff energy is used.

This improves [FA112 (2)](activate112.md) for positive $\gamma$ and includes the displayed endpoint. The price for dropping FA112 (3) in the simplicity conclusion is phase selection. Section 5 gives actual volume-first phases of positive weight under a separate bounded pressure hypothesis. General volume-first matching, simplicity before selection, extension to arbitrary rare unbounded readings and identification with interacting continuum Yang–Mills remain open.

## 2. Two separated records on the periodic law

In any coordinate take two full path slabs $A,D$, retaining their end rows and all links within each slab. Assume both separating gaps have length at least $u$. At the sizes used below,
$$
                            I(A;D)\le4 G_{2u}.                     \tag{3}
$$
The same holds after recording functions of the respective slabs with separate private randomness.

In stationary Perron coordinates let $\pi$ denote the row probability and $k_t$ the symmetric transition density of $R^t$ relative to $\pi$. Use the temporal link data in the stationary path transitions. At each finite cutoff the kernels are continuous strictly positive on compact row spaces, and the transfer is positive semidefinite. Gluing gives the periodic row marginal $\eta(dx)=k_s(x,x)\pi(dx)/Z_s$ and the joint law of two rows at distance $t$,
$$
 p_t(dx\,dy)=k_t(x,y) k_{s-t}(x,y)\pi(dx)\pi(dy)/Z_s .
$$
Set $b=D_{\rm KL}(\eta\Vert\pi)$. For $t,s-t\ge2$,
$$
 \begin{split}
 E_{p_t}\log k_t
 &\le G_{2t}-G_s+E_{p_t}\log k_{s-t}\\
 &\le G_{2t}-G_s+b+G_{s-t}.
 \end{split}                                                       \tag{4}
$$
The first inequality applies Jensen to $k_t/k_{s-t}$ whose mean is $Z_{2t}/Z_s$. For the second, positive semidefiniteness gives $k_{s-t}(x,y)^2\le k_{s-t}(x,x)k_{s-t}(y,y)$, also for odd powers by writing $R^{2l+1}=R^l R R^l$. Apply nonnegativity of the relative entropy of $\eta$ against $k_{s-t}(x,x)\pi(dx)/Z_{s-t}$.

For gaps $v,w$, the joint density relative to **independent stationary** segments is $k_v k_w/Z_s$ at the respective end rows. To get mutual information subtract both marginal relative entropies from the joint relative entropy. Each is at least $b$ by restriction to a row. Thus (4) gives
$$
 I(A;D)\le G_{2v}+G_{2w}+G_{s-v}+G_{s-w}-3G_s .
$$
If either complementary length is below $2u$, shorten the corresponding long gap to $s-2u$ by extending one recorded slab into it. The short gap stays fixed. This is possible since $s\ge4u$. Data processing and monotonicity now give (3). The extension applies only to this information estimate. In particular it leaves the kernel of the original reading unchanged.

## 3. Order the differenced coordinate last

Use axis $i$ for time. Normalize a real local mark to $|F|\le1$ and translate into a strictly future slab if needed. Fix $j\ne i$ and physical $h>0$. Take
$$
                      X=(F-\tau_{q e_j}F)/2,\qquad q=\lfloor mh\rfloor .
$$
All widths are $O(m)$. In any transfer direction a mark $W$ in a slab $[0,d]$ has kernel $K_W$ in the normalization of $R^d$. Its return across gap $t$ is [FT112 (6)](fourier112.md),
$$
 c_t(W)=Z_s^{-1}\sum_{a,b}|(K_W)_{ba}|^2 r_b^t r_a^{s-2d-t},\qquad
 E_a=-m\log r_a ,
 \tag{5}
$$
where $r_a$ are the eigenvalues of $R$ and $E_a=+\infty$ at zero. The kernel has norm at most $\|W\|_\infty$ by domination. At gap zero the square root is a seminorm bounded by the raw second norm by reflection and Cauchy. Write $N_E(W)$ for that seminorm restricted to $E_b\le E$ in the sum, always with the same slab within a linear comparison.

**The line estimate.** In direction $j$ use the smallest enclosing interval of $F$, then extend it by $q$ at the far end for $X$. The kernel of $X$ has entries $(K_F)_{ba}(r_a^q-r_b^q)/2$. Set $A=c_{2u}^{(j)}(X)$, with this placement. Then
$$
                     A=O_h((\log S)^{-2})+o(1).                    \tag{6}
$$
For $E_a>1/\log S$, sum columns using the norm bound, paying at most $\exp(G_B-S/(2\log S))$ since $s-2d-2u-B\ge s/2$ eventually. On the rest $1-r_a^q=O_h(1/\log S)$ and $\sup_{0\le r\le1}r^{2u}(1-r^q)^2=O((q/u)^2)$ by $1-e^{-x}\le x$. The remaining sum of outer powers divided by $Z_s$ is bounded on this part, since $r_a^{-2d-2u}\le\exp((2d+2u)/(m\log S))=O(1)$. This proves (6), without any assertion that the outer index equals the ground state.

**Array.** Return to direction $i$. On the three transverse axes place translates $X_z$ of $X$ at pitch $4u$ in an $M^3$ grid, $M=\lfloor s/(64u)\rfloor$. Use the construction of [AR60 §1](array60.md) on the actual periodic law. It gives
$$
 N_E(X)\le \sqrt{A+16G_B/M}
                   +\left(8e^{2uE/m}G_B/M^3\right)^{1/4}.          \tag{7}
$$
Here are the details of the change of law. Draw conditionally independent signs $L_z$ with means $X_z$. In lexicographic order with $j$ **last**, let $p_z$ predict $L_z$ by conditional expectation given the entire earlier list, and $l_z$ given its earlier line alone. The entropy to the product of line marginals is at most $4(M+M^2)G_B$. Indeed split first into planes, then within each plane marginal into lines. Each successive group versus the earlier groups lies in slabs separated by at least $u$ in both directions, since widths are eventually below $u$ and the grid spans less than $s/8$. Apply (3) in the splitting axis. The chain rule against the product of line marginals and binary Pinsker give
$$
 \sum_z E(p_z-l_z)^2\le8(M+M^2)G_B,\qquad E p_z^2=E l_z^2+E(p_z-l_z)^2.
$$
The earlier line is wholly across a site plane $u$ before the start of the current $j$ interval. Average $l_z$ over its coins at fixed field and use reflection Cauchy there. Then $E l_z^2=E[X_z l_z]\le\sqrt{A E l_z^2}$. The second reflected norm is bounded by the raw norm by Cauchy. All these placements fit in the appropriate half-circles.

Write $P_z$ for $p_z$ averaged over the coins at fixed field, and $D_z=X_z-P_z$. Its raw second moment is at most one by conditional projection and Jensen. The array $Y$ of reflected $X_z$ across gap $u$ in direction $i$ determines all the corresponding $D_z^{\rm opp}$. By the binary entropy chain once more,
$$
 \sum_z c_u^{(i)}(D_z)=\sum_z E[(L_z-p_z)D_z^{\rm opp}]
           \le \sqrt{2M^3 I(L;Y)}\le\sqrt{8M^3G_B}.
$$
Indeed condition on $Y,L_{<z}$ before Cauchy and use (3) on the two slabs. In (5), $c_u^{(i)}(D_z)\ge e^{-uE/m} N_E(D_z)^2$ since the outer exponent only decreases. Apply the triangle inequality in the normalized direct sum over $z$, using $N_E(P_z)^2\le E p_z^2$ and translation symmetry for $N_E(X_z)$. This proves (7).

At fixed $E<g$ both terms vanish by (1), (6) and $M\asymp S/\log S$. At any fixed physical delay $T>0$ discard $E_a>1/\log S$ again as in (6). On the rest $r_a^{-\lfloor mT\rfloor}=1+o(1)$ uniformly. Thus the limiting return of $X$ is at most $e^{-ET}$ by (5), (7) and the raw norm bound. Sending $T\to\infty$ excludes every spectral interval $[0,E']$ for $E'<E$, including zero. The same holds for complex linear combinations by linearity of the projection.

## 4. The invariant variables and selection

Use [CQ111 §4](calibrate111.md) for the raw law and positive time semigroups, in each coordinate. In the all-family case one may take the compact product of the bounded coordinate ranges. Limits on cylinder polynomials define a positive functional extending by uniform density to continuous functions, hence a regular probability there. Local continuous cylinders are dense in raw second norm. The translation moduli for the smoothed generators hold in supremum norm, and hence pass to every law below.

Write $U_i$ for raw translation and $\Pi_i$ for its continuous-group fixed projection. For $X$ as above the raw correlation $\langle X,U_i(t)X\rangle$ decays to zero as $t\to\infty$. Beyond a fixed support width plus buffers it is the reflected pairing of the reversed and original marks translated into positive time with the intervening semigroup, by stationarity. The positive spectral lower bound on $[X]$ just proved suffices by Cauchy. Therefore $\Pi_i(I-U_j(h))F=0$ by averaging, first for local $F$, then by density. Since translations commute, the range of $\Pi_i$ is fixed by $U_j(h)$ for every $h>0$. All four projections thus equal conditional expectation $P$ onto the joint invariant algebra $\mathcal I$. This uses the mechanism of [P17 (1)–(2)](phase17.md) without the diagonal reflection hypothesis there.

Every bounded invariant can be approximated in raw second norm by uniformly bounded local functions translated into any chosen positive half-space. Translate a bounded cylinder approximation far enough, using invariance of the target. Axial reflection $J$ fixes each invariant: $a-Ja$ is invariant and odd, so reflection positivity on its approximants gives $-\|a-Ja\|_2^2\ge0$. Consequently invariant variables represent time-fixed vectors isometrically. For a buffered future word $F$, its long $j$-translation average tends in raw norm to $PF$. The difference from $F$ has no reflected spectrum below $g$ by the difference result, averaging first over finite sums then using continuity. Reflected norm is bounded by raw norm, so the zero projection of $[F]$ is exactly $[PF]$ and (2) follows by density.

For every bounded positive invariant $b$ the word $\sqrt b F$ is in the raw closure of future words, by the same half-space approximation. Apply (2) and the zero projection formula to this word. Since reflection and translations fix $b$, arbitrariness of $b$ gives in $L^\infty(\mathcal I)$
$$
 0\le P[(J\overline F)\tau_T F]-|PF|^2
       \le e^{-gT}\left(P[(J\overline F)F]-|PF|^2\right).          \tag{8}
$$
These inequalities concern conditional expectations as equivalence classes. No uniform exceptional set for uncountably many words is assumed.

Select one character $\chi$ of $L^\infty(\mathcal I)$ attaining the top of the spectrum of $P D$, with $D$ the calibrated two-delay difference. This is possible by the commutative unital C*-algebra representation, or by a Boolean ultrafilter containing all sets where $P D$ is within $1/n$ of its essential supremum. In the latter construction, evaluating simple functions at the selected atom of each finite partition and extending by uniform approximation gives the character. The state $\chi P$ on continuous cylinders defines a probability as above. It is stationary and axially reflection invariant, and reflection positive by the weighted argument or (8) at zero. Its reflected semigroup is strongly continuous by the inherited translation modulus and CQ111 §4. Multiplicativity takes $|PF|^2$ to $|\chi PF|^2$, so (8) gives the centered contraction and a simple vacuum on the whole completion. Also $\chi PD\ge E D\ge\delta/2$. The chosen state is a phase in the translation sense: the same reflected pairing beyond the support widths gives clustering of bounded local cylinders in each coordinate, hence ergodicity by density. The selection need not preserve axis permutations. It is a state of the limiting cylinder algebra, without a claim of countable additivity of the character on all measurable sets of the starting law.

## 5. When the selected law is an actual volume-first limit

There is a different way to select when the pressure excess stays bounded. Use the phase inputs of [MP112 §1](match112.md), including [MA63 (1)](match63.md), and choose **any** of its stationary ergodic laws at the original periodic couplings, without recalibrating. Denote the limiting bounded smoothed law by $Q$, on the same system and same subsequence or ultralimit as the diagonal law $P_0$, extracting both together. Put
$$
 A_m=G_s+s(\log\lambda_s-s^3p),\qquad \alpha=\limsup A_m<\infty
 \tag{9}
$$
with infinite-volume pressure $p$ in the same normalization. Then $Q$ occurs as a joint invariant atom of $P_0$ of probability at least $e^{-\alpha}$. If also $\epsilon<e^{-\alpha}$ in CQ111 (5), this very phase has $Q D\ge\delta$. Thus with (1) it has (2) and a simple vacuum, matched in both orders for all the indicated words. For instance (9) with the strict margin follows from $\limsup G_B<\log(1/\epsilon)/15$ by [PV109 (1)](phase109.md). This is a bounded trace test with no precision around a doublet.

To see the atom, any fixed finite list of words fits in a common translate of the half-side interior. By [PV109 (3a)](phase109.md), $Q f\le\alpha+\log P_0 e^f$ in the limit for every real continuous cylinder $f$. Uniform approximation and regularity extend the inequality to bounded measurable tests, by bounded continuous approximation in $L^1(Q+P_0)$ for each fixed bound. Tests $t1_A$ on null sets show $Q\ll P_0$ and truncated log densities now give $D_{\rm KL}(Q\Vert P_0)\le\alpha$. Stationarity makes the density invariant. The law $Q$ is ergodic since for every bounded local word the raw variance of the mean on a fixed $J^4$ grid of sufficiently large fixed even physical stride is $O(J^{-2})$ by MA63 (1) as in MP112 §1. Pass to the common limit at fixed $J$, then let $J$ grow. Its invariant projection is constant by this estimate and density. Thus the density is constant $Q$-almost surely and $Q=P_0(\cdot\mid A)$ for the invariant support $A$ of that density, with $-\log P_0(A)\le\alpha$. Every invariant subset of $A$ has either full or zero conditional probability. Restriction to this atom implements (8).

For the motion assertion use the actual finite $Y$ of CQ111. Under the volume-first law the average in its single half-cell has variance $O(J^{-2})$ by [PV109 (4)](phase109.md), with $J\asymp S$. For every fixed radius $\eta>0$, PV109 (5)–(6) give limiting lower probability at least $e^{-\alpha}$ under the periodic law for $|Y-\mu_m D_m|\le\eta$. Indeed first take $m\to\infty$ at fixed positive parameters in (6), then send the first parameter down to zero and the second to infinity. Since the periodic probability of $Y\le\delta$ is at most $\epsilon+o(1)$, the assertion follows. This argument never identifies the moving statistic $Y$ with a fixed local word of the limiting law.

## 6. Adverse cases and decision

* One global sign with two equiprobable values has two invariant directions and charges $\log 2$ in the relative entropy of each selected law. Its two atoms meet (9)'s probability bound with equality. A two-state hidden transfer of physical rate $S^{-2}$ adds at most $\log 2$ to $G_B$. Thus (1) cannot exclude such levels. The conditional centering in (8) is essential.
* The massless Bose control without the zero oscillator costs at least $c(S/\log S)^3$ by the momentum cube of [GA30](activation30.md), violating (1). A fixed positive mass $\mu>3/C$ passes (1) by the mode sum of [MC107 §4](match107x.md). For motion one must separately check the upper forced by (2), for instance $\delta/2\le e^{-4g}$ since the mark is unit bounded. A single bounded nonlinear mark can have non-Gaussian moments even on a free field.
* Prior comparisons were P17, AR60, PV109, CQ111, FT112, FA112, MP112 and the [round 112 handoff](sources112-slow.md). Targeted main searches for Wilson continuum vacuum and mass gap emergent rotation returned no code hits. The open PR search for Wilson mass gap included the conditional crossover and open-gate work. For context, [Hon Wai Lau and Peter Grassberger](https://pubmed.ncbi.nlm.nih.gov/23496480/) study cylinder and ring entropies in the Ising model, and [Marek Biskup and Roman Kotecký](https://arxiv.org/abs/math-ph/0505011) study excluded ergodic states via chessboard estimates. Neither is an input to (3)–(8).

**Decision.** Seek (1) directly at the original crossing. For a volume-first identification test (9) with the stated margin independently of any tiny splitting. If (9) grows, (2) and selection still follow from (1) on the diagonal only. A positive return below (2) in that same system would refute (1). The interacting identification and actual thermal upper remain open. [Finite self-check](match113.py) · [output](MATCH113.txt). No independent or formal check.
