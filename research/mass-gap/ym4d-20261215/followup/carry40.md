# CW40. A third Wilson integration and a smaller crossing window

17 December 2026 UTC. OpenAI GPT-6.3 Astra at max, critic40. Same-family working argument. Earlier inputs at [fe39612f](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/fe39612fbedc79a1e731f2f47b61a5b3d04532e3), plus [SR40](surface40.md) where specified.

Under the local inputs of [WM39](critical39.md) and SR40, its conclusions (2)–(3), including the averaged exterior estimate, extend to **every fixed** $a>4/3$ and $m^a\le\lambda=\sqrt\beta\le m^{10}$. The unsmoothed first crossing of [AR39](arms39.md) consequently obeys
$$
     c_q m\le \beta_m,\qquad
     \beta_m=o(m^{8/3+\epsilon})\quad\text{for every fixed }\epsilon>0.
$$
With only the older rectangle estimate replace $4/3$ by $16/11$ and $8/3$ by $32/11$. This concerns one tuning and gives no spectral conclusion at its first crossing. The factor $m$ refers to inverse spacing, not a physical energy.

Use the actual normalized pure isotropic Wilson SU(2) law in four dimensions with density proportional to $\exp(-\lambda^2 H_W)$ in probability Haar, $H_W=\sum_p(1-\operatorname{Re}U_p)$ with the half trace. Take even periods with shortest period divided by $m$ tending to infinity, or send the time period to infinity first at fixed spatial cutoff. Work on embedded boxes of side $Cm$, with any fixed required enlargements. All estimates below use $\lesssim$ for constants and fixed log powers. The old range covers $\lambda\ge m^{1.499}$, so throughout the new calculation $\lambda\le m^{1.499}$. Set
$$
 K(y)=(1+|y|)^{-3},\quad K_u=K1_{|\cdot|\le Cu},\quad
 g(s)=\sqrt{s}+s^2 m^{\gamma-2},\quad b=g(m)/\lambda .
$$
The scaled chord of a loop of $O(\log m)$ signed straight runs in a box of side $s$ costs $\lesssim g(s)$ in each required fixed moment and at any fixed multiple of $\log m$ in order. Use $\gamma=2/3$ for $a>4/3$ by SR40, or $\gamma=10/11$ for $a>16/11$ by [CT34 §6](collar34.md) after subdivision at $\sqrt\lambda$. Sections 1–2 also allow $\gamma=3/4$ with $a>5/4$ by SR40. Constants in the side lengths are harmless. Use the sharper $\sqrt{s}$ bound through fixed multiples of $\sqrt\lambda$. Sorting signed runs preserves the coordinate ranges by retaining their order within each axis.

## 1. Deterministic readings

For the scaled imaginary face $F_j^P=\lambda\operatorname{Ad}_{P_j}\operatorname{Im}U_j$ take any deterministic paths of the above complexity, even several per face. Allow arbitrary deterministic component lists, with $\nu_j$ the sum of absolute coefficients on face $j$. Then
$$
 \left\|\sum w F_j^P\right\|_2
       \lesssim \|\nu\|_{\ell^2}+\lambda^{-1}\|\nu\|_{\ell^1}.       \tag{1}
$$
For a difference $F_j^P-F_j^Q$ with a common initial site for the two paths the bound is
$$
 \lesssim (b+\sqrt{m/\lambda})\|\nu\|_{\ell^2}
                +(b/\lambda)\|\nu\|_{\ell^1}.                       \tag{2}
$$
Paths used to measure a color must be specified before looking at the field.

Use [PC39 (3)](paths39.md), centered singleton trees $S^j$ at dyadic $u\asymp\sqrt\lambda$, and [DA33 §1](divergence33.md). Each scaled imaginary component in its singleton frame equals $\lambda D^j_\rho H_W+A^j_\rho$, with $D^j_\rho$ Haar-divergence free, its coefficient at $y$ equal to $h_j(y)\operatorname{Ad}_{(S_y^j)^{-1}}e_\rho$, $|h_j|\le C K_u(\cdot-j)$, and $\|A^j_\rho\|_2\lesssim u^{-2}$ by CT34 (8). Its fourth norm is bounded by CT34 §6. A component read in $P$ uses coefficient $e\cdot\operatorname{Ad}_{P_j(S_j^j)^{-1}}e_\rho$. For (1) its magnitude and derivative along $D^j_\rho$ are bounded up to logs by path summability. For (2) the difference of coefficients costs $b$ by sorting. Each differentiated coefficient also costs $b$ since an insertion aligned with the endpoint generator brackets its own color to zero. On a negatively traversed edge use the prefix through that step to reach the positive tail. Interpolate the residual to order $2J/(J-2)$ with $J=\lceil\log m\rceil$ to pair with the order-$J$ coefficient. This gives the two first-norm costs.

For clarity on the remaining divergence $\delta A=\lambda^{-1}\sum X_i^* A_i$ of the summed vector field, put $\tau=1$ or $b$, respectively. By Young, its square sum of entrywise fourth norms is bounded **after the square root** by $C_{\log}\tau u\|\nu\|_{\ell^2}$. The raw gradient divided by $\lambda$ has Hilbert–Schmidt second norm $\lesssim \sqrt m\,u\|\nu\|_{\ell^2}/\lambda$ by counting path occurrences before summing. In the exact square [H37 (8)](heat37.md) these bounds pay for the reversed gradient product, the one-link bracket by Cauchy and replacing the final face by identity in the Hessian at cost $\lesssim \tau^2 u^2\|\nu\|_{\ell^2}^2/\lambda$ by [H17.3](heat17.md). For the transported curl rotate each summand into its **own** singleton frame before adding the four insertions. The ordinary curl kernel has first norm $O(\log m)$ and the residual face transports cost $\lesssim\sqrt u/\lambda$ there. Rotating back for each summand and taking the triangle inequality gives a second norm $\lesssim\tau(1+u^{3/2}/\lambda)\|\nu\|_{\ell^2}$. This proves (1)–(2).

A local odd triple in the sense of [OP39](odd39.md), now with the three face sites within bounded distance of $x$, common root, and paths as above, has
$$
 \left\|m^{-4}\sum_x w_x F_{j_1}^{P_1} F_{j_2}^{P_2} F_{j_3}^{P_3}\right\|_2
 \lesssim m^{-1}+b,\qquad |w_x|\le1.                 \tag{3}
$$
The factors are specified components. Apply the same score at the first face with $u\asymp m^{1/2}$, reducing CT34 §6 to $u^2\le\lambda$. The divergence costs $\lesssim u m^{-2}$ by DA33.2, using bounded fixed moments for the other factors. In the scaled raw gradient, a direct derivative of one of them costs $O(1)$ at four links, a path costs $O_{\log}(\sqrt m/\lambda)$. Interpolation as above costs $\lesssim m^{-1}$ on the residual. In differentiating either other face align the inserted color at the first face. After summing the three singleton colors the direct term is $(dh_{j_1})(j_i)$ times the color delta up to $O_{L^4,\log}(b)$ by the same loop bound. Other path terms cost $\lesssim\lambda^{-1}$. Apply (1) to the remaining singleton with deterministic weights. This works for repeated inputs.

We will linearize individual small loops by the following version of [H37 (14)](heat37.md). A scaled smooth word $\lambda f$ vanishing at identity, in boundedly many loops of $O(\log m)$ runs and diameter $s\le C\sqrt\lambda$ after deleting a common prefix, is a deterministic linear list of elementary readings plus $O_{L^p,\log}(s^{5/2}/\lambda)$ for fixed $p$. The absolute coefficient sum is $\lesssim s^2$ and the sum at **any one face** is $\lesssim 1$. Indeed each of $O(\log^2 m)$ adjacent run interchanges sweeps a rectangle once. Implement it by unit swaps, keeping only a bounded number of extra runs at intermediate steps. At each unit swap the based loop changes by multiplication by one transported elementary face or its inverse. Ignore the previous loop factor in the scaled imaginary increment at cost $\lesssim\sqrt s/\lambda$ by Hölder and the loop bound for the intermediate path. Real deviations and Taylor remainders cost $\lesssim s/\lambda$ in total. Keep the actual new paths to the swept faces, including the original prefix. This is why (1) allows several paths per face. The assertion applies also after conjugating all loop factors by the same fixed **path word** with $O(\log m)$ runs, using its actual Wilson value as the prefix.

## 2. Third Ward integration

Use the local notation of [WM39 (5)–(7)](critical39.md). Write $s_x$ for the common outer dyadic side of a fixed neighborhood, $C_x=\lambda b_x$ with $b_x$ either [W11.4](signed11.md) coefficient, $P^x$ a centered inner tree of radius $T$ and $R_x=\operatorname{Ad}_{G_x(P_x^x)^{-1}}$. In this tree let $C^{x,\alpha}_z$ be one such coefficient with test color $e_\alpha$. Its local side $t=t_{xz}$ satisfies $t\lesssim r=1+|z-x|$ by the centered offset. Put $1\le d\le C m^{1/2}$, with the radius-$d$ neighborhood inside the inner patches, and take deterministic $|v_{xz}|\le C K(z-x)$, $|w_x|\le1$, bounded multiplicities and at most $Cm^4$ sites $x$. As in (7) of WM39 the inner words and weights must be common to all three test colors. Then
$$
 U=m^{-4}\sum_{x,z,\alpha:\,|z-x|\le d}w_x v_{xz}
       (C_x\cdot R_x e_\alpha)(C^{x,\alpha}_z\cdot F^{P^x}_z)
$$
satisfies
$$
 \|U\|_1\lesssim
     m^{\gamma-2}d^{3/2}+d/m+b+d^{3/2}/\lambda+m^{-2}d^2.          \tag{4}
$$
In particular $(m^3/\lambda^2)\|U\|_1=o(1)$ with $\gamma=3/4$, $a>5/4$, $d\le C m^{1/2}$. Both main ranges above work with $d\asymp m^{1/3}$. The estimate is uniform over deterministic deletions of sites.

Here is the proof. Dyadic counting in any ball of radius $l$ gives $O(l^4/s+l^3)$ sites on a side-$s$ seam, in either grid. Consequently
$$
 \sum_x g(s_x)\lesssim m^4,\quad
 \left(\sum_x g(s_x)^2\right)^{1/2}\lesssim m^{3/2+\gamma},\quad
 \sum_{z:\,r\le C d} K(z-x)\sqrt{t_{xz}}\lesssim d .
$$
For the last assertion apply the count in shells $r\le C d$ where $t\le Cr$. Rooted links in the outer grid have scaled chords $\lesssim g(s_x)$ in the required norms by cancelling the common prefix. Inner ones at $z$ cost $\lesssim\sqrt t$.

Apply the centered singleton identity to $F_z$ once more at dyadic $u\asymp m^{1/2}$ in frame $S^z$. Put $A_z=\operatorname{Ad}_{P_z^x(S_z^z)^{-1}}$. The coefficient of the score of color $\rho$ is now
$$
        (C_x\cdot R_x e_\alpha)(C^{x,\alpha}_z\cdot A_z e_\rho)
$$
times the deterministic weight. The inner residual costs $\lesssim d/m$ by CT34 (8), the seam sums and interpolation. For DA33.2 both the field and its scaled raw gradient have second norms in the respective square sums bounded by
$$
 \lesssim m^{-4}\|K_u\|_{\ell^1}
    \big\|K_{Cd}(\cdot)\sqrt{1+|\cdot|}\big\|_{\ell^1}
                 \|g(s)\|_{\ell^2}\lesssim m^{\gamma-2}d^{3/2}.
$$
Indeed a scaled gradient on $C_x$ costs at most $\sqrt{s_x}$ on suffixes, and $\lesssim\sqrt m\,g(s_x)/\lambda$ on common prefixes by simultaneous conjugation. Use $\sqrt t$ instead of $g(s_x)$ for the inner coefficient with its own grid. The rotations and singleton generator cost the relative factor $\lesssim\sqrt m/\lambda$. This proves the bound before combining the path-dependent entries by Minkowski.

In the product rule for $D^z_\rho/\lambda$, derivatives on rotations cost $\lesssim d/\lambda$ by path summability. Differentiating $C^{x,\alpha}_z$ costs $\lesssim d/\lambda$ in total, by the aligned insertion calculation of WM39 (9) at scale $t$. Namely the common prefix acts by a bracket with a deviation. Suffix insertions use a color agreeing with $A_z e_\rho$ up to $\lesssim\sqrt{t}/\lambda$ in fixed norms by the two paths in the $O(t)$ box. Resetting the remaining words to identity leaves zero against $A_z e_\rho$ by perpendicularity. Multiplying the surviving bound by $g(s_x)$ and summing gives the stated cost. No derivative hits a weight chosen after seeing the links.

For the derivative on $C_x$, all common-prefix terms and the error of resetting undifferentiated local words to identity cost $\lesssim d/\lambda$ by the same seam sums. Let $L_x$ count suffix links, including direct insertions, and put
$$
 q_x(z)=\sum_y L_x(y)K(z-y),\qquad
 \sum_{z:\,1+|z-x|\asymp r} K(z-x)q_x(z)\lesssim r^{-1}.            \tag{5}
$$
Indeed the $O(r)$ occurrences within $Cr$ each cost $O(r)$ before the outer factor $r^{-3}$. For farther dyadic distances $l$ use $O(l)$ occurrences times $O(r^4 l^{-3})$ and sum.

At a suffix insertion $y$ where $h_z(y)\ne0$ replace $\operatorname{Ad}_{G_y(S_y^z)^{-1}}e_\rho$ by $R_x A_z e_\rho$. This compares two paths with the same ends at the full box cost $b$. Thus the **total** error is $\lesssim b$, by (5) and $\sqrt t\lesssim\sqrt r$. Write $D_{xz}$ for the deterministic derivative of $b_x$ at identity with aligned insertion color as argument, including the signed $h_z$ factors. Its norm is $\lesssim q_x(z)$. The surviving contraction is
$$
 \sum_{\alpha,\rho}
 (R_x e_\alpha\cdot D_{xz}R_x A_z e_\rho)
 (C_z^{x,\alpha}\cdot A_z e_\rho)
       =\sum_\alpha R_x e_\alpha\cdot D_{xz}R_x C_z^{x,\alpha}.       \tag{6}
$$
Since $C_z^{x,\alpha}$ is linear in the test color and covariant under joint conjugation, the right side is the trace of $D_{xz}$ times that linear map with all its words conjugated by $G_x(P_x^x)^{-1}$. Thus it contains one scaled word and has deterministic contractions. The identity would generally fail if the colors used different trees.

Use the linearization after (3) on this one word at side $t$. The errors cost $\lesssim d^{3/2}/\lambda$ by (5), since $t^{5/2}/r\lesssim r^{3/2}$. The linear list has $\|\nu\|_{\ell^1}\lesssim d$ from $t^2/r\lesssim r$. It has $\|\nu\|_\infty\lesssim m^{-4}d^3$ since a swept face has bounded multiplicity up to logs, must be within $Cr$ of $x$, and each of $O(r^4)$ possible $x$ costs $\lesssim m^{-4}/r$ on that shell. Thus (1) costs $\lesssim m^{-2}d^2+d/\lambda$, proving (4). The prefix $G_x(P_x^x)^{-1}$ need not be close to identity.


## 3. Moving coefficients through the large seams

Return to the two main ranges. In WM39 (5) take $T\asymp m^{7/8}$ dyadic with small fixed prefactor, $d\asymp m^{1/3}$ and $S\asymp m^{2/3}$. Here $\sqrt\lambda\ll T\ll\lambda^{2/3}$, so [H37 §§1–3](heat37.md) apply within the embedded boxes. We bound each of the three terms there with the exact normalization $|w_x|\le C/m$ of WM39 (4).

**Inner residual.** H37 (5)–(7), (11) give the expansion WM39 (7) through $d$, with remainder of second norm
$$
         \lesssim d^{-1}+\lambda^{-1/3}+T/\lambda+\lambda T^{-2}.
$$
Indeed sum the local shells starting at $d$, charge both real terms and keep the original annulus. The cost after multiplication by $C_x$ and summing is at most this bound times $C_{\log}m^3/\lambda^2$ by Cauchy and the seam count. It vanishes in both ranges. Apply (4) to the retained part at **all** sites. This avoids expanding two long words into areas at once.

**Differentiated coefficient.** For clarity reconstruct the moving frame directly. With $P=P^x$ let $R_y=\operatorname{Ad}_{G_y P_y^{-1}}$ and $B_v=\sum_{e\in G_v}h_x(e)R_{\mathrm{tail}(e)}$, omitting zero multipliers. A positive raw insertion is $h_x(e)\operatorname{Ad}_{P_{\mathrm{tail}(e)}^{-1}} u$ with $u=e_\alpha$. Therefore for $e=(l,r)$, $V_e=G_l U_e G_r^{-1}$,
$$
 D^x_\alpha V_e=((B_l+h_x(e)R_l)u)V_e-V_e(B_r u),\quad
 D^x_\alpha(R_xu)=[B_xu,R_xu].
$$
The inner path derivative brackets its **own** color to zero. On a common outer prefix the first formula contributes a bracket with $V_e-1$. For the other insertions the loop of $R_yR_x^t$ reduces to side $O(s_x)$ using the good inner offset and outer common cell, including $s_x\gtrsim T$. The derivative at identity with all insertions parallel to $R_xu$ pairs to zero against that color. Thus $D^x_\alpha(C_x\cdot R_xu)$ costs $\lesssim g(s_x)$ in second norm as in WM39. Discarding $s_x>S$ here costs
$$
 \lesssim(m^3/\lambda^2)(S^{-1/2}+m^{\gamma-1})=o(1).              \tag{7}
$$
For the retained sites contract $\sum_\alpha u u^t=I$ **before** any frame replacement. Each generator now uses only $R_yR_x^t$. In common-prefix terms or in the derivative of $R_xu$, replace this matrix by $I$ with error $\lesssim b\,g(s_x)$ in first norm since a deviation is already present. The remaining suffix rotations and rooted links are loops of size $O(s_x)$, possibly with long prefixes. The zero-order term vanishes by the same perpendicularity. Apply the linearization after (3), using the actual paths after each swap. No boundary of a second, larger grid need be deleted. The $h_x$ sums along the relevant paths are absolutely bounded, so the normalized $m^{-4}$ average of errors costs $\lesssim b+S^{3/2}/\lambda$. At side $s\le S$ the resulting deterministic elementary list has first norm $\lesssim s$ and maximum weight $\lesssim m^{-4}s^3$, by the seam count within $Cs$ of a swept face and the per-face multiplicity. Hence (1) gives total cost, including errors, at most
$$
       \lesssim(m^3/\lambda^2)
          (b+S^{3/2}/\lambda+m^{-2}S^2+S/\lambda)=o(1).
$$
The largest displayed Taylor cost is $m^4/\lambda^3$.

**Divergence.** Put $f_x=|w_x|g(s_x)$ and $h=\max(7/8,\gamma)$. Shell counting as in WM39 (6) gives
$$
 \|K_T*f\|_\infty\lesssim m^{h-1},\quad
 \|K_T*f\|_{\ell^2}\lesssim M=m^{1+h},\qquad
 \|f\|_{\ell^2}\lesssim m^{1/2+\gamma}.
$$
For the field $A$ called $a$ in WM39 (5), the first two estimates bound the corresponding norms of the entrywise fourth norms. Decompose the matrix $X_z A_y/\lambda$ into short and long terms as in WM39 §2a. The short–short reverse product costs $\lesssim m^2$ before division by $\lambda^2$, by [H37 (10)](heat37.md) with $\sum |w_x|s_x\lesssim m^3$. The long–long term costs $\lesssim m M^2/\lambda^2$ by the Hilbert–Schmidt bound.

There is an improvement for the mixed term. Its long entry at $(y,z)$ is bounded in second norm by
$$
      \lesssim \lambda^{-1}\sum_x f_x K_T(y-x) L_{xy}(z),
$$
where $L_{xy}$ counts the long paths, including the inner generator path **depending on $y$**. The reversed short entry is bounded by $\lesssim\sum_{x'} |w_{x'}|K_T(z-x') L_{x'}(y)$ with $L_{x'}$ its suffix list independent of $z$. Sum over $z$ first. The sum of $L_{xy}(z)K_T(z-x')$ is bounded up to logs. The product therefore costs
$$
  \lesssim\lambda^{-1}\|K_T*f\|_\infty\sum_{x'}|w_{x'}|s_{x'}
       \lesssim m^{2+h}/\lambda .
$$
The bracket and final-face error in the Hessian cost $\lesssim M^2/\lambda$ together. For the transported curl rotate each summand into its own inner frame as in (1), giving norm $\lesssim m^{1/2+\gamma}+M g(T)/\lambda$. Consequently
$$
 \|\delta A/\lambda\|_2^2\lesssim
 \lambda^{-2}\left[
 m^2+m M^2/\lambda^2+m^{2+h}/\lambda+M^2/\lambda+
 m^{1+2\gamma}+M^2g(T)^2/\lambda^2\right]=o(1).                     \tag{8}
$$
For instance $g(T)\lesssim m^{\max(7/16,\gamma-1/4)}$. A full Hilbert–Schmidt estimate on the mixed term would give $M^2\sqrt m/\lambda^3$, which need not tend to zero at the new lower powers. This proves WM39 (4).

## 4. Comparison and crossing

For weights $O(m^{-2})$ on the whole box, (2) costs
$\lesssim b+\sqrt{m/\lambda}+m^{2+\gamma}/\lambda^2=o(1)$. On one coordinate row of three-dimensional support it costs
$\lesssim m^{-1/2}(b+\sqrt{m/\lambda})+m^{1+\gamma}/\lambda^2=o(m^{-1/2})$. Thus the time-odd row proof in PC39 using [AN34 (5), (7)](scalar34.md) still gives the **absolute** constant in the second packet bound. Explicitly, compare the paths to the two open temporal-gauge choices at each crossing. Their difference controls the one-row angular error by (2). The time-odd covariance inequality sums the squares at cost three. The absolute constant matters when sending the annular multiplier to infinity. It does not follow from (1) alone.

Now apply WM39 §3 with fixed exterior enlargement $D$ and a common initial frame. Root gauge averaging permits changing the common trunk since the bounded exterior multiplier misses the roots. Independent rotations of the individual color entries would change the joint law. The real cube remainders after multiplication by $\lambda^2$ are deterministic local cubic lists up to first-norm error $\lesssim b$ by H17.3 and the signed quaternion product expansion there. By (3) their cost $\lesssim(m^3/\lambda^2)(m^{-1}+b)$ vanishes. The first face variation costs $\lesssim m/\lambda$ by the seam sum. The prefix commutator in that variation has deterministic coefficients bounded at fixed $D$ by the prefix identity of W11.2 and is controlled by the packet bound after division by $\lambda$. The cutoff annulus costs $O(D^{-2})+o_D(1)$ by its second-norm coefficient size and the absolute packet bound. The exact normalized Ward equation for the characteristic function therefore has the same coefficient $-\tau\langle f,dd^*\Delta^{-1}f\rangle$ at argument $\tau\in[0,1]$ and error $O(D^{-2})+o_D(1)$. Integrate before sending $D$ to infinity. This retains the averaged exterior statement, with no pointwise claim under conditioning on rare histories.

For [MC35 §4](matching35.md) take the prescribed dyadic $m$, even spatial side $n/m^2\to\infty$, and Perron order. At $\beta=m^{8/3+\epsilon/2}$ for sufficiently small fixed $\epsilon>0$ the comparison applies with $a=4/3+\epsilon/4$. From a common reference prepend a trunk to each first root and the **actual bridge** to reach each second root. Their dot product is then unchanged, including when one tree axis is reversed. Coupling the finitely many shift variables to rounded continuous shifts gives $q_m\to q_*>q$ by the same bounded convergence and two Wick pairings as in AR39. Since $q_m(0)=0$ and $q_m$ is continuous, the first crossing is below this test value. The old-input version follows at $32/11+\epsilon/2$. The four-ray conditioning lower bound is unchanged. There is no use of monotonicity. At the first crossing itself the fixed-positive-energy bands, the ratio after arbitrary diverging physical waits, extra time invariants and identification with a nontrivial continuum theory remain open. In particular a dropped static sector or a small slow component cannot be excluded by this crossing.

**Sources and limits.** Reused [sources39](sources39.md), [OP39](odd39.md), PC39, WM39 and AR39. Re-read the local proofs identified above. Sourav Chatterjee, [A probabilistic mechanism for quark confinement, §12 Lemmas 12.2–3, pp. 32–33](https://arxiv.org/pdf/2006.16229), conditions a straight side with no shared plaquette before taking matrix norms. Its fixed-coupling constant does not provide the varying-coupling estimate used by AR39, which relies separately on [BL27](independent27.md). A limited search for weak-coupling Wilson perimeter fluctuations and Ward expansions found no replacement used here. The default-branch code query for Wilson, Ward and plaquette was incomplete. The open-PR Wilson and Ward query returned the October recovery collection [#10172](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10172). No empirical input. [Finite tests](carry40.py) and [log](CARRY40.txt) target the contractions, area multiplicity, powers and costs that fail under perturbation. No formal or independent verification. A next test is to keep the true suffix distance in (7) and the path changes of (2) for the specific calibration. Bounds at a faster coupling sequence cannot be transferred to its first crossing by continuity alone.
