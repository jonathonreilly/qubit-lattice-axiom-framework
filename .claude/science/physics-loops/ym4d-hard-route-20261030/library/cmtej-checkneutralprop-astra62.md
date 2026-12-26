# Row 2297 · Check of the one-cube neutral seed

Source revision `a498f5dd298d5ac9ca09eeece4e05367fa9c16ff`. The object under review is row 2281 at `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-neutralprop.md`, with its recorded result at `.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md:2364`. Codex checked the argument by Claude Opus 5.5 against this revision.

**Decision — HOLDS WITH CORRECTION.** Both Proposition 5.1 and Theorem 7.1 hold for the homogeneous Wilson family in the brief. The all-sizes theorem gives the claimed constants on every eligible target, including nondyadic targets. The secondary proof in §6.2 omits the implication from a short thermal sum on one cube to a small Pfaffian pressure defect. A three-direction enlargement supplies it. The finite-coupling claim in T4 also needs a proof beyond the flat limit. The conclusions follow with the repairs in this report.

## Verdicts

CHECKED denotes this row's source and proof check unless a prior checker is named. PROVED denotes a written deduction under its stated inputs. CITED identifies an imported result. ARGUED and GUESSED retain the limits of the original evidence. Source paths for all row numbers appear below.

| Step in row 2281 | Verdict | Decisive evidence |
|---|---|---|
| §5, Proposition 5.1 | **HOLDS** | At $t=64D$, P1 gives the dyadic denominator 15 for output ratio 512. The full thermal lemma reads the cube $(512t)^3$ at time $t$. Both traces subtract the same vacuum. Row 2214, lines 43–50, 65–71, and `CubicDefect.lean`, lines 50–93. |
| §6.1, all twists and the top | **HOLDS** | Erase the temporal star successively in frames 1, 2, 3. Static magnetic trace roots bound each magnetic norm. The neutral periodic vacuum is present. Row 731, lines 418, 503–505, and row 732, lines 167–205, 256–269. |
| §6.2, Pfaffian trace and (I1) | **HOLDS** | The finite character sum selects exactly one electric sector per magnetic part in every frame. Its transfer spectrum is independent of the time length. Row 2206, lines 64–85, and the replay of `kappa_unit`. |
| §6.2, second propagation proof | **HOLDS WITH CORRECTION** | (I1) gives the contraction. To start it at $D=n$ use $\Phi_\kappa(n)\le240\log(1+s_*)$ proved below. The pressure argument gives the rate printed in §6.2. S-w supplies the stronger §7 rate. |
| §§6.2 and 9, neutral Fourier coefficients | **HOLDS** | Each crossed frame has coefficients 0 and $1/4$. These coefficients obstruct the direct unit-trace proof. Row 731, lines 525–539, and the two `neutral_quarter` theorems. |
| §6.2, categorical reading “the neutral trace does not contract” | **FAILS** | At $\beta=0$ all twist integrals and the neutral trace equal one. Its cubic defect is zero. The structural obstruction above survives this counterexample. Row 732, lines 508–514. |
| §7, $N(r)$ to S12 | **HOLDS** | Row 1161, line 215, has the single-cube, single-integer-period hypothesis and explicitly gives $S_\kappa(n/2;n^3)<2^{-18}$ in both branches. Row 1162, lines 158–186, checked it. |
| §7, S12 to S-w for all $X$ | **HOLDS** | $N_s=n/2$ matches both dimensions of the seed. The strict margin $5041\cdot52<2^{18}$ and the nondyadic enlargement give the estimate even when $X$ is odd. Row 731, lines 507–513, and row 732, lines 271–298. |
| §7, neutral block, mass and trace | **HOLDS** | The block with $m=e=0$ contains the common top. Each remaining power is nonnegative and decreases with time. Divide the lattice gap by $a$ and use $2^j>X/(2n)$. Use the zero-tail interpretation if $q=0$. |
| §7, October family and limits | **HOLDS** | Fix one $r$ on the admissible mesh grid, and use one coupling per pair. There are arbitrarily fine good meshes at each of cofinally many refined periods. Row 2245, line 7, and corrected row 2280, lines 149–159. |
| §8 and §12, branches and weakness for Wilson | **HOLDS WITH CORRECTION** | The branch choice is pointwise in the seed coupling. Given $N$, (13) selects I at that coupling. The converse between seeds allows a fixed change of side. Row 1161, lines 146–150, 171–192, 215–227, and row 1162, lines 190–211. |
| §10, T3, row 1948 and original TWIN | **HOLDS WITH CORRECTION** | Equation (13) itself gives the strict negation at every admissible cube at the kink. Row 1952 grades the cited class extension “PROVED GIVEN” at lines 197–241. |
| §10, T3, row 1953 | **HOLDS WITH CORRECTION** | The neutral claim is ARGUED in row 2281. Row 1953 proves the full-trace version. The additional nonlinear curvature term and its all-magnetic covariance bound are identified below. |
| §§5 and 10, T4, strict separation in the class | **HOLDS WITH CORRECTION** | The flat count is exact. One twisted plane already violates strict positivity at the hard-flat endpoint. A fixed-box continuity argument at finite coupling, followed by S-w, establishes strict separation for all sufficiently large finite $\beta$ in $\mathbb Z_2$. |
| §11, original Lean files | **HOLDS** | Eight successful finite statements on the original source. The modified sign count was rejected. Axiom reports and diagnostics are reproduced verbatim below. |

**Scope of the seed.** Fix one concrete October defining-representation SU(2) Wilson family, one witness and its refined period order. Choose a single physical side $r>0$. On an unbounded, cofinal collection of indices with physical periods $P_k\to\infty$, require for **each** such index an unbounded set of jointly good mesh indices $N\in\mathcal N_k$. On each pair, let $a=a_N$, $n=r/a\in4\mathbb N$, $n\ge2^{70}$, and $X=P_k/a\in\mathbb N$. Use the target's finite coupling $\beta_{N,P_k}$ on the auxiliary periodic cube, every twist and every rectangle in that pair's comparison. Use the same Wilson plaquette normalization throughout, including the representation-dimension conversion if the coupling is quoted in the release convention (row 2245, line 7). The additional physical premise is

$$
 \frac{\operatorname{Tr}(P_0T_{n^3}^{\lfloor n/512\rfloor})}
 {\lambda_0(n^3)^{\lfloor n/512\rfloor}}-1\le\tfrac12 .
$$

Here $P_0$ is the average of the eight electric flips and $\lambda_0(B)$ is the full periodic vacuum eigenvalue **of box $B$**. The time extent in the conclusion is $X$. The quantifiers allow discarding a bounded set of periods and taking a mesh subsequence separately at each good period. A single diagonal of pairs does not give these mesh-first quantifiers. At any one qualifying pair the finite theorem actually works for every integer target side $L\ge n$ at that pair's coupling. This supplies the physical targets with $P_k\ge r$ and $L=X$. No transfer between bare couplings enters the proof. CITED row 2245, lines 5–9, row 2279, lines 378–396, and its correction in row 2280, lines 149–159.

## The two main implications

**PROVED · Full pressure to the neutral seed (row 2281, lines 125–145).** Fix finite $\beta\ge0$ and integer $D\ge3$ of either parity. Use the full untwisted periodic $Z$. Write $\Phi_Q(y)=Q^4\log Z(y^4)-\log Z((Qy)^4)$, $A_j=\Phi_2(2^jD)$ and $d_Q(y)=\Phi_Q(y)/Q^4$. From $A_0\le1/100$, row 2214, lines 35–50 and 65–71, gives $A_{j+1}\le70A_j^2$ inside an invariant sublevel. At the exact dyadic side $t=2^6D$, the telescoping sum has weights $16^{-1},16^{-2},\ldots$, hence $d_{512}(t)\le A_6/15$. This is the sharper dyadic clause of P1. Thus

$$
 \Phi_{512}(t)\le\frac{512^4}{1500}(7/10)^{63}
 =\frac{2^{36}}{1050}(7/10)^{64}\le511\cdot3/20.
$$

The abstract lemma `TorusData.thermal_le_phiQ` in `CubicDefect.lean`, lines 50–93, assumes $1\le Q$, $3\le t$ and reads the full spectrum on $(Qt)^3$ at time $t$. The rectangular transfer traces of the same Wilson action realize this torus data (row 2206, lines 42–75). One can also derive the direction of the bound directly. In the three spatial directions, unit spectral multiplicities give $Z(t,(Qt)^3)\le Z(t^4)^{Q^3}$. In the remaining direction write the two traces in units of the same box vacuum. The excited sum decreases from time $t$ to $Qt$, giving $(Q-1)\log(1+\mathrm{th}(t;(Qt)^3))\le\Phi_Q(t)$. At $Q=512$ this bounds the log by $3/20$.

The strictly positive Wilson kernel has a unique positive normalized top eigenfunction. A commuting electric flip preserves positivity and its norm, hence fixes it. A second proof uses $Z_e(v)\le Z_{e=0}(v)$ for every integer $v\ge3$ by Fourier inversion of positive temporal twist integrals, and taking large roots puts a top in the neutral block. Subtract that same one top from both traces. The remaining neutral powers form a submultiset of the full powers. Thus $s(t;(512t)^3)\le\mathrm{th}\le e^{3/20}-1<1/2$. For the printed decimal $0.162$, the geometric majorant used in line 140 proves only the threshold $1/2$. The sharper Taylor bound $e^x\le1+x+x^2/[2(1-x/3)]$ for $0\le x<3$ follows from $j!\ge2\cdot3^{j-2}$ for $j\ge2$. At $x=3/20$ this is $883/760<581/500$. CITED row 2279, lines 87–97, and row 2280, lines 151–159.

Here $n=512t=2^{15}D$ is divisible by four and $\lfloor n/512\rfloor=t$. The estimate itself needs no lower bound $2^{70}$. To name it $N(r)$, require that bound on the good fine meshes and $aD=r/2^{15}$ there. A side bounded above in physical units, as permitted in the more general row 2245 entrance, is not automatically this exact side.

For the variable-side version of row 2245 one can still obtain a fixed admissible seed. If only $aD\le r_0$ is known, fix an integer $R\ge r_0$ in the October physical units. There $1/a$ is an integer. Set $t=64R/a\ge64D$, so $512t$ is the side of the fixed physical cube $2^{15}R$. The nondyadic clause of P1 gives $d_{512}(t)\le A_{j'}/3\le A_6/3$ for $j'=\lfloor\log_2(t/D)\rfloor\ge6$. The fivefold loss still obeys $5\cdot2^{36}7^{64}\cdot20\le511\cdot3\cdot1050\cdot10^{64}$. The rest of §5 applies on the good fine tail. This extension uses row 2214, lines 69–82, and the mesh definition in row 2280, line 151.

**PROVED · Twisted tops and coefficients (row 2281, lines 150–179).** At finite coupling every twisted plaquette factor is strictly positive. In any time direction write a twist as its temporal star $k$ and magnetic part $m$. By (TM-tw), $Z^{k+m}=\operatorname{Tr}(C_kT_m^v)\le\operatorname{Tr}T_m^v$, since $C_k$ is a commuting involution and $T_m^v\ge0$. This erases precisely the bits incident to that direction. Do this in directions 1 and 2, then erase the possible remaining bit 34 in direction 3. All intermediate boxes still have sides at least three, and intersections of electric and magnetic stacks are included. Thus $0< Z^h\le Z^0$ for every one of the 64 twists. For a static $m$, take $v$-th roots on the **fixed** transverse box and then $v\to\infty$. Trace class gives $\|T_m\|\le\|T_0\|$. The $m=0,e=0$ summand contains the positive periodic vacuum, so $\|T^\kappa\|=\lambda_0(B)$.

In each frame the Pfaffian pairs a temporal bit with the complementary magnetic bit. In formulas,

$$
 W_\kappa(v,B)=\tfrac18\sum_{h\in\mathbb F_2^6}(-1)^{\mathrm{Pf}(h)}Z^h(v,B)
 =\sum_m\operatorname{Tr}_{H_m}\!\left(P_{\mathrm{dual}(m)}T_m^v\right).
$$

Here the coefficient of sector $e$ at fixed $m$ is $\tfrac18\sum_k(-1)^{(e+\mathrm{dual}(m))\cdot k}$. Character orthogonality makes it the indicator of $e=\mathrm{dual}(m)$. Row 731 labels magnetic triples by complementary planes, so this is its sector $\chi=m$. The identity holds on every transverse box, independently of side lengths. The direct sum of eight restricted positive trace-class transfers therefore gives an ordinary trace with individual eigenvectors counted once, independent of the time extent. Zero slots can be dropped. For the neutral weight supported on the frame-4 temporal star, crossing to any other axis leaves one overlapping star bit. If the magnetic mask is allowed, the sum over that bit is either zero or two before division by eight. The choice $m=e=0$ gives $1/4$ in each crossed frame. Frame 4 itself is the ordinary projected trace. Row 2206, lines 25–39 and 64–85, uses only (I1) for the contraction. The rectangular trace supplies the single-axis purity, the sum of the four one-axis defects and pressure monotonicity. The $1/4$ coefficient invalidates its direct application to the neutral sector decomposition. It does not prove that every possible neutral contraction is false. CITED row 731, lines 418, 469–491, 497–509, 525–539, and row 732, lines 167–203, 256–282, 495–522.

**PROVED · The primary propagation (row 2281, lines 184–204).** Row 1161 defines $X_{m,e}$ and $s=X_{0,0}-1$ in periodic-vacuum units at lines 46–63. Its finite S12 at lines 215–227 applies to $4\mid n$, $n\ge2^{70}$ and **one** integer $3\le u\le n/512$ with $s(u)\le1/2$. The floor lies in this interval because $3\cdot512\le2^{70}\le n$. At the symmetric $n^4$ every frame sees the same cube by isotropy. For the perturbed periods used by S12, crossed sector traces only have to be nonnegative. A perturbed period may be odd. S12 at the same coupling gives $s_*:=S_\kappa(n/2;n^3)<2^{-18}$ in either branch. Its transverse-frequency floor is used to select the periodic branch, never to obtain this bound. The asymptotic hypothesis $n/u\to\infty$ in the earlier equation (8) is absent from this finite version. CHECKED by Claude Opus 5.5 in row 1162, lines 158–186.

Set $N_s=n/2\ge3$. The box in S-w is exactly $(2N_s)^3$ and its time is $N_s$. Its other inputs are (TM-tw) **and (S)**, the positive trace and crossing lemmas for symmetric boxes with finite lower pressure. Lemma W(d) supplies the latter finiteness. At finite Wilson coupling one has $Z(B,v)\ge e^{-12\beta |B|v}$ in the normalized action and $W_\kappa(v,B)\ge\lambda_0(B)^v$. Put $q=5041s_*$. The cleared comparisons $5041\cdot52<2^{18}$ and $5041<2^{18}$ give $q<1/52$ and the seed threshold. For each $X\ge n$ take the unique doubling index $j\ge0$ with $D=2^jn\le X<2D$. S-w gives

$$
 S_\kappa(D/2;X^3)\le q^{2^j}/71 .
$$

The nondyadic step enlarges each side from $D$ to $X$ at time $D/2$ by Lemma E′, at exponent $2X/D<4$ per side. No divisibility of $X$ by $D$ or by four is used. The source explicitly corrects the older dyadic-factorization argument and proves the all-integer version. CITED row 731, lines 503–517, row 732, lines 271–298, and `gap-crux-restate.md`, lines 207–219.

One extra copy of the top would contribute one to this excess. Thus the top is simple. The summand $T_0|_{P_0H}$ contains it, so the restriction to the neutral subspace orthogonal to that vacuum contains only excited ratios. For each such ratio $b$, $b^{D/2}\le S_\kappa(D/2;X^3)$. Since $D/2=2^jN_s$, this gives $b\le q^{1/N_s}$ and the pair-dependent physical lower bound $m_{\rm pair}=\log(1/q)/(aN_s)=2\log(1/q)/r$ when $q>0$. Take the **single** family constant $m=2\log(52)/r$ for N2. If $q=0$ the excess at every target vanishes and all excited ratios are zero. The same finite $m$ works without a logarithm of zero.

Finally subtract the same one vacuum on the target. The other positive powers have ratios at most one. Since $X\ge D/2$,

$$
 s_0(N,P_k)\le S_\kappa(X;X^3)\le S_\kappa(D/2;X^3)
 \le q^{2^j}/71\le 52^{-P_k/(2r)}/71 ,
 \qquad 2^j>X/(2n)=P_k/(2r).
$$

This last estimate is uniform on each specified mesh set and independent of the period index except through $P_k$. It gives $\lim_{k\to\infty,\ k\ {\rm good}}\limsup_{N\to\infty,\ N\in\mathcal N_k}s_0(N,P_k)=0$. Row 2280 also obtains N1 directly from the positive Wilson kernel. Its corrected positive Gram and two-half test arguments then give, conditional on the October witness and its reconstruction and OPE inputs, one phase with a simple vacuum, nonempty gapped spectrum, and the normalized trace excitation. The phase has atomic weight at least $\liminf Z_0/Z\ge1/8$ on that mesh-first extraction. Identifying it with the publicly selected actor, or assigning this gap to the entire mixture, requires additional evidence. CITED row 2280, lines 5–15, 149–159 and 242.

## The missing entrance in §6.2

**PROVED.** The first missing implication in the alternative route occurs at row 2281, lines 170–175. Lemma E of row 2262 concerns four aspect-two boxes. Row 2245 starts from a bound on $\Phi_\kappa$, whereas S12 controls one thermal sum. The needed direction cannot be obtained by reversing the lower bound on $\Phi$ in S-w, line 511.

Here is a bridge that uses no conclusion of the S-w iteration. For any of the three unit positive ensembles in Lemma W write $g_w(v;B)=\log(1+S_w(v;B))$. Fix $t=n/2$. Doubling one spatial side from $n$ to $2n$ at time $t$ multiplies the upper bound for $g_w$ by $2n/(n-t)=4$. This one-side inequality follows from the crossed trace-power inequality and the bound $(n-t)\kappa(n)\le g_w(t;B)$ on the vacuum-energy deficit. Each application holds the other two spatial sides fixed. Lemma W(d) gives the finite lower pressure required for that argument. CITED `gap-crux-restate.md`, lines 174–190, and row 731, lines 497–513.

Let $B_j$ have $j$ sides $2n$ and $3-j$ sides $n$. Permutation symmetry lets each $B_j$ be read in the frame needed in the pressure telescope. Time monotonicity and $j$ enlargements give

$$
 g_w(n;B_j)\le g_w(t;B_j)\le 4^j g_w(t;n^3).
$$

In each single-axis pressure defect $d_j=-\log\sum p_i^2$ the largest individual weight is $p_0=1/(1+S_w(n;B_j))$. Thus $d_j\le-2\log p_0=2g_w(n;B_j)$ globally. The exact telescope now gives

$$
 \Phi_{w,2}(n)=8d_0+4d_1+2d_2+d_3
 \le 2(8+4\cdot4+2\cdot4^2+4^3)\log(1+S_w(t;n^3))
 \le 240 S_w(t;n^3).
$$

For $w=\kappa$ this upper bound is $<240/2^{18}<1/100$. This supplies the missing pressure premise at physical side $r=an$. Row 2262, lines 83–101, gives $A\le2W$ globally and $(9801/5000)W\le A$ on $A\le1/100$, with the two entrance thresholds $1/200$ and $50/9801$. The numerical factor is the exact ratio $10000/9801$, sometimes rounded to $1.0203$.

Apply row 2206's contraction to this entrance and row 2245, lines 13–52, to the target $X\ge n$. They give a simple top, $S_\kappa(X;X^3)\le(64/1050)\exp[-cX/n]$ and a physical gap at least $c/r$, where $c=\log(10/7)/2$. This proves propagation by the pressure route, with its own constants. It shares the twisted trace and one-side crossing estimates with the primary route. The stronger constants in Theorem 7.1 follow from S-w as above.

**CHECKED · Scope of the obstruction.** In a crossed frame the natural neutral trace is $\frac14\sum_i\lambda_i^v$. With $p_i=\lambda_i^v/\sum_j\lambda_j^v$ its one-direction defect is $-\log\sum_i p_i^2-\log4$, which can be negative on such a weighted spectrum. The Fourier result describes sector coefficients and does not forbid accidental coincidences in the spectrum. At Wilson $\beta=0$ all twist integrals equal one. The projected trace is identically one, has the unit one-level representation in every frame, and its defect contracts trivially. This is a counterexample to the categorical reading of lines 178–180. Row 732, lines 495–514, makes precisely the structural qualification. The trace identities relate sums over sectors. They supply no eigenvector-by-eigenvector map from a pair of opposite fluxes on two halves of a slice to a particular magnetic state in a crossed frame (row 2281, lines 249–259).

## What the flux alternative says for Wilson

**PROVED given S12.** At a given good pair one obtains, on the same $n^3$ cube at time $n/2$, either I, $S_{\rm per}<2^{-19}$, or II, $S_{\rm full}<2^{-18}$. Here $S_{\rm per}$ sums *all electric characters of the untwisted box*. $S_{\rm full}$ sums *the electric-neutral character of every static magnetic box*. Both include the untwisted neutral block and subtract a single periodic vacuum. The symbol “full” in $S_{\rm full}$ refers to the all-twist average and differs from the full untwisted $Z$ of Proposition 5.1. In branch II the nonzero transverse probability is also $<1/1000$. Row 1161, lines 215–227, gives these alternatives, including the stronger Pfaffian bound in I at line 225.

Fix the bare coupling of this pair. For an elementary twist let $\zeta_\beta(b)=Z^{\rm elem}(b^4)/Z^0(b^4)$. With a uniform margin $5041S_{\rm full}(n/2;n^3)\le q_*$, with $0<q_*<1$ in II, rotate the elementary twist to static $m\ne0$. Every electric sector there is bounded by its neutral sector at the same time. The denominator contains the periodic vacuum. Consequently

$$
 \zeta_\beta(b)\le8X_{m,0}(b;b^3)
 \le(8/71)\exp[-b\log(1/q_*)/(2n)]\quad(b\ge n).
$$

In I, use the temporal frame instead. The even vacuum contributes nothing to $1-\zeta_\beta(b)$, and $0\le1-\zeta_\beta(b)\le2S_{\rm per}(b;b^3)\to0$ by periodic propagation. Thus, **given the neutral seed**, branch I is equivalent to

$$
 \liminf_{\substack{b\to\infty\\4\mid b}}\frac{-\log\zeta_\beta(b)}{b}=0 .
$$

The limit here varies the auxiliary size at fixed bare coupling. Its hypothesis is a liminf along multiples of four, with no common rate across couplings. The two branches have incompatible large-$b$ behavior at any fixed coupling. Which branch occurs may vary between good pairs. No branch restriction is required for N1–N3. The openness citation in row 2281, line 218, should point to row 1161, line 192. Lines 196–197 concern an intermediate twist at a size-dependent coupling. CITED row 1161, lines 48–53, 171–183, 192, and row 1162, lines 190–211.

**PROVED · Strength and side changes.** In branch I the pressure bridge just proved, with $w={\rm per}$, gives $\Phi_2(n)<240/2^{19}<1/100$. Therefore $N(r)$ plus (13) yields the ordinary full-pressure entrance at side $r$ on the specified pairs. Conversely, full pressure at side $r$ gives $N(2^{15}r)$ by §5. For the disjunction use the same bridge for $w={\rm full}$ in II. Either branch's stated short tail gives small pressure for its own unit-trace ensemble. Apply P1 and the elementary three-spatial-direction thermal inequality of §5 to that ensemble. The neutral periodic summand contains its top, so it gives $N(2^{15}r)$. This is the converse **allowing an admissible fixed enlargement**. S12 itself has only the forward implication at the original cube. A two-level spectrum illustrates the period issue. With $n=512u$ and excited ratio $b^u=3/4$, the one excited contribution at $n/2$ is $(3/4)^{256}<2^{-19}$ while that at $u$ exceeds $1/2$. This tests a spectral inference only. CITED row 1161, lines 146–150, and row 1162, lines 150–156.

For Wilson SU(2) the premise of the new implication involves the untwisted neutral trace alone. Unless the magnetic alternative occurs, it bounds the combined weight of the seven charged sectors through branch I. Strict separation on the actual SU(2) family would require evidence that the magnetic alternative is realized there. The $\mathbb Z_2$ example establishes separation in the larger class. Universal statements about that class require the actual twist, symmetry and compensated-translation inputs to S12, in addition to rectangular positive traces.

## Coexistence and the discrete gauge control

**CHECKED · T3, row 1948.** At the single coexistence parameter $J_*$, the first inequality of row 1948, lines 543–555, is literally $s^+_{\lfloor m/512\rfloor}>1/2$ for **every** $4\mid m,\ m\ge2^{70}$. The time, vacuum subtraction and spatial box all match $N$. It is the strict trace inequality that negates $N$. The adjacent purity inequality is another consequence. The statement covers the fourth twin at its stated kink and the original TWIN at its transition. Row 1952, lines 197–241, retained the qualification **PROVED GIVEN** the extension of row 1161 (3)–(5) and the explicit-aspect estimate to the positive-type isotropic plaquette class. That check examined the twist constructions and covariance proof but did not redo the general-weight basis-addition and aspect estimates.

**ARGUED in row 2281 · T3, row 1953.** Its cited theorem concerns the *ordinary full* strict thermal seed. A neutral pass can land in the all-magnetic branch. Ruling that out needs finite-volume differentiability for the positive all-twist mixture in a neighbourhood of the kink. A gap at one value of $t$ alone does not supply that conclusion. Row 1953, lines 157–171, already includes the nonlinear derivative for the periodic ensemble.

**PROVED given the same class extension · The missing nonlinear step.** Freeze $b=b_*$ in row 1953. For $w_t=A+e^t B$ with the two positive plaquette weights $A,B$, write $h_t=\partial_t\log w_t=e^tB/w_t$. Its derivative is $h_t(1-h_t)\le1/4$. If $N$ passed at $t_*$, the class extension of S12 would give a strict seed in either the periodic or the all-magnetic ensemble. The strict branch seed on this one fixed box persists on a neighbourhood by continuity of its traces and periodic vacuum norm. Thus S-w gives the common ratio and wrap-tail bounds on the doubling cubes of row 1948, lines 623–633. Use that branch's **positive** twist mixture, evaluating $h_t$ on the signed plaquette in each term. Stack moves transport the sign with the insertion. Its range is $[0,1]$ throughout the neighbourhood, it commutes with the cuts, and its layer kernel is dominated by the positive transfer kernel in every magnetic block. Row 1948, lines 635–659, consequently bounds the per-volume variance of $\sum_p h_t$ uniformly, including the all-magnetic case. This argument is applied at each $t$ and uses only the uniform insertion norm. The second derivative of the normalized log partition function also contains the mean of $\sum_p h_t(1-h_t)$ per site, at most $6/4$ since there are six plaquettes per site. The positive all-twist mixture has the same limiting pressure as the periodic ensemble by the bounded seam-area comparison at lines 615–621, uniformly on a compact neighbourhood. Passing the uniform quadratic second-difference bound to this common pressure contradicts the kink at fixed $b_*$. This supplies the nonlinear argument conditional on the cited class extension. Row 1953 standing alone supplied only the periodic case.

**PROVED · T4 at finite $\boldsymbol{\beta}$ for $\boldsymbol{\mathbb Z_2}$.** Put $z=e^{-2\beta}$, so the one-plaquette weights are $1,z$. For $0<z\le1$ all signed plaquette integrals are strictly positive. In temporal gauge the single-link convolution is $\frac12\left(\begin{smallmatrix}1&z\\z&1\end{smallmatrix}\right)$ with eigenvalues $(1\pm z)/2$. Tensoring over links, inserting the two positive static magnetic half-weights and gauge projecting gives a real positive finite matrix on the slice with strictly positive gauge-averaged kernel. A temporal twist inserts the commuting flip when closing the trace, including in the presence of a magnetic stack. Link-sign substitutions move stack representatives and counting measure is invariant. Permuting axes gives the representation in all frames, even for odd time periods. The positive magnetic vacuum is simple and fixed by every flip. This proves the required version of (TM-tw) for the finite-coupling model.

Fourier inversion of the positive integrals gives $X_{m,e}\le X_{m,0}$. Summing temporal twists first inserts an even projection for their shared bit in a crossed frame. The other incident magnetic bits insert commuting involutions against a positive operator. Removing them successively gives $X_{m,0}\le X_{0,0}$. For compensated translations use the stacks $x_i=n_i-1,\ x_j=n_j-1$. Follow translation in direction $i$ by multiplication by $-1$ on the $j$-links on the swept strip $x_i=0,\ x_j=n_j-1$ for each $m_{ij}=1$. This restores the stacks and commutes with the transfer. After $n_i$ steps the strips give the full cuts $\prod_j C_j^{m_{ij}}$. If $(Me)_i=1$, this is $-I$ on the real sector eigenspace. Since $n_i$ is even, the determinant identity forces even multiplicity. These facts give (3) and (4) of row 1161, lines 44–63. In (5), lines 67–79, a basis addition changes precisely Fourier signs in the already bounded sectors. Lines 215–227 subsequently use spectra in $[0,1]$, these character identities, the symmetric cube and positivity of actual integer-period crossed traces. Thus the finite-coupling $\mathbb Z_2$ Wilson weight supplies each model-dependent input to this proof. This is a check of the hand argument's extension. S12 as *stated* in row 1161 and checked in row 1162 concerns Wilson SU(2).

**PROVED · Strict separation without a low-temperature trace assumption.** At $z=0$ the periodic configurations are flat. On a spatial three-torus their gauge orbits are the eight holonomies. The temporal constraint propagates each orbit only to itself with the same positive weight, and the three flips permute the eight transitively and freely. In periodic vacuum units there is one state in each electric character. On the four-torus there are $2^{V-1}$ choices of a gauge coboundary and $2^4$ classes of flat holonomy, among $2^{4V}$ link assignments. Thus $Z^0=8\,2^{-3V}$ and $\Phi_2=15\log8>1/100$, while $s=0$. A nonzero twist gives zero partition function at this endpoint, since on a coordinate two-torus the product of all ordinary plaquettes is one and a twisted plane requires product minus one. The strict positivity used by S12 therefore fails at $z=0$. This endpoint computation is direct. CITED row 2214, lines 176–191, and row 731, lines 543–549.

To keep strict positivity, fix just one admissible spatial side $b_*$, for instance $2^{70}$. At $z=0$ the normalized all-magnetic excess $S_{\rm full}(b_*/2;b_*^3)$ vanishes because only the trivial twist contributes to $W_{\rm full}=Z^0/8$. At this fixed box every finite trace is continuous in $z$, and the positive periodic norm is continuous down to $z=0$ by finite-matrix norm continuity. The same holds for the neutral sum at $\lfloor b_*/512\rfloor$. For all sufficiently small **positive** $z$, the latter is below $1/2$ and $5041S_{\rm full}(b_*/2;b_*^3)\le q_*<1$ for a fixed $q_*$. No volume-uniform continuity claim was used.

At each such finite $\beta$, S-w applies to $W_{\rm full}$ by the unit positive traces, symmetry and the finite lower pressure (every plaquette weight is at least $z$). The preceding static-twist argument forces $\zeta_\beta(b)\to0$. If full untwisted pressure passed at *any* integer side $D\ge3$, row 2245 §1 applied to the periodic trace would give $S_{\rm per}(b;b^3)\to0$ at that same coupling. The temporal-twist estimate would force $\zeta_\beta(b)\to1$. Hence full untwisted pressure fails at every such $D$.

The neutral seed also holds on **all sufficiently large admissible** $n$ here. Let $u=\lfloor n/512\rfloor$. Once $2u\ge b_*$, S-w on $(2u)^3$ bounds $S_{\rm full}(u;(2u)^3)$ by $q_*^{2^j}/71$, where $2^jb_*\le2u<2^{j+1}b_*$. Its prescribed time $2^{j-1}b_*$ is at most $u$. Apply Lemma E′ three times at time $u$, increasing each spatial side from $2u$ to $n$. This multiplies the upper bound on $\log(1+S_{\rm full})$ by at most $(n/u)^3$, bounded as $n\to\infty$. Since $2^j>u/b_*$ and $s\le S_{\rm full}$, the neutral log trace excess tends to zero exponentially in $u$. This proves the finite weak-coupling control needed for T4 without assuming the quoted estimate $C n^3 e^{-m n/512}$ from a low-temperature expansion. At finite $\beta$ the positive periodic kernel has a simple top. The exact eightfold degeneracy belongs to the hard-flat limit.

## Remaining lines and citation corrections

- **CHECKED · §§0–4 and 11.** In the pinned record, row 2280 has finished. It repairs the comparison on signed cyclic readings and the single-shift argument at arbitrary fixed period. Its corrected one-phase implication holds. Row 2245 supplies the finite port on the October family, and its recorded check distinguishes that family from the Sussman–Alpoge cutoff trajectory. Applying the same finite transfer inequality at each pair does not identify the two trajectories. The formal statement of `thermal_le_phiQ` is at lines 56–58 and its proof finishes at line 93. Row 2281's citation to lines 56–80 cuts that proof short. See `FINISH.md`, lines 2328, 2362–2364, and row 2280, lines 5–15 and 147–159.
- **CHECKED · Prior checks.** Row 1162 checks S12 at lines 158–186 and both directions relevant to (13) at lines 190–211. Its one correction, lines 577–591, is credit for a trial-state level count at row 1161, line 235. It also restores the divisibility and size range omitted from row 1161's summary. Row 731 lists (S) and (TM-tw) at lines 417–418. Row 732 explicitly proves the signed-plaquette trace formula for intersecting stacks, including Pfaffian one, at lines 167–208, checks CL at 220–254, W at 256–269 and S-w at 271–298. Its lines 495–525 correct the inference from general admissibility to integer multiplicities or simple top, an unrestricted no-crossing claim, and an all-limits claim from a single sequence. Its credit correction concerns the earlier mixture argument. The three classified indicator ensembles and the all-integer S-w statement survive. These are prior hand checks. Neither prior check certified S12 for every gauge group.
- **CHECKED · §9.** The stated weighted aspect-two neutral form follows from the full entrance by termwise inclusion and Lemma E. Its propagation remains open. Row 731's (EV-STEP), lines 551–555, asks about $S_{\rm ev}(D;(2D)^3)$ alone and a conclusion along **one** sequence. Row 2281's four-box sufficient condition and every-target conclusion are related, distinct statements. The proof of S12 works at aspect 512. Substitution of aspect two gives $h=(3/2)(3/4)=9/8$, which supplies no small derivative error. This gives no lower bound of 512 on the necessary aspect. Equation (26) of row 1161, lines 377–387, really uses two spatial sizes and also the neutral gap or long-time tail on the larger one. Row 1162, lines 245–256, checks that use. The absence of a model counterexample in §9 and its interface-tension discussion remain ARGUED or GUESSED.
- **CITED · T1, lines 263–266.** The checked strong-coupling input in `FINISH.md`, line 72, is on even rectangles with sides at least 26. Row 2252, lines 183–187, uses it to obtain $\Phi_2(D)\to0$ uniformly on sufficiently large even cubes for $0\le\beta\le816009490/10^9$. This yields the stated test through §5. It does not specify that every $D\ge26$ has already crossed the pressure threshold or give an independent KP proof on odd rectangles. Theorem 7.1 reaches odd target sizes at a qualifying coupling.
- **PROVED for the Gaussian surrogate · T2, lines 44–49, 62–66 and 267–271.** One neutral photon with spatial momentum $(2\pi/n,0,0)$ has $\omega=2\operatorname{arsinh}(\sin(\pi/n))\le2\pi/n$. At $u=\lfloor n/512\rfloor$, its single contribution is $e^{-u\omega}\ge1-u\omega>1/2$ since $\pi<4$. For the $j=3$ aspect-two box at time $D$ the same argument on side $2D$ gives a contribution at least $e^{-\pi}>1/3^4>50/9801$, using $e<3$. Both Gaussian failures follow without a numerical grid. The saved numerical run at $n=2048$ reports a rounded partial sum `1.3951e+07`. Rounding this partial sum up to `1.4e7` does not certify the rounded value as a lower endpoint. All three sampled $n$ are below $2^{70}$. Transferring that numerical ledger to compact Wilson U(1) remains ARGUED. The three original GUIDE scripts were not rerun.

## Kernel replay

**CHECKED on the assigned Mac mini.** The requested SSH alias did not resolve from this checkout. The local hardware identified itself as a Mac mini and had the specified SSD and Lean toolchain. I ran directly there in the new SSD replay directory `r2297`. `memory_pressure` reported 68 percent free before each reported run. The compiler reported `Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`. All runs used the elan Lean binary with `-j1 -M 4000`. The replay copies of both original files were byte-identical to the pinned sources. The new file uses plain `decide` and prints axioms after every theorem. The October release was not built.

| Original theorem | Exact finite statement checked by the kernel |
|---|---|
| `R2281.kappa_unit` | In each mask $K=7,25,42,52$, for every $m\subseteq63-K$ and $e\subseteq K$, count the signs of $e\cdot k+\mathrm{Pf}(k\mathbin{\mathrm{OR}}m)$ mod two for $k\subseteq K$. The positive/negative counts are $(8,0)$ if $e=\mathrm{dual}(m)$ and $(4,4)$ otherwise. Bits are ordered $12,13,14,23,24,34$. |
| `R2281.neutral_quarter` | For each crossed mask $K=7,25,42$ and each allowed $m,e$, count signs of $e\cdot k$ only where $k\mathbin{\mathrm{OR}}m\subseteq52$. The pairs are in $\{(2,0),(1,1),(0,0)\}$. Division of their difference by eight yields $1/4$ or zero. |
| `R2281.neutral_quarter_occurs` | For **each** of those three masks there exists an allowed $m,e$ with pair $(2,0)$. |
| `R2281.pf_counts` | Of the 64 masks, 36 have Pfaffian zero and 28 have Pfaffian one. |
| `R2281.union_K` | Exactly 23 masks are subsets of at least one of the four temporal-star masks. |
| `R2281.phi512_six` | $2^{36}7^{64}\cdot20\le511\cdot3\cdot1050\cdot10^{64}$ in Nat. |
| `R2281.e_bound` | $20\cdot2<3\cdot17$ in Nat. The exponential majorization is a hand inequality. |
| `R2281.q_bound` | $5041\cdot52<2^{18}$ and $5041<2^{18}$ in Nat. |

The counts verify the Fourier coefficients once the hand identification of masks with planes and (TM-tw) are supplied. There is no theorem in these two source files about Wilson spectra, analytic pressure contraction, S12, S-w, the physical seed or reconstruction. The periodic and all-twist averages in the GUIDE and the frame-4 neutral coefficient are also not separate theorems in the replay.

**`R2281.lean`, exit 0.** SHA-256 `578573e8c8aeae91e2291e66c7620555991ac0290d5d6cd6a06559d0e32b9da1`. Verbatim output follows.

```text
'R2281.kappa_unit' depends on axioms: [propext]
'R2281.neutral_quarter' depends on axioms: [propext]
'R2281.neutral_quarter_occurs' depends on axioms: [propext]
'R2281.pf_counts' depends on axioms: [propext]
'R2281.union_K' depends on axioms: [propext]
'R2281.phi512_six' does not depend on any axioms
'R2281.e_bound' does not depend on any axioms
'R2281.q_bound' does not depend on any axioms
```

**`R2281neg.lean`, exit 1 as intended.** SHA-256 `a9dbeb7286696a0d7302a1d8f9474b74d87f6912f55b3e5af369724544fd33a7`. The altered diagonal count asks for one odd sign while retaining the eight even signs. Already $K=7,m=e=0$ has no odd sign. This source omits the positive file's axiom-print commands. Verbatim output follows.

```text
R2281neg.lean:28:67: error: Tactic `decide` proved that the proposition
  (frames.all fun K =>
      (subsetsOf (63 - K)).all fun m =>
        (subsetsOf K).all fun e =>
          if (e == dual m) = true then evenCnt K e m == 8 && oddCnt K e m == 1
          else evenCnt K e m == 4 && oddCnt K e m == 4) =
    true
is false
```

**`R2297.lean`, exit 0.** SHA-256 `bfab716ea960c821fc83151e5f8c9c97ba7f9ce34407703e32d33a199f0a6488`. Each supplemental statement is a closed Nat proposition. `sizes` checks the side products, divisibility, floor threshold and denominator conversion. `exponential_rounding` checks $23\cdot38+9=883$, $20\cdot38=760$ and $883\cdot500<581\cdot760$. `pressure_rounded_side` checks the fivefold numerator in the nondyadic P1 bound. `pressure_bridge` checks the weighted sum 240, $240\cdot100<2^{18}<2^{19}$ and the two cleared inequalities placing $10000/9801$ strictly between $10203/10000$ and $10204/10000$. `control_constants` checks the flat multiplicities, the comparison $15\cdot7\cdot100>8$ for $\log8\ge1-1/8$, the photon comparisons and the aspect-two fraction. `two_periods` checks $2\cdot3>4$, $2\cdot256=512$ and $3^{256}2^{19}<4^{256}$. Verbatim output follows.

```text
'R2297.sizes' depends on axioms: [propext]
'R2297.exponential_rounding' does not depend on any axioms
'R2297.pressure_rounded_side' does not depend on any axioms
'R2297.pressure_bridge' does not depend on any axioms
'R2297.control_constants' does not depend on any axioms
'R2297.two_periods' does not depend on any axioms
```

## Sources and research decision

All row and file citations above refer to the stated lines of the following pinned repository sources. The short link labels open the files relative to this report, and their titles give the repository-relative paths.

- [731 · gap-flux-exercise.md](gap-flux-exercise.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-flux-exercise.md") · [732 · gap-flux-exercise-check.md](gap-flux-exercise-check.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-flux-exercise-check.md") · [1161 · gap-solve9-astra62.md](gap-solve9-astra62.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve9-astra62.md") · [1162 · gap-solve9-check-opus.md](gap-solve9-check-opus.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve9-check-opus.md")
- [1948 · gap-select-astra62.md](gap-select-astra62.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-select-astra62.md") · [1952 · gap-select-astra62-check-opus.md](gap-select-astra62-check-opus.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-select-astra62-check-opus.md") · [1953 · gap-wpar-astra62.md](gap-wpar-astra62.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-wpar-astra62.md")
- [2206 · cmte-contraction-opus.md](cmte-contraction-opus.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-contraction-opus.md") · [2214 · cmte-pressure-opus.md](cmte-pressure-opus.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-pressure-opus.md") · [2245 · cmteh-thermalport-astra62.md](cmteh-thermalport-astra62.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-thermalport-astra62.md") · [2252 · cmteh-nexito-astra62.md](cmteh-nexito-astra62.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-nexito-astra62.md") · [2262 · cmtei-boxgap-fable.md](cmtei-boxgap-fable.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-boxgap-fable.md")
- [2279 · cmtei-oneneutralphase-opus.md](cmtei-oneneutralphase-opus.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-oneneutralphase-opus.md") · [2280 · cmtej-checkoneneutralphase.md](cmtej-checkoneneutralphase.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-checkoneneutralphase.md") · [2281 · cmtej-neutralprop.md](cmtej-neutralprop.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtej-neutralprop.md")
- [Theorem S and E′ · gap-crux-restate.md](gap-crux-restate.md ".claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-crux-restate.md") · [TorusData · CubicDefect.lean](../ym4d-term/GapChain/CubicDefect.lean ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-term/GapChain/CubicDefect.lean") · [Row ledger · FINISH.md](../FINISH.md ".claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md")
- [Photon ledger · g2_photon.out](../ym4d-cmtej-neutralprop/g2_photon.out ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtej-neutralprop/g2_photon.out") · [Photon script · g2_photon.py](../ym4d-cmtej-neutralprop/g2_photon.py ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtej-neutralprop/g2_photon.py")
- [Positive replay source · R2281.lean](../ym4d-cmtej-neutralprop/R2281.lean ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtej-neutralprop/R2281.lean") · [Negative control source · R2281neg.lean](../ym4d-cmtej-neutralprop/R2281neg.lean ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtej-neutralprop/R2281neg.lean") · [Supplemental source · R2297.lean](../ym4d-cmtej-checkneutralprop-astra62/R2297.lean ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtej-checkneutralprop-astra62/R2297.lean")

The external problem statement asks for a nontrivial four-dimensional quantum Yang–Mills theory with a mass gap for every compact simple gauge group. The finite conditional implication here concerns SU(2) and one October phase under the cited extraction assumptions. [Jaffe and Witten, §4, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6)

RESULT: HOLDS WITH CORRECTION. PROVED, conditional on the stated Wilson transfer and October-family inputs, that full pressure at physical side $r/2^{15}$ implies $N(r)$, and that $N(r)$ at the actual jointly good couplings gives N1–N3 on every qualifying target $P\ge r$, with one mass bound $2\log(52)/r$ and $s_0\le52^{-P/(2r)}/71$. No K2 remains in either implication. The missing entrance in §6.2 is repaired. A universal prohibition on neutral contraction fails at $\beta=0$, and strict twist positivity fails at the hard-flat $\mathbb Z_2$ endpoint. Strict separation holds at sufficiently large finite $\mathbb Z_2$ coupling. For Wilson the seed forces the periodic or the all-magnetic branch pair by pair, and (13) selects the periodic branch under the seed. FIRST UNPROVED PHYSICAL STEP: establish $N(r)$ for one fixed admissible physical side on the actual October family, with arbitrarily fine good meshes at each of cofinally many refined periods.
