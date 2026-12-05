# Repo search

Row 1721. Codex cross-provider check of Claude Fable 5.2's row 1716 at `b77322d92`. Queue designation `gpt-6.2-astra`, xhigh. This research check grants no audit or ladder status.

The lead's 8 November search covered main and PRs 10114, 10133, 10134 and 10141. Its published digest concerns RG and witness obligations. It lists no planar-stability certificate. Row 1721 names no additional off-branch hit, and its task-specific prior file is absent. In the pinned checkout the close hits are row 1708, §§3, 6–7 (the actual equation and test space), and its check, row 1715, §§3–4, 7 (the strong growing root, the distinction between a lower bound and a right inverse, and the gap in the photon inference). I use those results below. Row 1710's literature note credits Gross and Witten and the strong-coupling loop-equation literature. The PS ladder assigns the original certificate to 1716. Rows 1722/1727 concern a changed statement on positive solutions. The open registry lists no competing check of 1716.

I searched the outline chunk and obligation indexes and the CA-I 4.12–4.19 index for the master field, loop equation, one-plaquette model, Legendre polynomials, planar stability and tail lemma. The nearest terms have different definitions. The outline uses a finite SU(2) Wilson action at 240–264, a differentiated heat-kernel tail at 12439–12455, and a two-coordinate angular construction at 28888–28905. CA-I 447–465 gives the finite SU(N) bond and plaquette convention. Credit for these comparisons goes to Ethan Sussman and Levent Alpoge, with Claude and Codex as the authors of their text, at `31a47c543775`. None of these passages supplies (PS) or (TL).

I also searched the YM4D text on fetched main and the four PR refs for the certificate name, Gross–Witten, the one-plaquette twin and master-field planar stability. This search returned no hit. Row 1716, lines 1–17, gives its plan and provenance. The review uses the unreduced 4D words of row 1708, line 40. In the twin the word $p^k$ denotes one matrix power.

## 1. Theorem C and its inputs (lines 18–82)

**HOLDS — PROVED as a lower bound at a given physical field.** Write $P=M\oplus N$. The two displayed row sums are exactly the two parts of the weighted row norm of $I-PL$. Finite rows make the products well-defined. For a finite weighted norm, $v=(I-PL)v+P(Lv)$ gives $(1-\theta)\|v\|\le\mu\|Lv\|$. An infinite residual makes the inequality vacuous. The residual for the selected edge is bounded by the supremum over all edges. This proves (PS) with $\kappa=\mu/(1-\theta)$ once the specified symmetric master field exists. It gives a bounded inverse on the image. It supplies neither existence of that field nor surjectivity onto possible sources. This distinction was already made in row 1715.

The norm-only variant at line 59 also holds. For $b=Lv$, first use $\|v_T\|\le\kappa_T(\|b\|+|L_{TH}|\|v_H\|)$, then insert this in $v_H=(I-ML_{HH})v_H+Mb_H-ML_{HT}v_T$. This gives the stated constants. The two criteria need not order one another. For scalar blocks with $L_{HH}=L_{TT}=M=N=1$, $L_{HT}=2$ and $L_{TH}=0$, the norm-only test passes while the head row of Theorem C costs two. The example in §5 goes the other way.

**Finite specification — HOLDS AFTER CORRECTION (PROVED conditional).** The finite checks need a verified enumeration of representatives and of their actual translated columns. The distance factor in Lemma K works by the triangle inequality. Take absolute values after collecting equal columns. Do not identify columns acting on independent perturbations. For cyclic unbased words a square has a rotational stabilizer which permutes all four edges. No single-edge selector on this orbit commutes with every symmetry. Keep a marked edge or check all needed row types, use translations alone, or prove a symmetry-compatible averaging rule. A list of head shapes is finite. The spatial head itself is infinite. (EN) must enclose a Wilson-limit field that solves all rows. A positive semidefinite relaxation requires valid constraints, including the nonlinear products or a justified relaxation of them. (TL) is still an infinite input.

Line 76's obstruction for the unrestricted weighted space is real. On $p^j$ take both inputs equal to $q^j$ up to winding $n$, zero elsewhere, with $q=a^4$ and the plaquette fixed. The $p^n$ split divided by $q^n$ has modulus $n-1$ (a fixed position weight is harmless). A bound on a single factor at the physical field is a different estimate. Row 1715, §4 already bounds the linear split for $a>1$. The obstruction does not exclude certification in a different space.

## 2. The 4D tail (lines 79–87, 148, 239–242)

**HOLDS — PROVED as a necessary condition for $N=I$.** Use arbitrarily long simple rectangular boundaries. Every possible selected edge occurs once. In the raw-word convention, insertion of either orientation of one of the six incident squares adds four letters, even if adjacent inverse letters result. The twelve words have different signed bond currents, so they remain distinct under cyclic shift. They retain every site of the original rectangle. The split is empty. The last term has length-four columns and cannot cancel these longer columns. Thus every such tail has a row sum at least $12u a^4=6\beta a^4$, where $u=\beta/2$ and $\beta\ge0$. This argument does not apply to reduced words, or to an arbitrary $N$.

**FAILS — PROVED for the sufficiency assertion at line 86.** Choose such a rectangle in the 12-plane and translate it far in direction 3. For every selected edge at least one inserted square reaches one unit farther in direction 3. Its term alone costs $u a^4 e^m$. Take $0<6\beta a^4<1$ and then $m$ large enough for this term to exceed one. Even at $m=0$, $a=1$, $\beta=0$, let a straight path of length $h>2$ return along itself. Any selected edge has its two occurrences with opposite signs. The two ordered splits give, after division by two, the derivative of the product of the two backtracking subloops. Both have $W=1$. At least one subloop is nonempty, so the absolute row sum is at least one. These are arbitrarily long rows. A growing head cannot remove either example. A general preconditioner, or a different proof of (PS), remains possible. A bound on the split need not be an infinite (EN) table.

## 3. The master field and the strong-phase endpoint (lines 89–99, 119–124, 139)

**Master field — HOLDS (CITED for the physical limit, PROVED for the moment identities).** Use the Gross–Witten–Wadia model with action exponent $N\beta\operatorname{Re}\operatorname{Tr}V$. For $0\le\beta\le1$ its eigenangle law is $(1+\beta\cos t)\,dt/(2\pi)$. Hence $W_1=u$, $W_{k\ge2}=0$. For $\beta>1$ the law is
$$
\frac{\beta}{\pi}\cos(t/2)\sqrt{\beta^{-1}-\sin^2(t/2)}\,dt,
\qquad |t|\le 2\arcsin(\beta^{-1/2}).
$$
Thus $s=\sqrt\beta\sin(t/2)$ has density $2\sqrt{1-s^2}/\pi$ on $[-1,1]$, with $E(s^{2j})=\mathrm{Cat}_j/4^j$ by integration. This gives $W_1=1-1/(2\beta)$ and $W_k=E[T_k(1-2s^2/\beta)]$ for every $k$. Here $T_k$ is the Chebyshev polynomial. The two densities agree at $\beta=1$. Physical-limit credit is to Gross and Witten, *Phys. Rev. D* 21, 446–453, and Wadia, *Phys. Lett. B* 93, 403–410, as recorded in row 1710. In this checkout row 1722, §2.1, also obtains these two branches for positive solutions with real $W_1$. An arbitrary formal solution of the recurrence need not be the physical one.

Multiplying the positive-winding rows by $z^k$ and summing gives $G^2+bG=u(z+W_1)$, $b=1+u(z^{-1}-z)$, $S=b+2G$. The boundary term of the even derivative is $\widehat{Lv}=S\hat v-u v_1$. The sign follows from $\sum_{k\ge1}v_{k+1}z^k=\hat v/z-v_1$, with $v_0=0$. This verifies the quartic and its two factorizations, with the square-root branch fixed by $S\sim u/z$.

**Strong range — HOLDS AFTER CORRECTION (PROVED).** For $0<\beta<1$ put $q=a^4$ and $g=(1+\sqrt{1-\beta^2})/\beta$. In the even block and in U(N), $L_0v_k=v_k+u(v_{k-1}+v_{k+1})$. For $1\le q<g$ the neighbor norm is $u(q+q^{-1})<1$. For $q>g$ truncate the homogeneous solution with $v_0=0$, $v_1=1$ and roots $-g,-1/g$. Only rows $K,K+1$ see this cutoff, with weighted defect $O((g/q)^K)$. Each test sequence is bounded.

Line 95 leaves equality open although line 24 claims an exact range. At $q=g$ take $v_k=(-q)^k h_k$, where $h_k=\max(0,1-|k-2K|/K)$. The weighted norm is one and consecutive $h_k$ differ by at most $1/K$. The constant part cancels because $u(q+q^{-1})=1$. The weighted defect is at most $1/K$. The test vanishes near the first row. Equality therefore fails as well. At $\beta=1$, $q=1$ uses the same test and $q>1$ uses the truncated alternating linear solution. At $\beta=0$, the winding operator is the identity.

**SU(N) qualification — HOLDS AFTER CORRECTION (PROVED).** In the strong odd block $L=L_0-\beta u\,e_1e_1^*$, where $e_1^*v=v_1$. The row at $k=1$ has absolute defect sum $2u^2+uq$ with the identity preconditioner. It can exceed one before $q=g$. The full SU(N) range is still $q<g$. Indeed $h=L_0^{-1}e_1$ has $h_k=h_1(-1/g)^{k-1}$ and $h_1=(1-u/g)^{-1}$. Solving $Lv=f$ gives $v=L_0^{-1}f+\beta u h v_1$, and $1-\beta u h_1=\sqrt{1-\beta^2}>0$. Evaluation at $k=1$ is bounded in this norm. This gives a bounded inverse in the odd block. Even projections already disprove the full estimate at and beyond $g$. The raw contraction constant quoted in line 139 is for the even/U(N) block.

The strong-phase row-sum *certificate* can also cover the odd block throughout the open range by taking a finite head. Let $r_\pm=(1\pm\sqrt{1-\beta^2})/2$, $t=r_-/r_+=g^{-2}$. The leading $j$-row determinant for the odd head is $D_j=r_+^{j+1}+r_-^{j+1}$ since it has $D_0=1$, $D_1=1-2u^2$, and $D_j=D_{j-1}-u^2D_{j-2}$. For a head of size $H$, the last column of the tridiagonal inverse gives a weighted leakage in row $i$ of
$$
(uq)^{H+1-i}D_{i-1}/D_H
=(q/g)^{H+1-i}(1+t^i)/(1+t^{H+1}).
$$
For $i\le H/2$ this is at most $2(q/g)^{H/2}$. For $i>H/2$ it is at most $(q/g)(1+t^{H/2})$. Both are below one for large $H$ if $q<g$. The tail has the original tridiagonal sum. This distinguishes the finite-head result from simple contraction at every winding.

## 4. The weak kernel and the tail (lines 97–105, 141–148, 231–235, 245)

**Weak even counterexample — HOLDS AFTER CORRECTION (PROVED), for every $q\ge1$.** Put $x=1-2/\beta\in(-1,1)$, $D(z)=1-2xz+z^2$. The factorization is $S=u(1+z)\sqrt{D(z)}/z$. Setting $v_1=1$ gives
$$
\hat v=\frac{z}{(1+z)\sqrt{D(z)}},\qquad
v_k=\sum_{j=0}^{k-1}(-1)^{k-1-j}P_j(x).
$$
Line 101's sharp-cutoff proof fails. The convolution $2\sum_{j<k}W_jv_{k-j}$ reaches past $K+1$. For example, at $\beta=2$ cut after $K=3$. The row at $k=5$ equals $1/4$, as follows from $W_1,\ldots,W_4=(3/4,1/4,-1/16,-1/16)$ and $v_1,v_2,v_3=(1,-1,1/2)$.

Use the uncut sequence. Set $h(t)=x+i\sqrt{1-x^2}\cos t$, and let brackets denote the average on $[0,\pi]$. Then $P_j(x)=\langle h^j\rangle$. To verify it, sum the geometric series for small $z$ and integrate $1/(1-zh)$ using $y=\tan(t/2)$. The result is $D(z)^{-1/2}$ with value one at zero. Now
$$
(-1)^{k-1}v_k=\left\langle\frac{1-(-h)^k}{1+h}\right\rangle .
$$
Since $|h|\le1$ and $|1+h|\ge1+x$, $|v_k|\le2/(1+x)$ for all $k$. It is an admissible bounded variation, $v_1=1$, and every residual vanishes. The fixed plaquette has the same radius for all windings, so this also treats every $m$. Dominated convergence gives the signed limit $\langle(1+h)^{-1}\rangle=1/\sqrt{2+2x}$. With $v_1=1$ the coefficient of $(-1)^k$ is **negative**, $-1/\sqrt{2+2x}$. Its sign and size depend on normalization.

The stationary point also has a direct check. Set $V_{\rm eff}(t)=-\beta\cos t-2\int\log|e^{it}-e^{is}|\,d\rho(s)$. On the empty arc, differentiation gives $V_{\rm eff}'(t)=-\operatorname{Im}S(e^{it})$, since the boundary value of $1+2G$ is $i\int\cot((t-s)/2)d\rho(s)$. From the upper end of the occupied arc to $\pi$, $S^2=\beta^2(1+\cos t)(\cos t-x)<0$. The branch has negative imaginary part near $\pi$ and hence throughout this interval. The cost increases to its stationary maximum at $\pi$.

**Weak (TL) — HOLDS AFTER CORRECTION as a refutation (PROVED).** Let the head contain $1\le k\le H$ ($H=\lfloor\Lambda/4\rfloor$ for raw length). For $H\ge1$ let $w$ have series $z^H\hat v$. It is bounded, vanishes on the head, and $w_1=0$. Then $\widehat{Lw}=u z^H$. All tail rows vanish exactly. If (TL) held, $(1-\epsilon_T)\|w\|\le |N|\|(Lw)_T\|=0$, whereas $w_{H+1}=1$. With $H=0$ use $v$ itself. This disproves (TL) for every finite head length, every allowed $N$, and every $q\ge1$. No cutoff or assumption about the head inverse is needed. Here the operator is that of the one-plaquette twin.

**Odd block — HOLDS (PROVED).** On a common inversion-even field the last term of $DF$ acts as $+\beta W_k v_1$ on odd windings, hence enters $L$ with a minus sign. For U(N) it is absent. In SU(N),
$$
\hat v=u v_1(1+2G)/S
      =u v_1\bigl[1-(1-z)/\sqrt{D(z)}\bigr],\qquad
v_k=-u v_1(P_k-P_{k-1}).
$$
The first coefficient equals $v_1$, since $u(1-x)=1$. The integral above gives $|P_k|\le1$ and $P_k\to0$ by dominated convergence. The pole disappears, yet the odd kernel survives, including at $q=1$. Multiply by $i$ if conjugate moment variations are required. The $O(k^{-1/2})$ upper envelope at fixed interior $x$ follows by integrating $|h|^k\le\exp[-k(1-x^2)\sin^2(t)/2]$. An oscillatory coefficient need not have a nonzero asymptotic multiple of $k^{-1/2}$. In 4D line 231 correctly identifies the odd correction to $L$ as $-\beta(t_e/n_e)W(l)\sum_{p\ni e}v(p)$, with oriented $p$, provided the field and selection respect inversion. This matrix need not have rank one in 4D.

## 5. Independent exact arithmetic (lines 106–139)

**HOLDS for the printed values (exact comparison, no Lean check).** I used rational coefficients through $k=241$ and checked every master and derivative row $1\le k\le240$. I generated $W$ by integrating Chebyshev polynomials against the semicircle law above. I generated $P$ by a finite binomial sum. Neither input used the recurrence printed at lines 109–113. Here is the core of the calculation, with `beta` a Python `Fraction` and `C` the integer binomial coefficient.

```python
from fractions import Fraction as Q
from math import comb as C

u, x = beta / 2, 1 - 2 / beta
W = [Q(1)]
for k in range(1, 242):
    W.append(sum(Q(k, k+j) * C(k+j, 2*j) * Q(C(2*j, j), j+1)
                 * (-1/beta)**j for j in range(k+1)))
P = [sum(C(k, j)*C(k+j, j)*((x-1)/2)**j for j in range(k+1))
     for k in range(242)]
d, odd = [Q(0)], [Q(0)]
for k in range(1, 242):
    d.append(P[k-1] - d[-1])
    odd.append(u*(P[k-1] - P[k]))
for k in range(1, 241):
    assert W[k] + sum(W[j]*W[k-j] for j in range(1,k)) == u*(W[k-1]-W[k+1])
    for v, extra in ((d, 0), (odd, beta*W[k]*odd[1])):
        assert v[k] + 2*sum(W[j]*v[k-j] for j in range(1,k)) == u*(v[k-1]-v[k+1]) + extra
```

| $\beta$ | $\max_{1\le k\le240}\lvert W_k\rvert$ | $\max_{1\le k\le240}\lvert d_k\rvert$ | $d_{60}$ | SU odd at $k=60$ |
|---|---:|---:|---:|---:|
| $2$ | $3/4$ | $1$ | $-11806528540631371/18014398509481984$ | $-7391536347803839/72057594037927936$ |
| $3/2$ | $2/3$ | $4/3$ | $-1255346726149399814023194512/1570042899082081611640534563$ | $140377920031523590200568760/1570042899082081611640534563$ |

All final six even coefficients, both minima over $200,\ldots,240$, and all printed SU odd samples and maxima agree after rounding. The limits in line 126 and line 129 are $1/\sqrt2$ and $\sqrt3/2$. I also checked the shifted tail rows with $H=8$ and the strong moment and even derivative recurrences through $k=240$.

For the eight-row instance I formed the inverse from leading and trailing tridiagonal determinants, multiplied it by the original matrix, and summed its absolute weighted rows. With $\beta=9/10$, $q=5/4$ the results were

| Block | $\lVert M\rVert$ | $\epsilon_H$ | $\epsilon_T$ | Theorem C bound |
|---|---:|---:|---:|---:|
| even or either U(N) block | $20245053937/2388008704$ | $2330603100/2975682721$ | $369/400$ | $506126348425/4626766864$ |
| SU(N) odd | $64876321262425/5315168210944$ | $8136319689/10381187912$ | $369/400$ | $1621908031560625/10298138408704$ |

Line 59's norm-only product is about $3.638$ in the first block, so that sufficient test indeed fails. The direct even contraction gives $400/31$. For both orientations in SU(N) the first-row defect of the identity preconditioner is $387/400$. The other rows cost at most $369/400$, giving a direct full bound of $400/13$. Thus $109.4$ is also a valid loose bound, although its printed eight-row derivation uses the even operator. All winding weights are integer powers of the rational base $q=5/4$. The 4D specification at line 65 asks for rational $a$, and $(5/4)^{1/4}$ is irrational. The example meets the twin specification with rational $q$. A 4D implementation must allow algebraic weights or choose rational $a$.

The independent arithmetic used Python integers and `Fraction`. The run and exact comparisons are reproducibility evidence. No Lean kernel checked them. Any claim resting on these finite runs alone has the lane label **gap (computation specified, not formally checked)**. The infinite-winding statements above have hand proofs.

## 6. What transfers to 4D (lines 25, 143–148, 229–237)

**Universal inference — HOLDS AFTER CORRECTION (PROVED with matched hypotheses).** A theorem whose hypotheses apply to the weak one-plaquette operator and whose conclusion implies its (PS) or (TL) is false. For (TL) this uses the separate tail vector in §4. A kernel of the full operator alone would allow the defect to sit entirely in the head.

**Blanket prohibition and photon conclusion — FAILS.** A formula can be uniform in dimension while its hypotheses exclude this twin. In the weak twin, $G$ has genuine square-root singularities at the two roots of $D$ on the unit circle. Their coefficient in $S$ is nonzero there. Exponential decay of $W_k$ in winding would extend $G$ past that circle. Hence a method assuming such decay need not apply even to the reduced winding twin. On raw backtracking words, decay in raw perimeter is itself impossible for holonomies equal to the identity. The other five incident squares of a 4D edge also give rows absent from the twin. Row 1715, §§3–4, 7 already explains why a sector kernel or a physical covariance cannot be substituted into the full 4D residual. The split into parity blocks is exact on a common symmetric field. A Coulomb response, its power, the existence of an inverse on those sources, and failure of a particular head or tail check do not follow from that algebra. The small-coupling results attributed to Nissim concern Wilson states, and supply no (PS) constant on arbitrary bounded variations. A raw spatial row bound for the last term must also allow $r(p)-r(l)\le1$.

**Restricted variations — ARGUED proposal, with a PROVED exclusion.** On the weak spectral arc, $f_K(V)=K^{-1}\sum_{k=1}^K(-V)^k$ tends uniformly to zero, since $|1+V|$ is bounded below there. The even zero mode on $f_K$ tends to $-1/\sqrt{2+2x}$. It cannot be a bounded functional on that arc algebra. The odd SU mode behaves differently. With imaginary normalization its analytic moment transform is $2iu[1-(1-z)/\sqrt D]$. Its boundary real part vanishes on the missing arc. At each endpoint it has at most an inverse square-root singularity, integrable also uniformly under radial approach by $|1-re^{i\phi}|^{-1/2}\le C|\phi|^{-1/2}$ for $r\ge1/2$. Its boundary real part divided by $2\pi$ therefore gives a finite signed density on the occupied arc, up to angle orientation. A restriction to bounded arc functionals alone still admits this mode if the test admits odd variations.

**4D weak-side failure of (PS) — GUESSED.** There is no 4D variation with small residual in all rows in row 1716. The stationary-block picture, a plaquette spectral gap, and the proposed large-deviation price are separate hypotheses. The weak-twin refutation gives no verdict on their truth.

## 7. The 4D plaquette series (lines 26, 150–197)

**HOLDS — PROVED through the displayed order as a Wilson Taylor coefficient.** Work first at fixed rank $N>6$, on a box large enough to contain the plaquette and its incident cubes, with free exterior. Expand the normalized expectation in $u=\beta/2$. An action insertion is $Nu(\operatorname{Tr}U_f+\operatorname{Tr}U_f^{-1})$. Compare with a model having one independent Haar plaquette per geometric square.

For any set of faces, a face with a bond used by none of the others can be removed from a Haar integral of trace factors. Conditional on all other bonds its holonomy is Haar. Integration therefore gives its single-face average, including any repeated trace factors on it. Iterate. A set of at most five distinct elementary squares can always be removed this way. Indeed, a surviving face needs a different neighbour on each of its four edges. Neighbours across opposite edges are disjoint. With five faces, each neighbour could meet at most three others, while it needs four.

With six faces, a nonempty remainder must be the boundary of a unit 3-cube. Take a base face and four neighbours, one per edge. Each neighbour misses its opposite neighbour and must meet the other four faces, on distinct edges. The neighbours at consecutive edges must share the edge extending from their common corner. This forces the same signed transverse direction at all four corners. The sixth face must cover the four remaining outer edges. This argument works in 4D since the first transverse direction determines the other three folds.

The denominator through order five therefore agrees with the independent-face denominator. The marked numerator also agrees except when the mark and the five insertions fill one cube. On that cube the link-centre phases force opposite traversals of each edge. The mark fixes the orientation of all five faces. The $5!$ orders cancel the Taylor factorial. Haar orthogonality contributes $N^{-12}$ from the twelve links and $N^8$ from the eight free vertex indices. The prefactor from five action insertions and one normalized trace is $N^5/N$. Each cube contributes exactly $u^5$.

The independent-face reference contributes $u+O(u^6)$. To see this at fixed rank, set $Z_f=\int\exp[Nu(\operatorname{Tr}V+\operatorname{Tr}V^{-1})]dV$. Up to degree six only balanced powers survive centre averaging. For $j\le3$, $\int|\operatorname{Tr}V|^{2j}dV=j!$ by the permutation commutant of the $j$th tensor power (Schur–Weyl duality). Thus $Z_f=\exp(N^2u^2)+O(u^7)$ to that order and $(2N^2)^{-1}\partial_u\log Z_f=u+O(u^6)$. The mark has $2(d-2)$ incident cubes. Consequently
$$
W(p)=u+2(d-2)u^5+O(u^6).
$$
The coefficients through degree five are already rank independent in this calculation. This is a coefficientwise statement. It gives no uniform remainder at order-one coupling and no stability constant.

**Formal row generator — HOLDS as a test (ARGUED for computational evidence alone).** I separately evaluated individual coefficients of the planar equation. I used the edge of **largest** multiplicity, exact rationals, and cyclic reduction for physical $W$. For speed I discarded coefficient $n$ if the sum of absolute signed coordinate-plane areas exceeds $n$ or has different parity. Splitting preserves the sum of the two oriented area vectors. Each deformation adds or subtracts a single coordinate unit. These facts prove the discard rule by induction on order, then on reduced word length for splits. The value at the empty word is one at order zero. Reducing words in a physical trace respects cancellation of inverse bonds. Extending that quotient to all (PS) tests would change the question.

| Run | Coefficients starting at order zero |
|---|---|
| 4D plaquette, through 5 | $0,1,0,0,0,4$ |
| 4D double winding, through 5 | $0,0,0,0,0,0$ |
| 4D $1\times2$ rectangle, through 5 | $0,0,1,0,0,0$ |
| 4D bent pair, through 5 | $0,0,1,0,1,0$ |
| 4D figure eight, through 5 | $0,0,1,0,0,0$ |
| 3D plaquette, through 5 | $0,1,0,0,0,2$ |
| 2D plaquette, through 7 | $0,1,0,0,0,0,0,0$ |

The bent word used signed steps $(2,1,-2,3,-1,-3)$. The figure eight used two coplanar unit squares touching only at one vertex, as the source gives no full coordinates for that word. The results agree with lines 178–188 for these choices. Agreement of several selected rows tests consistency and can miss a shared sign error. The cube calculation uses a different identity. I did not reproduce the author's implementation timings, memory figures or cache counts.

## 8. Cost and formal verification (lines 199–227, 248)

**Reduced rooted counts — HOLDS. Cost of the stated certificate — HOLDS AFTER CORRECTION as a GUESSED scenario.** I recomputed the cyclically reduced rooted counts at lengths $4,6,8,10,12,14,16$ as $48,912,28944,976800,34953120,1302548688,50125332432$. These match all seven printed integers. The calculation used the trace of the nonbacktracking matrix on a torus of side greater than the word length. In the Ihara–Bass determinant identity the adjacency factor gives $B_0=2$, $B_1=A$, $B_n=AB_{n-1}-7B_{n-2}$, evaluated at the lattice adjacency symbol $A=\sum_{i=1}^4(z_i+z_i^{-1})$. The count per site is the constant term of $B_n$ plus 6 for even $n>0$. Ordinary closed words are the constant term of $A^n$. These finite checks used no Lean kernel.

Dividing by $768n$ gives a **lower bound** on the number of length-$n$ orbits after cyclic shift, signed axis permutation and inversion. Fixed points make some orbits smaller. This also omits shorter head lengths. More importantly, (PS) tests raw words. For $n=2h$ their rooted count is exactly
$$
\sum_{h_1+\cdots+h_4=h}\frac{(2h)!}{\prod_{i=1}^4(h_i!)^2},
$$
by equal numbers of positive and negative steps on each axis. At lengths 12 and 16 this gives $357713664$ and $839358285480$. Even with the full quotient there are at least **38,815** and **68,307,153** respective raw-word orbits at those single lengths. The quoted 3,800 and 4.1 million refer to reduced words. A proof that a smaller head suffices would change this comparison.

The two arithmetic estimates in the scenario are $3792\cdot13^5=1,407,943,056$ and $4079209\cdot13^7\simeq2.56\times10^{14}$. Neither is an operation bound for the stated task. A single-visit SU(N) row can have the identity, twelve deformation columns and twelve last-term columns. Splits add more on repeated edges. Aggregation, factorization, parity and sparse multiplication can lower actual costs. A translation-invariant inverse need not have finite range, but translation symmetry alone does not force infinite range either. The required cutoff, degree, coefficient sizes of the preconditioner, accumulated interval error, and feasibility of a particular verifier remain unknown. No estimate proves a hardware or Lean lower bound.

**Proof boundary.** To use such data one needs a proof for the row generator and quotient, outward enclosures of each exact row sum, a master-field enclosure, and an infinite tail theorem. Fixed-point precision of 64 or 128 bits requires bounds for overflow and accumulated widening. If Lean checks an external certificate by kernel reduction, the arithmetic proof trusts the kernel and the stated axioms. A native evaluator adds the compiler/runtime and its native evaluation bridge to that base. Row 1716 supplied no such proof term. The hand proofs and finite experiments here grant no 4D (PS), (TL), or ladder status.

Run records in this session's fresh scratch directory are `verify.py`, `verify.log`, `series.py`, and `series.log` under `/tmp/sa-gap-largen-ps-tool-fable-check-astra62.DrAbFe/`. The durable twin inputs, test formulae and exact comparison values are in §5.

RESULT: Theorem C HOLDS with κ = μ/(1−θ). The identity tail needs 6βa⁴ < 1 in 4D. Sufficiency FAILS. The twin range and weak obstruction HOLD AFTER CORRECTION, including failure at the strong endpoint and bounded weak (PS)/(TL) counterexamples for every a ≥ 1. Exact rows through k = 240 match. The 4D coefficient +4u⁵ HOLDS. The blanket dimension-blind no-go FAILS, the cost is a scenario, and 4D stability remains open.
