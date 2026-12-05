# Check 1960: line-by-line check of row 1959 (gap-wpar-class-astra62)

Row 1960. Checker: Claude Opus 5.5 (Anthropic). Target: `library/gap-wpar-class-astra62.md`, row 1959, written by gpt-6.2-astra at max effort (OpenAI). This is a cross-provider check. It is research text. This check grants no status.

Sources read in full: the target (411 lines), `ym4d-wpar-class/check_layers.py`, `ym4d-wpar-class/Arithmetic.lean`, and check 1958 (`library/gap-wpar-astra62-check-opus.md`). Read in part, for cited inputs: row 1953 (`library/gap-wpar-astra62.md`: (7), (13), the $D_{\rm link}\le2^{22}(S+E)$ proof at L245-L253, the Laplace bound at L361); row 1924 (`library/gap-middle-arch-fable.md` L228, the statement of (W-par-LF)); row 1751 (`library/gap-cont-ct4-fable.md` L56-L95, head, norms and (W-par)).

Method. I re-derived each step by hand. For (3) and (4) I wrote an independent exact computation (scratch, not committed). It builds the side-three stencil from the explicit list of the seven paths, in all four input directions. It forms the full $4\times4$ coarse dual covariance $C=I+81^{-1}\sum_m Q(k_m)M^+(k_m)Q(k_m)^*$ at coarse momentum $(\pi,0,0,\tau)$ in the cyclotomic field. It does not use the note's reduced row entry, its alias classes or its Chebyshev identity. A second exact script decided the finite inequalities and exponent identities with integers and fractions. Floats were guides only.

## Verdict table

| Item | Note lines | Verdict |
|---|---|---|
| 1a. Mixed difference, cancellation of range-$R$ terms, (6) | 137-147 | HOLDS |
| 1b. Scalar polarization, (3) | 56-94 | HOLDS (independent exact check, periods 4-12) |
| 1c. Sign and size of the layer coupling, (4) | 96-121 | HOLDS |
| 1d. Uniformity in torus size (gap of check 1958) | 125-131, 180-193 | HOLDS WITH CORRECTION (scope sentence; see 1d) |
| 2a. Tree gauge, minimizer size, Taylor budget (7)-(8) | 149-186 | HOLDS |
| 2b. Finite-$y$ Laplace step and (5) | 188-193 | HOLDS |
| 2c. (9), infinite-range tails, sharp quadratic range | 195-218 | HOLDS |
| 3a. One-step theorem for the maps (10), (11), the pole | 222-284 | HOLDS |
| 3b. Fixed-depth tangent (12), $2L^3$ poles, (13) | 288-339 | HOLDS |
| 3c. Actual side-three chain has tangent (12) | 341-347 | HOLDS (fixed-depth sketch; constants not explicit) |
| 3d. Finite list of shapes; linear independence | 349-361 | HOLDS |
| 3e. (14) and sharpness of the order $L^3$ | 363-385 | HOLDS |
| 4. Consequences for the weak return | 387-399 | HOLDS WITH CORRECTION (scope; see 4) |
| 5. Script and Lean file | 403-407 | Script HOLDS (rerun, exit 0). Lean file states the finite arithmetic only (see 5) |
| 6. Summary and RESULT line | 409-411 | HOLDS WITH CORRECTION (name the cube in the numerical claim) |

No item FAILS. I found no GAP in a PROVED step.

## 1. The quadratic interaction between two time layers

### 1a. Mixed difference and (6) — HOLDS

- The fields $B^0$ and $B^t$ change only the $n^3$ direction-2 links at base times $0$ and $t$. For $1\le t\le n/2$ the cyclic distance of these times is $t$. A summand of $H_y$ with temporal diameter at most $R<t$ cannot read links at both times. If $F$ does not read layer $t$, then $F(W_{B^0+B^t})=F(W_{B^0})$ and $F(W_{B^t})=F(I)$. So $\Delta F=0$ at every amplitude. No derivative is used. Correct.
- The vacuum constant has coefficients $1,-1,-1,1$. It cancels. Correct.
- Each remainder term that reads both layers gives at most $4\|R_X\|_\infty$. Sum over terms that hold a layer-0 link: at most $4n^3r_y$. The restricted form (terms that also touch layer $t$) is the same sum. Correct.

### 1b. Equation (3) — HOLDS

- Decoupling. At $p_2=0$ the reflection of coordinate 2 fixes the momentum. Component 2 is odd and components 1, 3, 4 are even. The coarse gradient direction $(e^{i\pi}-1,0,0,e^{i\tau}-1)$ has no component 2. So the precision on component 2 is the reciprocal of the dual value. Correct.
- Row entry. In row 2 the transverse out and return bonds of each detour have the factor $1-e^{3ik_2}=0$. The longitudinal factor $1+z_2+z_2^2$ kills the aliases with $k_2\ne0$ and equals 3 otherwise. The detours give $(1/24)\cdot2\sum\cos k_h$. So the entry is $3(3/4+\sum\cos/12)=3(1-D/24)$. Correct.
- Alias sum. $81^{-1}\cdot9(1-D/24)^2/D=9^{-1}(1/D-1/12+D/576)$. With mean $D=6$ the constant is $1-7/32=25/32$. The cosines $\cos k_1\in\{1/2,-1,1/2\}$ and $\cos k_3\in\{1,-1/2,-1/2\}$ give $c\in\{3/2,3,9/2\}$ with multiplicities $2,5,2$. The $\cos k_4$ are the roots of $T_3(v)=4v^3-3v=u$. So $\sum_{m_4}1/D=P'(c)/(2(P(c)-u))$. Then $P=9,99,351$ and the residues are $2\cdot24/18=8/3$, $5\cdot105/18=175/6$, $2\cdot240/18=80/3$. Correct.
- The phrase "coarse-to-fine unit-wave normalization is $3^{-2}$" (L82) is loose. The per-alias factor is $3^{-4}$; times the squared factor $9$ it gives $1/9$. The displayed formula is right.
- Independent exact check. My computation agrees with (3) **exactly** at every time frequency for periods $n=4,6,8,10,12$. It also confirms $C_{2i}=0$ for $i\ne2$ (the decoupling) and the gradient identity $Q(k)v(k)=z^3-1$ on all 81 aliases. The note's script agrees with (3) on periods 4, 6, 8 by a different route (fine time-domain systems). The two routes share only the path definitions of row 1953.

### 1c. Equation (4) — HOLDS

- $C'(u)=\sum{\rm res}_i/(p_i-u)^2>0$. One-sided limits and $C(\infty)=25/32$ give one zero in each of $(9,99)$, $(99,351)$, $(351,\infty)$. The numerator is cubic, so there are no others. Correct.
- $C(10)<0<C(15)$ and $C'(r)<8/3+(175/6)/84^2+(80/3)/336^2<4$ on $(10,15)$: exact. Guide: $r_1\approx11.24$, $r_2\approx132.1$, $r_3\approx390.6$.
- $K=32/25-\sum_i[C'(r_i)(r_i-u)]^{-1}$ and the series of $1/(v-\cos\tau)$ give $\hat K_j=-\sum_iA_ih_i^{|j|}$ for $j\ne0$, all negative. Sampling sums one residue class. Keeping $j=t$: $A_1>(1/4)(1/15)$ and $h_1>1/30$. So $-K^{(n)}_t>30^{-t}/60$. Correct.
- The bound holds for every $n$ and every $1\le t\le n/2$. My exact check confirms it on periods 4 to 12; the smallest margin is a factor 15.6.

### 1d. Uniformity in torus size — HOLDS WITH CORRECTION

The question from check 1958 was whether the constant in $r_y\ge c\,y$ is uniform in the torus size. The answer here has two parts.

- The **quadratic** layer coupling is uniform: (4) is independent of $n$.
- The **nonlinear** constant in (5) is $c(n,t)=2^{-149-15t}n^{-14}$. It is explicit. It is not uniform: it falls like $n^{-14}$, because (7) is a global sum and the minimizer radius grows like $n^{3/2}$. The note does not claim uniformity.

Uniformity is not needed for the exclusion. For a head of range $R$ take $t=R+1$ and one fixed cube $n=\max(4,2R+2)$. A class whose remainder bound is $o(y)$ on that cube is excluded. So 1958's per-torus objection is removed for $o(y)$ budgets and for heads of any shape within range $R$ (1958's other limit, one-plaquette heads, is also removed). It is not removed for a budget $\varepsilon y$ with fixed $\varepsilon\ge c(2R+2,R+1)$. The note says this in effect at L208-L218 ("a tail of order $y$ above (5) is compatible"). Correction: the abstract (L13) and the RESULT should say that the explicit constant decreases with the cube side and that one cube per range suffices.

## 2. A bound for the nonlinear marginal at finite coupling

### 2a. Minimizer size and the Taylor budget — HOLDS

- Identity trial: $S=0$, $E=\sum(1-\cos\epsilon B_e)\le n^3\epsilon^2$ for the two-layer field. Correct.
- (7) gives $\tfrac12|U-U^0|^2\le2^{22}n^3\epsilon^2$, so chord at most $2^{11}\sqrt{2n^3}\,\epsilon$. Reference within $\epsilon$. Angle at most $(\pi/2)$ chord. So $|\log U|\le2(2^{11}\sqrt{2n^3}+1)\epsilon\le2^{14}n^2\epsilon$ for $n\ge4$ (exact on $4\le n<2000$; the general case is clear). Tree links are $I$. Correct.
- Linear analogue of (7): put $U=\exp(vTa)$, $W=\exp(vTB)$, divide by $v^2/2$, let $v\to0$. The gradient shift that fixes the centres preserves $da$ and $Qa$. With $\|B\|^2\le2n^3$ and $|a^0|\le1$ the trial logs also have norm at most $d_1$. Correct.
- Path products: $|f(1)-1-\sum X_i|\le m^2d_1^2/2$. Face: $|U_p-1-(da)_p|\le8d_1^2$, both lengths at most $4d_1$, squared lengths differ by at most $64d_1^3$. Pin: $|A-1-Qa|\le13d_1^2/2$ (the note keeps $25/2$, also valid). $1-|A|\le1-{\rm Re}A$ since $Qa$ is imaginary. $|M-1-Qa|\le25d_1^2$; chord $\le11d_1$; linear length $\le6d_1$ (true value $\le9d_1/2$); vector difference $\le26d_1^2$; squared lengths $\le26\cdot17\,d_1^3<512d_1^3$. Total $486\cdot64+4\cdot512=33152<2^{16}$. So $|2I-\epsilon^2q|\le2^{58}n^{10}\epsilon^3$. All exact. Correct.
- Lower bound with three colours: the quadratic form for a one-colour $B$ separates into the colour-$T$ problem and two nonnegative squares. Correct.
- Cross term: $q(B^0,B^t)=n^3K^{(n)}_t$ in counting norm. I re-derived the factor: $q(\beta e^{iP\cdot J})=n^4K|\beta|^2$ and $B^h$ has time coefficients $n^{-1}e^{-i\tau h}$. So $\Delta I=\epsilon^2n^3K^{(n)}_t+$ error. Correct.
- With $\epsilon=2^{-64}n^{-7}b_t$: $d_1<1$, and $2^{61}n^{10}\epsilon^3=n^3\epsilon^2b_t/8$ exactly. $30^{-t}/60>2^{-5t-6}$. Correct.

### 2b. The finite-$y$ step and (5) — HOLDS

- The Laplace bound $0\le-\log Z-yI\le2^{12}n^4(1+\log y)$ holds at **every** field for $y\ge1$. The ball argument of row 1953 works around any minimizer, and check 1958 confirmed the constant per site. The pin normalization is field independent and cancels.
- Two positive coefficients, so the upper error of $\Delta$ is at most $2^{13}n^4(1+\log y)$. Then $\Delta(-\log D_y)\le-(3/4)yn^3\epsilon^2b_t$, and (6) gives $r_y\ge y\epsilon^2b_t/8=2^{-149-15t}n^{-14}y$. The threshold: $2^{16}n/(\epsilon^2b_t)=2^{162+15t}n^{15}$, and $1+\log y\le2\sqrt y$ gives $y\ge2^{326+30t}n^{30}$. All exponent identities checked exactly on a grid of $(n,t)$.
- Example $t=64$, $n=128$: threshold $2^{326+1920+210}=2^{2456}$ and bound $2^{2456-149-960-98}=2^{1249}$. Exact. The cube is $128^4$ coarse; the RESULT line should name it.
- The small fields are legitimate at finite $y$. The amplitude $\epsilon$ is fixed by $(n,t)$ before $y$ is chosen. The only $y$-dependent error is the Laplace error, which is uniform in the field. No order of limits is hidden.

### 2c. (9), tails and the sharp quadratic range — HOLDS

- (9): with $t=\lfloor a\log_2y\rfloor$, $n=2(t+1)$, the unsquared threshold holds eventually since $15a<1$. The quotient by $y^\gamma$ grows like $y^{1-\gamma-15a}$ over a power of $\log y$. This needs the budget uniform in the box, as the note states. Correct.
- Tails $Aye^{-\mu t}+o(y)$ with $\mu>15\log2$: terms that touch both layers have diameter at least $t$; the comparison $2^{-149-15t}(2t+2)^{-14}\le Ae^{-\mu t}$ fails for large $t$. Correct.
- Sharp quadratic range: all $A_i>0$, $h_i\le h_1$. The missing coefficient bounds the uniform error from below; truncation bounds it from above. Correct. Guide: $\log_2(r_1+\sqrt{r_1^2-1})\approx4.49$. So the quadratic rate is about $0.22\log_2y$, against $(1-\gamma)/15$ from (9). The note labels this as a symbol-norm statement. Correct.

## 3. Other block maps and local auxiliary fields

### 3a. One-step theorem for (10) — HOLDS

- (11): the coarse source has $p_2=0$, so it vanishes on coarse gradients and its pullback is transverse. The fine precision on transverse fields is $D$. Correct.
- Hard tangent: if the sum were zero then $Q^*J=0$, so $J\notin{\rm range}\,Q$ and the hard tangent would be infinite at $J$. Correct.
- Continuation: $\cos((2\pi m_4+iv)/L)$ is real only for real angle $0$ or $\pi$; only $m_4=0$ gives a zero. The two smallest $c$ come from $k_2=k_3=0$, $k_1=p/L$ and $(p-2\pi)/L$; any other alias costs at least $1-\cos(2\pi/L)$. Correct.
- At $k_2=0$ the reflection identity $q_i(Rk)=-q_i(k)$ for $i\ne2$ holds as a Laurent identity, so these $q_i$ vanish on the continued branch too. With real coefficients and time reflection the numerator is $w^{-d}|f(z,w)|^2\ge0$. Correct.
- $F(\theta)$: $\cosh(2\,{\rm arsinh}\sin(\theta/2))=2-\cos\theta$. $F$ is real analytic, tends to $L$ at both ends, so it has finitely many zeros. An open interval of rational $p$ avoids both zero sets. Correct.
- Reality between the poles: $C_L$ is rational in $Y=b^L$, inversion symmetric and real on $|Y|=1$, so $\overline{C_L(\bar Y)}=C_L(Y)$. The sign change from $-\infty$ to $+\infty$ forces a zero, so $1/C_L$ has a finite nonzero pole. Correct.
- Tori: (6) with $r_y/y\to0$ along a sequence and $y\to\infty$ before $\epsilon\to0$ gives a zero cross term at time distance $>R$. Interpolation at $2R+1$ fixed roots of unity and common cubes gives a Laurent identity on all roots of unity, hence a rational identity. This contradicts the pole. The infimum over decompositions is handled by near-optimal choices. Correct.
- Scope (not an error): the cube is not explicit for general $Q$. The pin strength must be proportional to the input coupling ($0<s<\infty$). A pin with fixed strength gives $s=0$ in the limit and is outside (10).

### 3b. (12), the $2L^3$ poles and (13) — HOLDS

- The noise terms are Laurent polynomials in $Y$: each output reads finitely many noise variables. The $a_0$ term has the stencil $Q_*$ of total side $L$, which keeps the gradient and constant-field conditions. Correct.
- Poles: for each of the $L^3$ spatial aliases, $Y=w_\pm^L$; exactly one time alias vanishes there ($w>0$; other $L$-th roots give nonreal or negative cosines). Distinct $c$ give distinct poles; $w_+>1>w_-$. Simple poles since $w_\pm\ne1$. Correct.
- Full rank: the $1b$ rows of $d_cQ_*$ annihilate fine gradients. On $\theta=(u,0,0)$ the matrix divided by $|e^{iLu}-1|^2$ tends to $L^2{\rm Id}_2$. Real analyticity on the convex cube gives an open dense set of good $p$, which contains a rational point. Correct.
- (13): block elimination gives $\det H$ a zero of order at least 2 at each of $2L^3$ points; $Y^{mR}\det H$ has degree at most $2mR$. So $mR\ge2L^3$. Three colours: $6L^3$. The volume-dependent case: on large cubes the degrees after clearing denominators are bounded, so the grid equality is a rational identity. Correct.

### 3c. The actual chain — HOLDS (fixed-depth sketch)

The joint cost, the bound $S(U_j)\le119(S(U_{j-1})+E_j)$ of row 1953 (13), and successive tree gauges put every level within $O_{k,n,B}(\epsilon)$ of the identity. Taylor expansion and compactness then give (12) with $s_j=1$, also for pins $y+O_k(1)$. The constants are not explicit. The order of limits (bare $y\to\infty$ first) is stated. Acceptable at fixed depth and volume.

### 3d. Finite lists — HOLDS

$v_L(p)=2L\,{\rm arsinh}(\sin(p/2L))$ is strictly increasing in $L$, by strict concavity of ${\rm arsinh}\circ\sin$ on $(0,\pi/2)$. For small rational $p$ each depth has a pole where the others are regular, with numerator near $L^2$. Residues give linear independence. With $M$ shapes and $M+1$ depths the pigeonhole step gives two equal rates, hence equal covariances. Correct. The note states correctly that a continuously varying nonlinear family is not covered.

### 3e. (14) and sharpness — HOLDS

- Factor assignment. A fine plaquette spans one fine time step. A time pin at level $j+1$ reads level-$j$ times in $[T,T+3^{j+1}]$, whose interior holds no final cut. A spatial pin at a cut reads only the cut's three slices. Away from a cut, its base is at least $3^{j+1}$ from the cut, so $T\pm3^j$ is at least $2\cdot3^j$ away and not in a retained slice. Cuts are disjoint since $L\ge3\cdot3^j$. Correct.
- Count: $12\sum_{d=1}^k27^d=(324/26)(27^k-1)<13L^3$. Exact for $k\le59$ and in general.
- Sharpness: the nearest-neighbour Laplacian $D\,{\rm Id}$ and the curl precision have the same inverse on transverse sources. The joint form is positive definite at nonzero spatial momentum. Slab elimination keeps time range one. So $m=O(L^3)$ at $R=1$, against $m\ge2L^3$ from (13). Correct.

## 4. Consequences for the weak return — HOLDS WITH CORRECTION

The step is valid. Clause (iii) of row 1924 gives $y'\in[y-\delta_2,y-\delta_1]$, so $y'/y\to1$ and $o(y')=o(y)$. One block of the Wilson action at large $y$ then has, on the fixed cube of 3a (side-three: $n=2R+2$), a range-$R$ head with remainder $o(y)$. Section 3a excludes this. Row 1751's head is a finite list of loops in a window, which has a fixed range. Its weighted $C^2$ polymer norm dominates (1). So that class shape is covered.

What is ruled out (all four together):
1. entry: bare Wilson actions at all large $y$ belong to $B(y)$;
2. block: one exact-marginal step whose classical tangent has the form (10) (finite real stencil, stride $L$, gradient, constant and reflection conditions, soft pin with strength proportional to $y$, or hard pin); the side-three map of row 1953 is one;
3. head: any function of fixed temporal range $R$, any spatial range and shape; or, through the fixed-depth argument, one of a fixed finite list of full shapes;
4. remainder: $o(y)$ per link in the sup norm (1), on the compatible cube used.

What is not ruled out:
- a head range that grows with $y$ (for side three, at least $(1-\gamma)\log_2y/15$ by (9));
- tails or remainders of order $y$: $Aye^{-\mu t}$ with $\mu\le15\log2$ for the nonlinear bound, or a budget $\varepsilon y$ with fixed $\varepsilon\ge c(2R+2,R+1)$;
- release-only entry: the last-scale actions of the release, without the Wilson entry;
- block steps outside (10): fixed pin strength, maps without the two reflection symmetries, and, for the multi-step argument, nonlinear maps whose fixed-depth tangent is not (12);
- a continuously varying family of shapes.

Corrections:
1. L389 says "Take clause (i) with the bare Wilson entry ... as permitted in row 1924." Row 1924 L228 writes "(or $u_y$)" and does not define $u_y$ in that file. The bare-Wilson reading is the note's reading (check 1958 made the same reading). The scope should say so.
2. L389 should state the block hypothesis in words: the pin strength must be proportional to the input coupling.

The ARGUED and GUESSED paragraphs are labelled correctly.

## 5. Script and Lean file

- `python3 -I -B ym4d-wpar-class/check_layers.py`, run from the lane folder: exit 0. Output: "covariance columns agree, layer bounds hold through t=n/2" for $n=4,6,8$. It uses Fractions only. It compares a fine time-domain solve with (3), and checks (4) for the precision. HOLDS. It reuses the note's reduced row entry, so it checks the alias algebra, not the path geometry. My independent check above covers the path geometry.
- `Arithmetic.lean` (I did not run it; Lean is not on this machine; the lead reports rc 0 on the Mac mini). It states: the alias-class counts $2,5,2$; $P(c)=9,99,351$, the three residues and the constant $25/32$ (given mean $D=6$); $C(10)<0<C(15)$ and the $C'$ bound; the Taylor budget $486\cdot64+4\cdot512\le2^{16}$, $16+3\cdot14\le60$, $17\cdot26\le512$, $2^6\ge60$, $2^5\ge30$; the exponents $149,162,326,2456,1249$ and $2456<2800$; and $12\cdot27<13\cdot26$. These are the finite facts the note uses in (3)-(5) and (14). It does not state the symbolic steps: the Chebyshev log-derivative identity, mean $D=6$, the $n$-symbolic algebra of (5), $d_1<1$, or the radius bound. The note says the Lean file replays "the finite arithmetic", which is accurate.

## 6. Summary and RESULT line — HOLDS WITH CORRECTION

- L13: "Equation (5) gives an explicit finite-coupling counterexample." (5) is an explicit lower bound on every representation, not a counterexample action. Suggested: "an explicit finite-coupling obstruction."
- L411: "$y=2^{2456}$ and range 63 force $r_y\ge2^{1249}$" holds on the coarse cube of side 128. Add the cube.
- Add one sentence: the constant in (5) decreases like $n^{-14}$; one cube per range suffices for $o(y)$ budgets; budgets $\varepsilon y$ above that constant are not excluded.

## Arithmetic record

Exact decisions (all pass): (3) equals the full $4\times4$ path-built dual covariance at every time frequency for $n=4,6,8,10,12$ (cyclotomic fields); $C_{2i}=0$; $Qv=z^3-1$ on all aliases; $-K^{(n)}_t>30^{-t}/60$ for all $1\le t\le n/2$ on these periods; $C(10)<0<C(15)$; the $C'$ bound; $30^{-t}/60>2^{-5t-6}$ for $t\le200$; $d_1<1$, $2^{61}n^{10}\epsilon^3=n^3\epsilon^2b_t/8$, $2^{16}n^4d_1^3\le2^{60}n^{10}\epsilon^3$, $\epsilon^2b_t/8=2^{-149-15t}n^{-14}$ and the threshold identity on all $1\le t<40$, $2t\le n<2t+12$; the radius bound for $4\le n<2000$; the example $2^{2456}$ and $2^{1249}$; the pin and face constants; $33152\le2^{16}$; $12\sum_{d\le k}27^d<13\cdot27^k$ for $k<60$. Guides (floats): $r_1\approx11.237$, $r_2\approx132.09$, $r_3\approx390.55$.

VERDICT: HOLDS WITH CORRECTION — the two-layer mixed difference, (3) (independently confirmed in exact arithmetic from the path geometry), (4) uniform in the torus, (5) with its constants, (9), the one-step theorem for the maps (10), the $2L^3$ pole count and (13), the finite-list argument and (14) all hold; corrections are scope and wording only: (5)'s constant decreases like $n^{-14}$ (one cube per range suffices, so $o(y)$ budgets are excluded but $\varepsilon y$ budgets above the constant are not), the numerical claim is on the $128^4$ cube, "counterexample" should read "obstruction", the bare-Wilson entry is a reading of the undefined "$u_y$" in row 1924, and (10) needs a pin strength proportional to $y$.
