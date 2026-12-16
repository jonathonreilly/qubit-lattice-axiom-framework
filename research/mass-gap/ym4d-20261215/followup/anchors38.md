# AN38. A winding character against an arbitrary local observation

16 December 2026 UTC. Working argument by anchors38, integrated by lead37, both OpenAI GPT-6.3 Astra at max, same family, no independent or formal verification. The model here is ordinary isotropic Wilson SU(2) in four dimensions, with its own Perron normalization. The action, scale, sector and observable algebra are specifications. No measured constant or presumed spectral outcome enters.

## 1. A finite one-sided inequality

Use even spatial side $n$ and a based straight spatial winding $f_i$ through the origin, in half-fundamental-trace coordinates as in [CW36](charge36.md). Let $0\le Y\le1$ be any measurable observation supported in the slab $[-w,w]$ of axis $i$, with integer $w\ge0$. The other coordinates, **including time**, can have arbitrary finite extent. Work first on an ordinary time circle containing the observation. Write
$$
 p=\mathbb E Y,\qquad q=w+1,\qquad K=\left\lfloor\log_2(n/(2q))\right\rfloor\ge1.
$$
Then for the unnormalized spin-$j$ character $\chi_j$ of the winding, with $c_j=\max(0,-\min\chi_j)$,
$$
 \mathbb E\chi_j(f_i)Y\ \ge\ -2 c_j p\log(1/p)/K .                 \tag{1}
$$
Use $0\log(1/0)=0$. In particular $\chi_1(x)=4x^2-1$, $c_1=1$. The bound passes to the infinite-time stationary cylinder at **each** finite $n,\beta>0$ on the bounded gauge-invariant cylinders used below. Equivalently take that cylinder from $R=T/\|T\|$ in its stationary representation. No heat hypothesis.

**Proof.** Reflect about spatial slice zero by $J$, with the opposite slice $n/2$ fixed as well. Given the tangential links of the two slices, the two halves have independent reflected laws. Indeed every plaquette belongs to a half or a boundary. Let $U_+$ and $U_-$ be the two half-line holonomies directed from zero to the opposite slice. A cyclic choice of base gives the winding $U_+U_-^{-1}$. For any bounded positive-half reading $H$ including possible boundary dependence and the unitary spin representation $D_j$,
$$
 \mathbb E\chi_j(f_i)H(J\overline H)
 =\mathbb E\sum_{a,b}|\mathbb E[H D_j(U_+)_{ab}\mid\text{two boundaries}]|^2\ge0 .    \tag{2}
$$
The open matrix entries need no gauge choice. Conditional expectation here retains the full boundary link variables.

Symmetrize $Y$ to $(Y+JY)/2$ without changing either side of (1). Let $U$ denote translation by one along $i$ and set
$$
 A_m=m^{-1}\sum_{r=1}^m U^{(2r-1)q}Y,\qquad B_m=J A_m,\qquad C_m=(A_m+B_m)/2.
$$
The based trace is fixed pointwise by translations along its own line and by reversal. Hence $\mathbb E\chi_j(f_i)C_m=\mathbb E\chi_j(f_i)Y$. For $m=1,2,4,\dots,2^{K-1}$ the positive supports lie strictly in the half, since $(2m-1)q+w=2mq-1\le n/2-1$. Exactly $U^{2mq} C_m=A_{2m}$. In particular for $\phi(x)=x\log x$ the expected Jensen deficits telescope,
$$
 \sum_m\mathbb E[(\phi(A_m)+\phi(B_m))/2-\phi(C_m)]
 =\mathbb E\phi(A_1)-\mathbb E\phi(A_{2^K})\le p\log(1/p).
$$
For $a,b\ge0$, the quantity $(a+b)/2-\sqrt{ab}$ is at most twice the corresponding Jensen deficit. Divide by $(a+b)/2$ if positive. With $z=(a-b)/(a+b)$ the left is $1-\sqrt{1-z^2}\le z^2$, while the normalized deficit vanishes to first order at zero and has second derivative $1/(1-z^2)\ge1$. Endpoints follow by continuity. Choose a scale of at most average deficit and use (2) with $H=\sqrt{A_m}$. Only the nonnegative remainder $C_m-\sqrt{A_m B_m}$ costs $c_j$. This proves (1).

For example, conditioning on a local event of probability $p>0$ costs $2\log(1/p)/K$ in the adjoint bound. This relative estimate need not be useful on small events. No independence of different translated observations was assumed.

## 2. Conditional replication on the same continuum subsequence

Write $W_i$ for the spatially averaged winding, $W_S=\prod_{i\in S}W_i$, $s=|S|$. At finite cutoff let the neutral observation $Y$ lie in a spatial box $[-w,w]^3$. The other based windings through the origin belong to the reflection slice of any remaining axis. Iterating (1) with the other squares inside the observation, using $p\log(1/p)\le1/e$ each time, gives
$$
 \mathbb E W_S^2Y\ \ge\ 4^{-s}\mathbb E Y-
 \frac{2(1-4^{-s})}{3eK}-2s\sqrt{31 A/8},\qquad
 A=\tfrac14[(1+4/\beta)^n-1].                                    \tag{3}
$$
Indeed one step on the based squares costs $1/(2eK)$ plus one quarter the preceding error. Replace the based squares only at the end by [CW36 (4)](charge36.md) and telescoping. No interaction has been removed from the Perron law.

Use the joint raw and reflected limits of [CE37 §§1–2](coexist37.md), including any countable family of uniformly bounded local neutral readings as there. Only $n/\beta\to0$, $w=o(n)$ for fixed cylinders, the stated convergence and the static winding property are needed here. The CE37 crossing uses its named earlier existence hypotheses. Let $\mathcal A$ be the raw neutral local algebra including all its time translates. Applying (3) to bounded nonnegative continuous cylinder functions and then extending by density gives
$$
 H_S=\mathbb E[W_S^2\mid\mathcal A]\in[4^{-s},1]\qquad\text{almost surely}.       \tag{4}
$$
In fact $\mathbb E[\chi_j(W_i)\mid\mathcal A,W_{-i}]\ge0$ for each fixed $j$. In (1) put continuous functions of the two other **based** traces into $Y$, then use CW36 (4) and uniform continuity to pass to the averages. This establishes a conditional form of [CE37 (3)](coexist37.md) even if different local phases have different winding laws.

The variable $H_S$ is time-invariant and time-reflection invariant since $W_S$ is static and the conditioning algebra is preserved. For any bounded neutral future word $F$, writing $J_0$ for time reflection and $V$ for the reflected Hilbert map,
$$
 4^{-s}\|VF\|^2\le\|V(W_S F)\|^2
 =\mathbb E H_S (J_0\bar F) F\le\|VF\|^2.                         \tag{5}
$$
Pointwise positivity of a signed reflected product would be invalid. Instead approximate $\sqrt{H_S-4^{-s}}$ in raw $L^2$ by bounded local cylinders translated far enough into the future. Time invariance preserves the error. Reflection positivity applied to their products with $F$ gives the first inequality by Cauchy and passage to the limit. Use $\sqrt{1-H_S}$ for the last.

Thus multiplication by $W_S$ induces a bounded-below intertwiner $M_S$ on the **whole** neutral reflected space into the extension, commuting with time evolution in the sense $T_{\rm ext}(t)M_S=M_ST_{\rm loc}(t)$. The ranges are pairwise orthogonal by the three exact center flips. Since the time operators are self-adjoint, $M_S^*M_S$ commutes with the neutral semigroup. Consequently
$$
       I_S=M_S(M_S^*M_S)^{-1/2}
$$
gives eight mutually orthogonal isometric copies, without assuming a simple local vacuum. Each normalized return ratio on a copied nonzero vector is identical to the neutral one after **every** wait. This concerns the limiting semigroup. It gives an inclusion, with no assertion that the copies exhaust the extension. The extra directions involve loops of diverging physical diameter.

**There is no additional positive spectral support anywhere in this extension.** For any polynomial $g(W)$ the upper-bound proof of (5) works with $H=\mathbb E[|g(W)|^2\mid\mathcal A]\le\|g\|_\infty^2$. This gives a bounded intertwiner $M_g$ even if it has a kernel. The linear span of all these ranges is dense by the definition of the extension and the static nature of all windings. Intertwining a fixed positive-time operator intertwines its spectral projections by bounded functional calculus, hence those of the generator by injectivity of $E\mapsto e^{-tE}$ for $t>0$. A spectral projection vanishing on the local space therefore vanishes on the whole extension. The converse holds by taking $g=1$. This argument requires only bounded static generators, and is separate from the Wilson-specific lower bound for eight isometric copies. Thus a gap above the **whole** kernel is equivalent in the two spaces. Equality of spectral null sets does not imply equality of multiplicities or vacuum simplicity. For a finite nonzero local spectral rank $d$, the eight isometries already give extension rank at least $8d$ on that set.

## 3. Removing the cap in the long-period test

With precisely the additional hypotheses and both period restrictions of [CE37 §4](coexist37.md), let $D_0$ denote the vacuum dimension on its specified translated one-time span. Then on the corresponding subsequence
$$
             \liminf \operatorname{Tr}_{\rm phys}R^b\ \ge\ 8D_0 .              \tag{6}
$$
Take any finite list $F_l$ of fixed equal-time linear combinations whose projections on that kernel are orthonormal, and set $G_l=R^{tm}F_l$ as in CE37. Here $m$ is inverse lattice spacing and $t$ a fixed positive integer. For each $S$, the ordinary Gram of $W_S G_l$ converges at fixed $t$ to the reflected Gram of $M_ST_{\rm loc}(t)VF_l$. Indeed condition on the central slice and put the two $F$ readings at $-tm,+tm$, leaving both windings at zero. In particular no spatial locality of $R^{tm}F_l$ is required. By (5), after taking $t\to\infty$ the smallest limiting Gram eigenvalue is at least $4^{-s}$. The lag-$b$ increments vanish in that order of limits by the band split of CE37 §4 for $G_l$, its static estimate for the windings and boundedness. Thus the normalized lag-$b$ Gram approaches identity on each finite list. Distinct characters have zero cross Gram at both lags. Taking the trace on these orthonormalized trials proves (6), also for infinite $D_0$ by increasing the fixed list. By monotonicity of moment ratios on $[0,1]$, the lower return bound for these trials survives arbitrary preceding waits at each cutoff.

Equation (6) removes the cap of twenty in CE37 (5). It does not deliver a trace upper bound, prove simplicity of the several-time vacuum or identify an interacting limit. In particular the first threshold below sixteen for simplicity on the indicated span is unchanged.

## 4. Controls, proof passages and scope

For a diagnostic with two static neutral phases give each $W_i$ an independent fair sign and, conditionally on the phase, independent endpoint indicators of common success probability $b$. A failure gives zero. Take $b=1/4$ in one phase and $b=1$ in the other. The integer-spin expectation is $b(2j+1)+(1-b)(-1)^j\ge0$. Equation (4) is sharp for the first phase, while the extension need not factor independently of the neutral data. Conversely give the three endpoint indicators independent fair laws and reveal them as local neutral phase labels. The marginal test of CE37 (3) still holds by independence, but (4) fails on phases with a missing coordinate. In particular those labels cannot be realized by the local Wilson limit here.

Tensor the first example with a continuous spectral control having unit-vector measure $E e^{-E}dE$ at energies $E+M$, $E\ge0$, and a separate vacuum. Its return is $e^{-Mt}/(1+t)^2$ by integration. At $M=0$ the unit-increment ratio tends to one, at $M=1$ it stays below $e^{-1}$. The same static factors and (4) permit either behavior. These are comparison models only. The [script](anchors38.py) and [output](ANCHORS38.txt) check the adjoint contraction, detect the reversed orientation error and a displaced averaging block, and test these controls. They do not simulate the Wilson law.

Read Levent Alpöge, Anonymous and Claude in Andrew V. Sutherland's [readable edition](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14), under that revision. The eight rational-distance statements distinguish the line/circle exceptions (four/three) from the coarser four-point alternative and general position, with two bounds, and two versions with twenty controlled anchors. The three Frey–Mazur statements require a compatible full torsion action and a strict prime threshold. The two abelian-variety statements give lists of bounded orders or pairs of Lie hull and form after a basis choice. Finiteness of the actual complex structures would be a different conclusion. Specific proof passages, relative to the indicated project under `projects/` and then `src/P/`, are as follows.

* `05-szpiro-fueter-polya-faltings-cosets`, `DiophantineApplications/RationalDistanceHeights/AnchorDistHeightLEComp.lean` 30–60 keeps five off-locus witnesses when the exception count exceeds four. It first bounds two distances on the selected locus and then restores the full list. In the same directory `HGGDistEqZero.lean` 46–78, 94–108, the squared residual identity controls the missing distance using a **nonzero** anchor separation. See `DiophantineApplications/EffectiveNumberFieldBounds/ComputableJump.lean` 207–239 for the two assemblies. For the unanchored variants compare project 03 `DiophantineApplications/CurveAndDistanceBounds/UniformBounds.lean` 25–44, 54–67 and project 08 `DiophantineApplications/CurveDerivativeSizes/DegreeBound.lean` 51–80. Project 03 `DiophantineApplications/RationalDistanceSets/EncardENat2.lean` 27–30, 52–61 charges a further squarefree bound to sharpen the circle exception.
* `07-polynomial-values`, `SzpiroConjecture/MinimalDiscriminants/Arithmetic.lean` 92–120 absorbs a power of 1920 into eleven extra doublings in the inner exponent and uses the same strict threshold twice. `EllipticGaloisImages/AuxiliaryFunctionBounds/Arithmetic.lean` 12–31, 39–66 retains the degree and discriminant until the final comparison. The role of the common threshold is distinct from identifying an action.
* `01-torsion-lang-silverman-shafarevich`, `EffectiveAbelianVarieties/UniformTorsionBounds/TsubToGrp.lean` 47–65, 75–109 constructs common data and bounds the size and complexity of one list before choosing coordinates for individual objects. Compare `TorsionConjecture.lean` 109–115 there.

The useful operation here is to keep the same reference data through the several restrictions and charge the final change of representation. In (1) the half-line endpoints stay fixed under the spatial averaging of the **other** observation. In (3) the shared origin keeps the other based lines on the boundary before any averaging error is paid. A planar rational-distance identity itself cannot be applied to general Hilbert vectors. After removing one direction the residual vectors need not be collinear, and replacing their Gram determinant by zero would lose exactly such modes. No arithmetic or Lean claim is a premise. No Lean replay.

Prior search covered the pushed Wilson record, CW36 §§2–3, CE37 §§2–4, AT37 §5, SE37 §2, main and open PRs for Wilson windings and a literature search for SU(2) reflection positivity and static-source Polyakov lines. For the transverse estimate and antecedents see CW36 §7, including Christian Borgs and Erhard Seiler. No priority claim.
