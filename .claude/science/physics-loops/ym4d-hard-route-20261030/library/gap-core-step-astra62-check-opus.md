# Check 1956 of CORE row 1951 (gap-core-step-astra62.md)

Checker: Claude Opus 5.5. This is a cross-provider, line-by-line check of
`library/gap-core-step-astra62.md` (row 1951, gpt-6.2-astra max). It also
covers `ym4d-core/check_bounds.py` and `ym4d-core/CoreStep.lean`. This is
research text. This check grants no status.

Sources read in full: the note, the script, the Lean file and the receipt
`ym4d-core/RECEIPT-CoreStep.md`. Sources read in part: row 1912
(`gap-irx-dobrushin-astra62.md`, §1 lines 1-60 and §5 lines 270-300), its
check (`gap-irx-dobrushin-astra62-check-opus.md`, verdict line), row 877
(`gap-exit-check-astra.md`, lines 195-240), row 1751
(`gap-cont-ct4-fable.md`, §3.1) and row 1924 (`gap-middle-arch-fable.md`,
K1 items, line 228-229). I did not reread rows 863/879, 1603/1607,
1793/1796, 1346 or the Sussman-Alpoge sources.

Branch head at the start of this check: `425b3e2cd`. File hashes (SHA-256
prefix) agree with the receipt: `CoreStep.lean` 9f103c8453bb1ab0,
`check_bounds.py` c82fca7816f0e4f2.

## Item 1. The mass that an exit action can carry: HOLDS (scope note)

**Setting.** Probability Haar on each positive link. $D=N_f/N$. Ordinary
periodic sector. Coarse periods: two at least ten, two at least six. These
agree with the verdict line of check 1916. The fine log density is
$y\sum_p x_p+R^f$ with $x_p=\tfrac12\operatorname{Re}\operatorname{tr}U_p$.
This is the head normalisation of row 1912, §1 (the factor $\tfrac12$ is in
both). An exact step is a probability kernel. By Fubini the coarse density
$\rho'(V)=\int K(V\mid U)e^{S(U)}dU$ has $\int\rho'\,dV=Z_f$. I agree.

**Constants are charged.** Row 1912, line 44, says: additive constants
matter for partition functions, and formula (1) counts them. So the literal
ball requires the **full** (unnormalised) coarse log density in the form
head plus $R^c$ with $r(R^c)\le1/64$. The note uses exactly this.

**(A).** Each $X$ is nonempty, so $|X|2^{|X|}\ge2$. Thus
$2\sum_X\|R_X\|_\infty\le\sum_X|X|2^{|X|}\|R_X\|_\infty=\sum_i\sum_{X\ni i}2^{|X|}\|R_X\|_\infty\le4Nr$.
So $|\log Z(\cdot+R)-\log Z(\cdot)|\le\sup|R|\le2Nr$. The constant $c/4$ on
each singleton link gives $r=c/2$ and total mass $Nc=2Nr$. HOLDS.

**Spin-zero function.** With Haar density $(2/\pi)\sin^2\theta$ and
$x=\cos\theta$, $H(t)=2I_1(t)/t=\sum_k(t^2/4)^k/(k!(k+1)!)$. The bounds
$1+t^2/8\le H(t)\le e^{t^2/8}$ follow from the first two terms and from
$(k+1)!\ge2^k$. A float guide (quadrature against the series) agrees at
$t=0.44,1.056,2.64,5$. HOLDS.

**Fine lower bound $N_f^{-1}\log Z_f(y,0)\ge3\log H(y)$.** I rechecked the
transfer argument. For $y\ge0$ the kernel $e^{y\langle g,h\rangle}$ is
positive definite. $C^{\otimes B}$ commutes with the gauge projection $P$,
so $C^{\otimes B}P\ge0$. The trace of its $t$-th power is at least the
constant-vector term $H(y)^{Bt}$, and $Bt=3n^3t=3N_f$. In the electric-only
law, the flip of one spatial bond by $-1$ in every slice fixes every
temporal face and reverses each spatial face that contains it. So each
spatial $x_p$ has mean zero, and Jensen gives the bound. HOLDS.

**(B) on the coarse torus.** I checked the cut-list construction by an
exhaustive enumeration (scratch script, not committed) on periods
$(6,6,6,6)$, $(6,6,10,10)$ and $(6,7,10,11)$. On each torus every face has
total weight exactly $1/p$. Each list has $3N(1-1/n_i)$ faces. When the
layers are integrated in the order cut$-1$, cut$-2$, ..., cut$+1$, every
far transverse edge occurs in exactly one remaining face. There were zero
failures among all faces of all lists. The weighted count is
$\sum_iw_i\,3N(1-1/n_i)=12N/W=6N/p$. Hölder then gives
$N^{-1}\log Z_c(b,0)\le(6/p)\log H(pb)\le(3p/4)b^2$. With $n_i\ge6$,
$p\le12/5$, so $(3p/4)\le9/5$. Signs $\epsilon_p$ do not matter because
$H$ is even. HOLDS.

**(C).** Mass equality gives
$N(9/5)b^2+2Nr_c\ge\log Z_c=\log Z_f\ge N_f(3\log H(y)-2r_f)$. Divide by
$N$. This is (C). The fine and coarse counts use $N_f=DN$ exactly, with
$4N$ coarse links in (A). The constants are right:
$3\log H(11/25)\ge363/5121>17/240$ (difference $63/1229040$), and
$(9/5)(11/25)^2=1089/3125<7/20$. With $D\ge16$ and $|b|\le11/25$ I get
$r_c\ge3679/9375>47/120$ at $r_f=0$. The note's $47/120$ is a valid
rounding down. With $r_f\le1/64$, $r_c>17/120$. Compositions keep $Z$ and
multiply $D$. HOLDS.

**Genuine obstruction or artefact.** Both, in a precise sense.

- It is a genuine obstruction **for the literal ball** of row 1912, because
  that norm charges constants (line 44). The comparison of the two log
  masses is right with row 1912's normalisation of the head and the norm.
- Its whole content is one field-independent scalar: $\log Z$ per coarse
  site. It says nothing about the field-dependent part of the blocked
  action. The mechanism is the same as the hand counterexample of row 877
  (`gap-exit-check-astra.md`, lines 210-238): a constant density
  $e^{Kn^4}$ forces $e_m\ge K/4$. Row 877 already notes that common
  extensive constants may be exempted in a weaker sufficient version. Row
  1912, line 44, also notes that clustering can use centred terms.
- **Addition (not in the note).** After $k$ side-two steps, (C) gives
  $2r_c\ge16^k\cdot17/240-7/20$ at $r_f=0$. This grows without bound.
  So no fixed widening of the radius repairs entry for long chains. Row
  1924's kill test (4) says "the exit ball ... must be widened first" if
  the norm exceeds $1/64$. That remedy is the wrong one. The correct
  repair is to exempt a common bulk scalar, as in the note's last section.

## Item 2. A Wilson input strictly outside the ball: HOLDS

**Norm of the plaquette remainder.** For $R=(y-b)\sum_px_p$: each link is
in six faces, $|X|=4$, $\|x_p\|_\infty=1$, and the one-link chord Lipschitz
constant of $x_p=\langle U_i,M\rangle$ with $|M|=1$ is one. So
$r=6\cdot16\cdot(1+4)|y-b|=480|y-b|$. HOLDS.

**Optimality.** At the identity field, move link $i$ from $1$ to $-1$
(chord distance two). The six faces through $i$ change from $1$ to $-1$.
So $\sum_{X\ni i}d_X\ge\sum_{p\ni i}(y-b\epsilon_p)\ge6(y-|b|)$. Also
$d_X\le\|R_X\|_\infty$ and $d_X\le\delta_iR_X$. A connected set of at most
three links on a torus with all periods at least four has no cycle. A
gauge-invariant function on a forest is constant. So $d_X>0$ forces
$|X|\ge4$, and the weight $2^{|X|}(1+|X|)\ge80$. Thus
$r\ge480(y-s_0)$ for every head $|b|\le s_0$ and every decomposition,
also when a constant term is added. HOLDS.

**Endpoint.** $480\cdot64=30720$, so $y_*=11/25+1/30720$. The probe
$y_1=11/25+1/30000$ gives $480/30000=2/125>1/64$. HOLDS. (C) excludes
positive steps at every $y\ge11/25$. HOLDS.

**Period compatibility of the zero-step witness.** I checked the cut move
for one twist. Flip the spatial $j$-links on the twist plane in slice
$t_0+1$. Each spatial $(j,k)$ face on that plane holds two flipped links,
so its sign is unchanged. The two temporal $(0,j)$ faces through each
flipped link change sign, so the twist moves by one layer. The residual is
a multiple of the same faces, so it moves the same way. HOLDS.

## Item 3. One local block map and its Wilson head: HOLDS

**Kernel (D).** $h(t)=(1+t^2)/2\le1$, so $|A_c|\le1$ and each factor is at
least $1-\alpha>0$. The first Haar moment vanishes, so each factor
integrates to one. $S$ and $P_v$ have the same endpoints, so
$\langle V_c,A_c\rangle$ is gauge invariant. HOLDS.

**Difference from rows 1793/1796.** I rechecked the harmonic computation.
With one displaced link at $e^{\mathbf i\theta}$,
$6A_c=5+h(\cos\theta)e^{\mathbf i\theta}$, and
$\tfrac12\cos^2\theta\,e^{\mathbf i\theta}$ contains
$e^{3\mathbf i\theta}/8$. $|A_c|$ is $1$ at $\theta=0$ and $2/3$ at
$\theta=\pi$. With the first straight bond at $g$, $A_c=h(\cos\theta)1$.
These computations HOLD. I did not reread rows 1793/1796, so the
comparison with their families is not checked. It is not load-bearing for
the obstruction.

**Reflection positivity paragraph.** Read, not checked line by line. It is
not load-bearing: the obstruction needs only the untwisted torus.

**Character expansion with rational tail.**
$e^{yx}=\sum_j(y/2)^j(\operatorname{tr}g)^j/j!$ with $|\operatorname{tr}g|\le2$.
The tail after degree $m$ is at most
$y^{m+1}/(m+1)!\cdot1/(1-y/(m+2))$. At $y\le1/2$, $m=6$:
$T_6=1/604800$. The weight is at least $e^{-1/2}\ge1/2$. So the relative
error is at most $2T_6$ and the log error at most $1/302399$ per face.
There are $6D$ fine faces per coarse site, which gives (E):
$96/302399<1/3000$. The degree-six pressure certificate
($363/5121-9/302399>17/240$) also HOLDS. It is redundant: the exact
$H(y)$ argument of item 1 already covers every character.

**Coefficient after one step, (F) and (G).** Distinct plaquettes share at
most one link, so $E[x_px_q]=0$; $E[x_p^2]=1/4$. So the least-squares
coefficient is $b_H=(6N)^{-1}\sum_pb_p$ with $b_p=4\int x_p\log\rho'$. The
exterior normaliser is independent of the four links of $p$ and is killed
by $E[x_p]=0$. In (F), each bracket coefficient $c_S$ is multilinear in
$(V_c)_{c\in S}$ with $|c_S|\le1$. The $z^j$ coefficient of the logarithm
is a sum of products of $c_S$ with $\sum|S|=j$, so for $j<4$ it misses a
link of $p$ and integrates to zero against $x_p$. The majorant
$(1+z)^4-1$ gives $\sum_jR^j\|L_j\|_\infty\le S_R/(1-S_R)$ at $R=1/8$.
Since $\alpha/R=1/8\le1$, the tail $j\ge4$ is at most
$(\alpha/R)^4S_R/(1-S_R)$ without a further geometric factor. So
$|b_p|\le4\cdot2465/(4096\cdot1631)=2465/1670144<1/512$. Then (C) gives
$r_c>(17/15-1/120)/2=9/16$, and $5/16$ nearby. The claim $|b|>3/4$ for
$r_c\le1/64$ on bare Wilson follows from
$1/32+(9/5)(9/16)<17/15$. HOLDS.

## Item 4. Separate pressure check and the bulk scalar: HOLDS

**Sign average on the fine torus.** Two strings $\{0\}$ and
$\{1,\dots,t-1\}$, independent uniform signs per spatial bond and string.
The average kills each spatial trace (four distinct bonds) and the
temporal faces between the strings. Temporal faces inside the long string
keep their sign. Jensen keeps those faces. Integrating spatial layers
$t-1$ down to $2$ gives $3n^3(t-2)$ factors $H(y)$. With $t\ge20$ the
factor is $9/10$. HOLDS.

**Coarse six-factor Hölder.** At each link apply Hölder with exponent six
to its six incident face factors. The induction "each factor is the sixth
root of the integral of its sixth power over its visited links" is
correct. The end value is $H(6b)^{1/6}$ per face and $6N$ faces, so
$Z_c\le H(6b)^N$. Then $2r_c>51/50-1089/1250=93/625$. HOLDS. With fixed
fine signs, $H(\pm y)=H(y)$, and $r_c\ge67/200-16r_f\ge17/200$. HOLDS.
This is a different derivation of both sides from (B) and the transfer
bound, so it is a genuine second derivation of the mass mismatch.

**Shifted convention.** With $e^{-y(1-x_p)}$ the fine log mass per site
is $\log Z_f(y,0)/N_f-6y\le(9/5)(1/2)^2-6(11/25)=-219/100$ (fine periods
are at least twelve, so (B) applies). The unshifted coarse head has
$\log Z\ge0$ by Jensen. So $2r_c\ge16\cdot219/100$ and
$r_c\ge438/25$ at $r_f=0$. HOLDS. Note: this mixes a shifted fine
convention with an unshifted coarse head. That is the case the note
states.

**Bulk scalar.** Put $cN$ on the coarse side of (C). At $r_f=0$,
$|b|\le s_0$ and $r_c\le1/64$, $c>17/15-7/20-1/32=361/480$. HOLDS.

**Cancellation in $X(t)$.** Row 1751, (X2): $X(u)=\log Z_0(u)-u\lim_t
t^{-1}\log Z_0(t)$, with $Z_0$ the sector average at fixed spatial side.
If every sector at every period carries the factor $e^{cn^3t}$ with the
same $c$, the average carries the same factor. Then $\log Z_0(u)$ moves by
$cn^3u$ and the limit term moves by $u\cdot cn^3$. They cancel exactly.
HOLDS. The cancellation needs $c$ exactly common in $t$ and in the
sector. If $c$ depends on $t$, $X(u)$ moves by $n^3u(c(u)-c_\infty)$. The
note states this condition. The note does not prove that such a split
exists. Its "ARGUED / open" label is right.

## Item 5. Lean file and script: HOLDS (Lean not rerun here)

**Lean statements.** `exitRadius` and `projectedRadius` take as premises
$16\le D$, $363/5121\le f$, $r_{\rm in}\le1/64$, the head bound, and
`hmass`: $D(f-2r_{\rm in})\le(9/5)b^2+2r_{\rm out}$. `hmass` packages
(A), (B) and mass preservation. The conclusions are
$47/120-16r_{\rm in}<r_{\rm out}$ and $9/16-16r_{\rm in}<r_{\rm out}$.
These are the implications the note claims from (C). The other theorems
are rational identities only (`norm_num`). In Lean, the analytic steps
are premises: (A), (B), the fine transfer bound,
$\log(1+u)\ge u/(1+u)$, the zero-step optimality, (F) and the X(t)
cancellation. The note and the receipt say this. HOLDS.

I did not rerun Lean. The checker machine has no Lean install. The
receipt records the lead's Mac mini run (exit 0, standard axioms only).
The file hash agrees with the receipt.

**Script.** I ran `python3 -I ym4d-core/check_bounds.py` from the lane
folder: exit 0, with the seven printed lines the receipt quotes. It
computes the constants the note states, in `Fraction`. It checks only
rational comparisons. One check ("degree-six pressure certificate") is
repeated twice; this is harmless. HOLDS.

**Independent arithmetic.** A separate scratch script (not committed)
recomputed every constant in items 1-4 by its own formulas, in
`Fraction`. All assertions passed. It is a different implementation, not a
different data path for the analytic lemmas.

## Corrections to the note (minor)

1. The Verification section says the Lean receipt is pending. The receipt
   `ym4d-core/RECEIPT-CoreStep.md` now exists.
2. The CITED paragraph says the result "decides the numerical test for the
   full action". Correct for the literal ball. Add that the test is
   decided by the vacuum scalar alone, and that the lower bound grows like
   $16^k$ over $k$ steps. So the remedy is the scalar exemption, not a
   wider radius (item 1).

## Summary

| Item | Verdict |
|---|---|
| 1. Mass carried, (A), (B), (C), normalisation | HOLDS; scope note: genuine for the literal ball, content is the vacuum scalar only (same mechanism as row 877) |
| 2. Zero-step endpoint $11/25+1/30720$ and exterior probe | HOLDS |
| 3. Kernel (D), character tail, head $<1/512$, $r_c>9/16$ | HOLDS (comparison with rows 1793/1796 and the reflection paragraph not checked; not load-bearing) |
| 4. Sign-average check, shifted convention $438/25$, bulk $c>361/480$, X(t) cancellation | HOLDS |
| 5. Lean statements and script | HOLDS (Lean not rerun by this checker) |

VERDICT: HOLDS - row 1951 is right that exact blocking of the full unshifted Wilson action from any y >= 11/25 cannot enter the literal radius-1/64 ball of row 1912 (r_c > 47/120 at every head, and the bound grows like 16^k over k steps), and the zero-step endpoint is 11/25 + 1/30720; the obstruction is carried entirely by the vacuum scalar that norm (1) charges, so CORE should exempt a common bulk scalar (which cancels exactly in X(t) if it is common to all periods and sectors), and the field-dependent entry question stays open.
