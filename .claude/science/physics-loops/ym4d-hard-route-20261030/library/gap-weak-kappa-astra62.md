## Repo search

FINISH row 1922, laptop Codex, checkout `42237b10a`. Research text with no audit standing. Paths starting with `library/` or `ym4d-weak-kappa/` are lane-relative.

- **CITED.** Markdown and TeX on `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141` gave no match for the whole labels `PC_V`, `PC_{V}`, `CURV-L`, `gap-weak-kappa`, `gap-weak-curv`, `47.793`, “relative Hessian deficit”, “cubic Rayleigh quotient”, “relative-plaquette coordinates”, or a polar-fibre Hessian and $\kappa>43$. The partial-name hit CURV-lin proves $0\le d C^0d^*\le I$ on a soft fibre at the trivial background. The November 8 search points to the flat energy bound $\|da\|^2\le E_k(a)\le256\|da\|^2$. Both concern the quadratic term. See `pr/10114:.claude/science/toe-ruleset-20261021/agents/ym4d-proof/PROOF.md`, lines 7458–7480, and `pr/10141:research/ym4d/library/fp1.md`, lines 142–168.
- **CITED.** Sussman and Alpoge, with Claude and Codex, bound the fine-link Wilson Hessian error in a physical mass norm. CA-II bounds a centred exponential moment given a Hessian gap. Bałaban's quoted CMP 102b, Theorem 1, controls a minimizing orbit with constants depending on $d,L$. These give no number for this chart. [PX114–118, outline lines 11313–11352](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L11313-L11352) · [CA-II, lines 81804–81818](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L81804-L81818) · [Bałaban quotations, §3](lit-balaban.md)
- **CITED.** Row 1895 sets the cutoff at 43. Row 1901 proves local existence of $\kappa$ and reports a finite-radius guide of 42.2. Row 1913 gives the cubic, the stored pair and guides of 45.91677 (right internal increments) and 43.51410 (left). Its best unrounded guide is 47.79302. The middle-band check uses $P(\text{root marked})\le1/256$ for the mark budget. Its exterior-link test stops below the design price and has no pointwise conclusion at regular $V$. The target-specific prior file is absent. No other owner appeared in `library/open-registry.md`. [Design, §§6.3, 9–10](gap-weak-design-fable.md) · [Row 1901, §§5.2–5.5](gap-weak-curv-fable.md) · [Row 1913, lines 72–105](gap-weak-curv-fable-check-astra62.md) · [Middle-band check, lines 142–179](gap-middle-agy-check-opus.md)

## Plan

1. Read the target inventory, owner rules and registry. Check which part of row 1922 remains open.
2. Match the loss definition in row 1901 to the CURV-L inequality. Trace row 1913's candidate through the index to the source ranges it uses.
3. Extract one configuration and one unit direction, or a direction with an exact norm. Derive an exact comparison with 43. If a computation enters the proof, state and check its trusted base.
4. Save the witness and a rerunnable check. Record the implication for CURV-L and the limits of the result.

## Which constant the test bounds

**PROVED, by the following limit.** Let $F_p$ be the fine plaquette holonomy in the relative chart and $S=\sum_p(1-\mathrm{Re}F_p)$. Put $(W_V u)_p=\mathrm{Im}(F_p(0;V)^{-1}D_XF_p(0;V)[u])$, $B_V=W_V^t W_V$, and $P_V(s)=\{Z:\max_p|(W_V Z)_p|\le s\}$. Row 1901, lines 107–113, requires

$$
D_X^2(-\log F)\succeq y(1-\kappa s) B_V-\kappa'I
$$

for every $y>0$, admitted torus and coarse field with chords at most $s$, every $Z\in P_V(s)$ and every $0<s\le s_0$, for some fixed $s_0>0$. The constants are uniform. Row 1901 proves existence with $s_0\le1/228$. Row 1895 uses this inequality at bare entry with $s_0=1/17$ and the flat frame. The frames agree at $V=1$.

Fix an admitted finite untwisted torus and $V=1$. The stored pair uses fine side nine. Write $W=W_1$. Here $-\log F=yS-\sum_c\log J_c$. Divide the bound at $Z=sX$ by $y$ and let $y$ grow at fixed $s$. All Jacobian and additive terms disappear. For $X\in P_1(1)$, $sX$ is admitted for every sufficiently small positive $s$. At the centre $D^2S(0)=W^tW$. Let $S_3$ denote the homogeneous cubic of $S$. Taylor expansion in $s$ forces

$$
\kappa\ \ge\ \frac{-D^2S_3(X)[u,u]}{\|Wu\|^2}\qquad(\|Wu\|^2>0).
$$

More explicitly, on this fixed flat torus the best action coefficient at radius $s$ is

$$
 k_\Lambda(s)=\sup_{Z\in P_1(s),\,u\ne0}
 \frac{u^t(B_1-D^2 S(Z;1))u}{s\,u^tB_1u}.
$$

Its limit at zero is the supremum of the cubic quotient above. Indeed $P_1(s)=sP_1(1)$. Each selected plaquette bounds its coordinate by one on $P_1(1)$, and $B_1\succeq I$ bounds the unit-energy directions. Both sets are compact on this finite torus, so Taylor's remainder is uniform. The design must cover this one torus and $V=1$ for every sufficiently small $s$.

This is the relative **slope at zero** in row 1901 (K1). The necessary bound holds for any positive $s_0$.

**PROVED, price comparison.** The best value of $s^2(1-\kappa s)$ for $0<s<1/\kappa$ is $4/(27\kappa^2)$. Thus even at zero Jacobian cost the design's sufficient price is at least $675\kappa^2/4$. The design specifies 43 as its decision line. At 43 the formula gives $312018.75$, just below the old $313600$. Equality with the old price occurs at $\kappa=224/(3\sqrt3)$. At 44 the price is $326700$. A lower bound above 44 would settle the old-price comparison with room to spare. This concerns the uniform linear loss through zero.

## The integer test

The 240 rows in `ym4d-weak-kappa/witness.txt` reproduce row 1913. In the source array order the 2,160 signed bytes have SHA-256 `e6f909a9e04c1a0fae215234c9dcd9bbc67fbe7722685f5290b2ca6f550b1231`. Each row gives three integer triples, $x=114X$, $u_0$ and $u_1$. Set $u_2=-u_0-u_1$. At coarse cell $c$ take $u_{(c_3+c_4)\bmod 3}$. All 81 cells use the same $X$. Each phase has 27 cells. This common factor cancels from the quotient. The certificate treats both uniform orders of multiplication for the **internal** increments. Face increments always multiply on the right, as in the quotient $W_f^{-1}W_e$ of row 1878. [Row 1878, lines 132, 199, 214](gap-weak-exterior-astra62.md) · [Row 1913, lines 98–105](gap-weak-curv-fable-check-astra62.md)

**PROVED, reduction to integers.** For the log of a word on a ray, write $ta+t^2b+O(t^3)$. In the quaternion basis $i,j,k$ the product of jets $(a,b)$ and $(c,d)$ is $(a+c,b+d+a\times c)$. Inversion negates both coefficients. These rules follow by multiplication of the exponential series through degree two. A plaquette with jet $(a,b)$ contributes $|a|^2$ to the Hessian at zero and $a\cdot b$ to $S_3$. Indeed its deficit is $1-\cos|ta+t^2b+O(t^3)|$.

Each block path is $A w B$ in the transported frames. Its weight is $1/(81 k!)$ for an offset with $k$ nonzero entries and one ordering of those steps. Let $D=1944=81\cdot24$ and use integer weights $m=24/k!$. For the two words $A,B$ write their jets as $(a,b),(c,d)$. Form

$$
L=\sum m a,\qquad R=\sum m c,\qquad T=\sum m(b+d+a\times c).
$$

The polar mean is the identity precisely when its imaginary part vanishes and its real part is positive. The real part is one at zero and stays positive nearby. Through degree two the imaginary part of each word equals its log in the basis $ij=k$. Thus the two coefficients of $\log w$, multiplied by $D,D^2$ respectively, are

$$
v=-L-R,\qquad q=-DT-L\times v-v\times R.
$$

The first equation cancels the mean linear term. The second cancels the mean quadratic term, including both cross products with $w$. The derivative in $w$ is the identity at zero, so the jets are unique. Row 1878 (2) gives the analytic solution there. This calculation uses the actual polar block from row 1860, lines 25–29. The outline's QC3 averages logarithms of closed transports. [Row 1860](gap-weak-tool-astra62.md) · [Row 1878, lines 34–52](gap-weak-exterior-astra62.md) · [QC3, lines 7976–7987](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L7976-L7987)

Give a coordinate of integer input $h$ the scaled jet $(Dh_i,0)$ and a collective rotation its scaled jet $(v,q)$. The product rule in these units is the same. For the 1,458 plaquettes in three phase representatives let $M(h)$ be the largest $|a|^2$, $E(h)$ their sum of $|a|^2$, and $C(h)$ their sum of $a\cdot b$, all in these scaled units. The two tests for this witness are exactly

$$
M(x)\le(114D)^2,\qquad 2 C(x)-C(x+u)-C(x-u)>43\cdot114D\,E(u)>0.
$$

Indeed $C/D^3$ is the Wilson cubic per three representatives. Polarization gives $D^2 S_3(x)[u,u]=S_3(x+u)+S_3(x-u)-2S_3(x)$. Here $D^2 S_3$ denotes the Hessian. The factors $114$ and $D$ in the inequality restore the units of $X$ and of the flat energy.

For this cell-periodic $x$, the collective rotation's first coefficient is the same on all positive faces of a given orientation. Any fine square crossing in that orientation uses it on two opposite bonds. These terms cancel. Hence $M(x)/D^2$ is an integer. The replay checks this additional identity.

There is a second test with more margin. Write $N=2C(x)-C(x+u)-C(x-u)$, $M=M(x)$ and $E=E(u)$. The rational point $2x/225=(76/75)X$ is feasible if $4M\le(225D)^2$. It gives a quotient above 44 if $2N>44\cdot225D E$. Both comparisons use the same data. For $M,E,N>0$ the largest quotient on this ray is exactly $N/(E\sqrt M)$, attained by the feasible point $Dx/\sqrt M$. The kernel target also tests $N>0$ and $N^2>43^2ME^2$ for this normalized point. This comparison uses integers alone and does not depend on the choice of 114.

## A hand lower bound

**PROVED.** A two-parameter face field gives $\kappa\ge 2/\sqrt{3}$. It works with either internal order. Use the untwisted fine torus of side 12. Row 1901 admits all periods divisible by three. Set all internal links and all links in axes 3 and 4 to one. Repeat the same field at every site in axes 3 and 4. Write $(m,n)$ for the first two coarse indices and $e=(-1)^{m+n}$. Let $b,c>0$. Take these physical crossing logarithms.

| Coarse face | Transverse fine offset | Log on the crossing |
|---|---|---|
| Normal to axis 1 | $v\in\{-1,0,1\}$ in axis 2 | $v(he\,i+tc\,k)$ |
| Normal to axis 2 | $w\in\{-1,0,1\}$ in axis 1 | $-wteb\,j$ |

Every block path sees just one crossing. In each face the three offsets occur equally often. Its mean is the positive real quaternion $(1+2\cos r)/3$ near zero, where $r$ is the length of the log at offset one. Thus $V=1$ exactly. Within a face all logarithms are multiples of the same vector. They commute, so each face quotient has a logarithm exactly linear in $h,t$. The family is a straight chart family $hX+tu$. Along an axis-1 crossing column the base coefficients in a row are $-e,0,e$. The next row starts at $e$. Hence the largest linear chord of $X$ is one.

Per coarse square and per spectator fine site, the flat energy of $u$ is $6c^2+2b^2$. In the axis-1 column the horizontal direction logs have $k$ coefficients $-c,0,c$ in each row. Two interior differences contribute $2c^2$, and the jump to $-c$ contributes $4c^2$. The vertical $j$ coefficients have two interior differences of size $b$. They agree at the row boundary in axis 1 because $e$ changes sign there. The $j$ and $k$ colours are orthogonal. All other curls vanish.

Only a square that crosses both cell boundaries can contribute to $ht^2$. There is one per coarse square per spectator site. A single-cut square uses two commuting links on one face. Its action is $1-\cos|L|$ for a log $L$ linear in $h,t$, so its cubic vanishes. At the double cut the positive word is $e^A e^B e^{-C}e^{-B}$, where

$$
 A=he\, i+tc\,k,\qquad C=he\, i-tc\,k,\qquad B=-teb\,j.
$$

Conjugation sends $C$ to $C+2B\times C+O((|h|+|t|)^3)$. The cubic in the real part of the word is $2 A\cdot(B\times C)$. Since $B\times C=htb\,k+et^2bc\,i$, that cubic is $4ht^2bc$. The Wilson deficit has the opposite sign. Thus $-D^2S_3(X)[u,u]=8bc$ per coarse square per spectator site. Put $c=1$, $b=\sqrt3$ and divide by $6c^2+2b^2$. This proves the bound by hand. It improves the explicit three-face construction in row 1913 and still falls short of 43. [Row 1901, line 33](gap-weak-curv-fable.md) · [Row 1913, cubic test](gap-weak-curv-fable-check-astra62.md)

## What the kernel certificate checks

The generator also builds a field of physical positive-link log coefficients on three cells. For parameters $h,t$ these are the coefficients of $h,t,ht,t^2$, in units $D,D,D^2,D^2$. A different implementation in `ym4d-weak-kappa/Kernel.lean` starts from those proposed link values. It reads each internal tree link and parent quotient. It transports each crossing to the roots and reads the prescribed face quotient. Each tree jet must vanish. The checker orders the 136 internal and 104 face quotients by the rule in row 1913. It requires their two linear coefficients to equal the stored columns at each phase. Every relative log must also have zero $ht$ and $t^2$ coefficients. It then walks the actual fine links along every block path and requires the weighted sum of all four coefficients to vanish on each face. Here the imaginary part of a path and its log agree through degree two. These tests constrain the two first derivatives and the two second derivatives that enter the cubic. The analytic inverse (2) implies that the resulting jets are those of the linear relative-coordinate family at fixed $V=1$. This argument does not require the $h^2$ coefficient.

For a positive fine square with scaled jet $(a,z,m,b)$, the coefficient of $ht^2$ in the Wilson deficit is $(a\cdot b+z\cdot m)/D^3$. The kernel target sums $-2(a\cdot b+z\cdot m)$, the squared direction norms $|z|^2$, and takes the largest $|a|^2$. It covers all 81 offsets, six positive orientations and three cell phases. Per order there are 1,458 square words and $3\cdot4\cdot633=7596$ block paths. The path count per face is $1+8+48+192+384$, grouped by the number of nonzero offset entries. The generated proofs split these into 18 plane totals and 108 partial block sums. The original replay uses one-parameter polarization and expanded words in the chart variables. The kernel source uses fine links, two parameters and four-link squares. The requested numerical trusted base is the Lean 4 kernel with its standard natural and signed integer definitions. The arithmetic lemmas use `decide +kernel`. The generator emits `#print axioms` for the combined result and totals. It uses neither `native_decide` nor a compiled arithmetic oracle. Python supplies candidate values. The identification of the checked words with the Wilson cubic is the hand argument above.

**Execution record, 05:58 UTC.** The final lock attempt was refused. Row 1920 held the machine slot for its SU(2) determinant check, with a lease through 06:58 UTC. The three-hour window ended before the integer replay could run. I found no Lean executable in the active path or at the compiler location in the lane receipts. Xcode and the local container engine could not supply one. The integer replay and the Lean kernel check did not run. I checked the 2,160-byte witness hash, both Python sources for syntax, the replay shell syntax and the local source links.

## Replay

Run these commands at the pinned checkout root. If this is a sparse checkout, the local clone supplies the two lock scripts from the same revision. The driver takes the machine lock before either numeric pass, checks its nice value, and releases the lock on exit. It uses Python integers and the standard library. The data and code are [witness.txt](../ym4d-weak-kappa/witness.txt), [certificate.py](../ym4d-weak-kappa/certificate.py), [kernel_input.py](../ym4d-weak-kappa/kernel_input.py) and [Kernel.lean](../ym4d-weak-kappa/Kernel.lean).

```sh
part=.claude/science/physics-loops/ym4d-hard-route-20261030
work=$(mktemp -d /tmp/ym4d-kappa-replay.XXXXXX)
lab_root=$PWD
if test ! -f scripts/lab_ops.py; then
    git clone --quiet --local --shared --no-checkout . "$work/lab"
    git -C "$work/lab" checkout --quiet 42237b10a -- scripts/lab_ops.py scripts/automation_lock.py
    lab_root="$work/lab"
fi
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1
python3 -B "$part/ym4d-weak-kappa/certificate.py" --lab-root "$lab_root" \
    --emit-dir "$work/proof" --lean lean
```

Omit `--lean` and its argument to replay both integer methods and write `Right.lean` and `Left.lean` without a kernel run. With Lean, each file runs with one worker, a 1,400 MB Lean memory limit and an RSS guard on the driver and child. The generated files contain the physical data, their checks and the axiom queries. On this Mac the priority preflight read +15. The sandbox rejected a data-segment limit. The driver checks its measured RSS ten times per second and also guards a running compiler.

**ARGUED from the earlier guide.** Both orders should cross 43 on the stored pair. **GUESSED.** The unrounded 47.79302 is a guide to the size of the loss. No optimal value follows from one pair. To prove the design bound from above, one would need $\lambda_{\max}\!\left(B_V^{-1/2}(B_V-D^2 S(Z;V))B_V^{-1/2}\right)\le43s$ for every admitted torus, $V$, $0<s\le1/17$ and $Z\in P_V(s)$. This includes the remainder at finite radius. One must also control the log-Jacobian Hessian by the allowed $\kappa'I$.

RESULT: OPEN at 43. PROVED by hand, κ ≥ 2/√3. The rounded witness has no kernel certificate. CURV-L as designed remains undecided.
