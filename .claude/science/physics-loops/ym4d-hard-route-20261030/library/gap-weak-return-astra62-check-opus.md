# Check of library/gap-weak-return-astra62.md (row 1870)

Checker: Claude Opus 5.5 (this session). Status: complete.

## Plan

1. Read the target file in full. List every item labelled PROVED.
2. Read the parent row 1860 file and its check only where the target relies on them.
3. Check each PROVED item line by line.
4. Redo each finite exact computation with Python fractions (`python3 -I`). Record each script inline.
5. Run the file's own replay script, if any. Say whether it tests the load-bearing step.
6. For (11), build or verify the explicit example.
7. Give one verdict per item, then one final VERDICT line.

## Findings

Source: `library/gap-weak-return-astra62.md` at lane HEAD `276fc8cd7`. Line numbers
below are source lines (L). Parent: row 1860 `library/gap-weak-tool-astra62.md`, checked
in `library/gap-weak-tool-astra62-check-opus.md`. I read the target in full and the
parent where the target uses it: (1), (4), (5), (6), the norm $N_j$, and the paths.

### F0. The file's replay script (L230-262)

I extracted the block and ran it with `python3 -I`. It passed. It checks only the final
arithmetic of the constants. It does **not** test these load-bearing steps: the alias
inequality between the two grid points, formula (10), the bracket bound $\ge1/64$ in (11),
the norm bound $e^{50/49}<3$ and $N_j<1$, the cochain for (9), the moment identity behind
5488, the comparison $(17/32)\rho^{-2}y^{-3/2}<3/64$ in step 3 of (4), the thresholds 928
and 1480 in (7), or the sign of the second stationary Hessian. My scripts C1-C3 below
test each of these with exact rationals.

### F1. Flat bound (1) and the alias estimate (2) (L29-46)

**Verdict: HOLDS.**

- Box symbol. The three-site mean in one coordinate is $(1+2\cos k)/3=1-4\sin^2(k/2)/3$.
  Over the three aliases $\sum_n|\hat g(k+2\pi n/3)|^2=3\sum_t g(t)^2=1$, since the three
  offsets are distinct mod 3. The product gives $\sum_{k'}|b(k')|^2=1$. Checked by hand and
  by float guide G1(a).
- Other aliases. Coarse direction $\mu$ receives only fine $\mu$-links. Cauchy-Schwarz per
  direction gives norm at most $3\sqrt{1-b(k)^2}$. G1(a) finds the ratio to this bound at
  most 1.
- Central multiplier. Its $\mu$ entry is $b(k)(1+e^{ik_\mu}+e^{2ik_\mu})$, modulus
  $b(k)(3-\hat k_\mu^2)\ge b(k)(3-\lambda)$. It maps $g_f$ to $b(k)g_c$. With $u(k)\perp g_f$
  the distance step of row 1860 gives $b(3-\lambda)|u(k)|\le3\sqrt{1-b^2}\|u_{\rm other}\|$.
  With $b\ge(3-\lambda)/3\ge0$: $1-b^2\le\lambda(6-\lambda)/9$, so the ratio is at most
  $D(\lambda)=9\lambda(6-\lambda)/(3-\lambda)^4$. Checked.
- Aliased coordinate. $4\sin^2((k\pm2\pi/3)/2)=2+\cos k\pm\sqrt3\sin k$, minimum
  $3-s/2-\sqrt{3s(1-s/4)}$. The bound $\ge2-s$ reduces to $(1-s)^2\ge0$. Checked.
- Cutoff $4/5$. The needed inequality is $(4/5-\lambda)|u_k|^2\le(6/5-\lambda)|u_o|^2$.
  C1 proves $(4/5-\lambda)D(\lambda)\le6/5-\lambda$ on all of $[0,4/5]$ by an exact grid of
  4000 cells with the monotone bound. The text's two-piece argument is also correct
  (on $[1/2,4/5]$ it needs $\lambda\ge1/5$). At $p=0$: $b(0)=1$ forces every other $b=0$,
  so $3u(0)=0$. Checked.
- Constants. $\frac54(1+(25/12)^2)=3845/576<7$; $\frac54(1+(17/8)^2)=1765/256<7$. C1
  recomputes $w^2=104/729$ (4D) and $1246/10935$ (5D) from the shell counts.
- Depth $j$. I checked the curl contraction directly. For fixed offset $t$ the four
  straight segments of a coarse plaquette bound one $3\times3$ fine square. So the
  coarse curl is the $t$-average of 9 fine curls. Each fine plaquette has total weight
  $3^{2-d}$ over the coarse plaquettes. Cauchy-Schwarz gives
  $\|d_1a\|^2\ge3^{d-4}\|d_c Qa\|^2$. The contour term is a coarse gradient. At a flat zero
  the Hessian of the local minimizing branch is the Schur complement. Induction gives
  $K_j\ge3^{(d-4)j}\|d_1\cdot\|^2$, and (1) follows.
- Independent guide (exact, other dimension). The parent check's script S4 builds the
  block in $d=2$ from its path definition. I changed one line: `c2=F(5,4)*(1+(1+F(17,18))**2)`,
  the $d=2$ value $7745/1296\approx5.98$ of the new constant. Exact LDL passes on tori of
  period 9 and 12 (slice dimensions 72, 128). Float bisection gives best constants about
  0.72 and 1.0. This tests the new $5/4$ step in another dimension. It is not a 4D test.

**Flat holonomies (L48). HOLDS.** On the cover the flat background is a gauge transform
with quasi-periodic $g$. All paths of one coarse link lie in a contractible region, so the
block is the identity block on twisted fields. Adjoint holonomies commute. Each colour
gets a real Bloch shift. The alias argument used no special momentum except $p=0$,
which no longer needs separate treatment. The argument is brief but each step is a
commuting-operator statement.

**Twins of (1) (L50). HOLDS.** 5D: $3^j/7$. K7: the Hessian of $Yq-\frac43\beta_Aq^2$ at
$q=0$ is $Y$ times Wilson, and Schur complements scale.

### F2. Bound (3) and the conditional precision bound (L52-67)

**Verdict: HOLDS.**

- $DE_X(1)=0$: each link component is an $\mathrm{Ad}$-invariant covector, hence zero.
  At a critical point of an invariant function, differentiating
  $Df(gx)g=Df(x)$ gives $D^2f(p)[\xi p,w]=-Df(p)[\xi w]=0$. So gradients drop out of the
  Hessian, also in a mixed slot. Checked.
- Cauchy on $t\mapsto E_X(e^{ta'})$, $|t|\le\rho/m'$: $|f''(0)|\le2M_X m'^2/\rho^2$. Here the
  op norm of an imaginary quaternion equals its norm. Checked.
- Potential lemma. Costs $b\mp v_e$ on the two arcs. A backtrack costs $2b$. A simple cycle
  of length $n$ costs at least $nb-\sqrt n\,2b\ge0$ for $n\ge4$. No cycle of length 3
  exists on tori with periods at least nine. Bellman-Ford feasibility then gives the
  potential. Per colour this gives $\max_e|a'_e|^2\le\|a\|_{2,X}^2/4$. Checked.
- Summation: $\sum_X M_X\|a\|^2_X/(2\rho^2)\le\|a\|^2/(2\rho^2\sqrt y)$ by $N_j\le1$.
  Checked.
- Precision: $1600^2/(2\cdot320^3)=5/128$ and $1/7-5/128-1/32=65/896>1/16$ (C1).
- Twins: U(1) needs the charge-even hypothesis for $DF(1)=0$. The text states it. 5D
  $\rho_5=\min(1/192,1/4552)=1/4552$. Checked.

### F3. Nonflat constrained Hessian (4), $yC\le256/19$ (L69-98)

**Verdict: HOLDS** (4D and 5D, $F$ with $N_j\le1$, $y\ge102400$ in 4D, $h=2^{-26}$).

Step 1.
- Path length $\ell=2d+3$. Row sum of $T$ at most $\ell$. Column sum: straight segments
  give $3\cdot3^{-d}$ per fine link (three start sites, each a unique $(c,t)$). Internal
  edges get $2d\,f_j/E_j\le1$; C1 confirms $\max f_j/E_j=10/81\le1/8$ (4D) and
  $121/1215\le1/10$ (5D). So $\|T\|^2\le13\cdot\frac98<16$.
- Per visit, $|XaY\,W^{-1}-a|\le2\ell h|a|/(1-\ell h)$ with $|W|\ge1-\ell h$. With
  $\|T\|<4$: $104h/(1-13h)\le112h$. Checked.
- $R$: every straight segment of $c$ uses the link from offset 1 to 2 exactly once and no
  other face's crossing link. Contours use only internal links. So $QR=I$ and $Q_BR$ is
  block diagonal. $\|R\|=3^{(d-1)/2}\le9$. Checked.
- $\|(1-P)a\|\le\sqrt{2H}h\|a\|$: $|\mathrm{Ad}_Bw-w|\le2|B-1||w|$ gives
  $\|D_B-D_0\|\le2\sqrt d\,h$, and row 1860 (1) gives the rest. $\sqrt{196},\sqrt{569}\le24$.
- $b=P(a-RQa)$ satisfies $Qb=0$ because $Q$ kills root-fixed gradients. Then
  $\|a-b\|\le24h+9\cdot112h=1032h\le1040h$. Checked.

Step 2.
- Each term of $\dot U_p$ is $X(\pm a_i)Y$ with four $B$ factors in all, so the defect is at
  most $4h\sum_{e\in p}|a_e|$. With $\|N\|\le\sqrt{32}$: $4\sqrt{32}<24$. Checked.
- $\|d_1a\|\ge\|b\|/\sqrt7-5\|a-b\|$. With $1/\sqrt7\in(3/8,2/5)$ the total defect is at most
  $(416+5200+24)h<6300h$. $|\ddot U_p|\le(\sum|a_e|)^2$ and $\sum_p\le4\cdot2(d-1)\|a\|^2\le32$.
  $\ddot q=|\dot U|^2+\langle U-1,\ddot U\rangle$. C1 checks
  $(3/8-6300h)^2-128h-768h^2>1/8$ exactly.

Step 3.
- $2050h\le\rho/4$; $|e^{X}e^{Y}-1|\le e^{\rho/2}-1\le\rho/(2-\rho)$; $|\log|\le\rho/(2-2\rho)\le\rho$.
  So the two-parameter family stays in the domain. Cauchy in $t$: $32M_Xm_X^2/\rho^2$.
  Taylor in $s$ on $|s|\le1025$: factor $\sum_{n\ge1}1025^{-n}=1/1024$. With (3) at $s=0$:
  $(1/2+1/32)=17/32$. C1 checks $(17/32)\rho^{-2}y^{-3/2}<3/64$ in both dimensions.
- Gradient: one $t$ derivative, zero at $s=0$, gives $M_X/(256\rho)$. Checked.

Step 4.
- Testing the critical equation on $Rb$ isolates $\lambda_c$ through the diagonal block.
  Force per link at most $2(d-1)4h$. $|\lambda_c|/y\le2\cdot3^{d-1}(32h+1/(256\rho y^{3/2}))$.
  C1: $<1/4096$ for both $(\rho,\sqrt y)=(1/1568,320)$ and $(1/4552,700)$.
- On $Q_Ba=0$: with $L(t)=\log(M(t)M_0^{-1})$, $L''=\ddot MM^{-1}-(\dot MM^{-1})^2=\ddot MM^{-1}$.
  With $\dot W=rW$, $r$ real, $\ddot MM^{-1}=\ddot WW^{-1}+$ real terms, and $\ddot MM^{-1}$ is
  imaginary. So $L''=\operatorname{Im}(\ddot WW^{-1})$. I rederived this. The sum bound
  $\ell\frac98/(1-\ell h)<16$ is in C1.
- $1/8-3/64-1/256=19/256$. Checked.

**Twins of (4) (L100). HOLDS WITH CORRECTION (no number changes).** U(1) and 5D: the same
steps, with C1 checking the 5D radius and size conditions. K7: the Hessian of
$-Y\kappa q^2$ is $-2Y\kappa(\dot q^2+q\ddot q)$, $2\kappa\le1$. The text bounds
$|\ddot q|\le(\sum|a_e|)^2$. The correct bound is $|\ddot q|\le(1+4h)(\sum|a_e|)^2$, from
$\langle U-1,\ddot U\rangle$. Then the cost is $(24h^2+32h^3)\sum_p(\sum|a_e|)^2$: $576h^2$
in 4D and $768h^2+1024h^3$ in 5D. The step-2 margin ($0.1389$ against $1/8$) absorbs
the $h^3$ term.

**Larger bare tube (L102). HOLDS.** C1 checks each constant: $11\cdot\frac{28}{27}<\frac{49}4$,
$77/(1-11h)\le80$, $14+6\cdot80=494$, $494\cdot\frac25+4\cdot494+24\le2200$,
$(17/48)^2=289/2304>1/8$, inverse $<1001/1000$, $27\cdot24\cdot1.001<650$,
$11\cdot\frac{28}{27}/(1-11h)<12$, $(96+7800)h<1/16$ also with $576h^2$; 5D at $2^{-21}$:
$6300h<1/48$, $83072h<1/16$. The final step is $1/8-1/16=1/16$. The remark on any flat
background rests on F1's flat-holonomy extension.

### F4. Small-ball bound (5), the price (6), and twins (L104-127)

**Verdict: HOLDS.**

- Pivot. Offsets with $t_\perp=0$ reduce by backtracking to the straight path. Total
  weight $3\cdot3^{-d}=3^{1-d}$. A crossing link lies on no contour and on no other coarse
  link's path. So $W_c=H+aLU_eR$ with $|H|\le1-a$.
- Conditional law. Wilson weight $\exp(\beta\sum\operatorname{Re}U_p)$ is linear in $U_e$,
  $|s|\le2(d-1)\beta$. Haar invariance moves it to $u$.
- Projection. The 2-plane projection of uniform $S^3$ is uniform on the disk. The tilted
  density is $\propto I_0(\kappa\sqrt{1-|x|^2})$. On $|x|^2\le1/(1+\kappa)$ one has
  $\kappa-t\le\kappa|x|^2<1$, so $I\ge I(\kappa)/e$. Density $\le e(1+\kappa)/\pi$.
  $|\operatorname{proj}_\Pi W|\le|W||M-v|\le\epsilon$ puts $x$ in a disk of radius $\epsilon/a$.
  Checked. A Monte Carlo guide (G1(c)) is below the bound at $\kappa=0.5,5,40$.
- Price. $|M_c-1|\le2|W_c-1|\le2\ell h$, so $\epsilon=8\ell h=88h$, $\epsilon/a=2376h$. C1
  (with the rigorous bound $e<11/4$): probability $<3/128$ at $\beta\le313600$; (6) gives
  more than $2^{24}$; at $h=2^{-17}$ and $\beta=102400$ the bound exceeds one.
- Twins. 5D: $a=1/81$, $\epsilon=104h$. U(1): the arcsine density gives at most
  $(2\sqrt2/\pi)\sqrt{\epsilon/a}<2\sqrt{\epsilon/a}$. The circle tilt bound
  $\pi\sqrt{e(1+\kappa)}$ follows from $\kappa\cos\phi\ge\kappa-1/2$ on the arc. K7: the
  adjoint term is $(4\beta_A/3)(t_i\cdot u)^2$. The Gaussian mixing identity, the conditional
  law of $z$, and $\mathbb E|s|\le nY+\sqrt{8n\beta_A/3}$ are correct. The disk bound is
  applied to the von Mises-Fisher law of $u$ given $z$, and $\mathbb E|s|$ is taken in the
  joint law. Checked.

### F5. Second pivot solutions (7), the extension, stationary configurations, (8) (L129-161)

**Verdict: HOLDS.**

- Factorization. A plaquette through a pivot meets no other pivot (transverse residue
  argument). Checked.
- (7). Solutions $u_\pm=z\pm tv$. $D\Phi=(a/d_\pm)\operatorname{proj}_{v^\perp}|_{u^\perp}$, and the
  projection determinant between hyperplanes is $|u\cdot v|=t$. The density ratio is
  $(d_-/d_+)^m e^{s\cdot(u_--u_+)}$ with $u_--u_+=-2tv$. Rederived. For U(1) $m=1$.
- Paid minus: $R\le e^{-2t\,s\cdot v}\le e^{-\beta}$. Independence given the nonpivot and
  coarse data gives $e^{-k\beta}$. $2/(e^\beta-2D^2)\le1/64$ iff $e^\beta\ge928$ (4D) or 1480
  (5D). C1 checks both and $e^{10}>2^{10}$.
- Extension. Flipping the selected signs is an injection. Each flip costs at most
  $R\,e^{b}$. $b=2/\sqrt y$ follows from the two-sided supremum hypothesis. Checked.
- Stationary configuration. $W_c=1-2a>0$. All plaquettes are $\pm1$, so the force is zero
  and the multiplier is zero. The signed differential cancels: $-a+(3^{d-1}-1)a\delta=0$.
  Face Hessian $\sigma|X|^2$. C1 checks $2(d-1)[3^{d-2}\delta^2-(1-\delta)^2]<0$ for $d=4,5$.
- K7 second minimum. Face weight $8\beta_A/3\pm\beta_F>0$. Closed cochains on the torus are
  gradients plus constants. $Q$ sends a constant $c$ to $3c$, and a periodic coarse
  gradient sums to zero. So the fibre Hessian is positive modulo root-fixed gradients.
  The single-link flip symmetry in the pure adjoint law gives probability $1/2$. Checked.
- (8). I rederived $d_+''/d_+=-k$, $d_-''/d_-=k$ (C1 checks the identities
  $-(1-a)\mp ak^2$ exactly), $(t\cos\theta)''=-(1+k^2)$, and the bracket. G1(b) finite
  differences agree with (8) to five or six digits for $(d,m)=(4,3),(5,3),(4,1)$.
- Twins. K7: $u_\pm^TDu_\pm$ differ by $\pm4t\,z\cdot Dv$, so $s\cdot v\to s_0\cdot v+2z\cdot Dv$.
  With $z\cdot1=-k\sin^2\theta$ the extra bracket term is $(32/3)n\beta_Ak$. Pure adjoint
  $R_0=(25/27)^3$. Checked.

### F6. Negative result (11) for the old vertex (L163-195)

**Verdict: HOLDS** in its stated scope (linear Gaussian comparison, first variation in
the vertex amplitude, $102400\le y\le313600$, $d=4,5$). I verified the explicit example.

- Vertex. $f(x)=(1-\cos x)-\frac14(1-\cos2x)=(1-\cos x)^2/2\ge0$, so $f=O(x^4)$: zero
  constant and quadratic terms. The incoming magnetic coefficient is zero.
- Norm. $|\cos n\theta_p|=|\tfrac12\operatorname{tr}U_p^n|\le\|U_p\|^n\le e^{4n\rho}$, also for
  any real $B$ in the sup. C1 proves $e^{50/49}<3$, $e^{100/49}<9$, $e^{1/98}<4/3$ with
  rational Taylor enclosures, so $64\sqrt yM_p<6$ and $N_j\le8\cdot\frac43\cdot\frac6{64}$
  with strict inequality, $N_j<1$.
- (9). $\tau_p$ is the diagonal of the projection onto $d_1(\ker Q)$, and the curl
  covariance is $\tau_p/y$ per colour. Upper bound one. For the lower bound, C3 builds the
  cochain of the text exactly on period-9 tori in $d=4$ and $d=5$. For every residue of
  $l$ and both plaquettes per plane through $l$ (486 and 1944 cases) it checks
  $S\psi=0$, $|d_1\psi|_p=1$ and $\|d_1\psi\|^2\le4(d-1)$. The maximum is attained (12 and 16).
  Since $Q=S-d_c\sigma$, $Q\psi$ is a coarse gradient. So $\tau_p\ge1/[4(d-1)]$ holds.
- (10). C2 checks exactly, coefficient by coefficient to order 30, that
  $\mathbb E\cos(r|Z|)=(1-r^2)e^{-r^2/2}$ in $\mathbb R^3$, and that the Hessian at $\phi=0$
  of $\mathbb E[1-\cos n|\phi+\sigma Z|]$ is $n^2(1-x/3)e^{-x/2}$. C2 uses the moments of
  $|\rho e_1+\sigma Z|^{2k}$, a different route from the text's heat-equation argument. I
  also derived it a third way, from the averaged characteristic function
  $e^{-x/2}\sin(n\rho)/(n\rho)$. One colour: $n^2(e^{-x/2}-e^{-2x})$ directly.
- Range. $x=n^2\tau_p/y\in(1/32,25/16]$ (C1: $160000/(16\cdot313600)>1/32$).
- Bracket. C1 proves bracket $>1/64$ on all of $[1/32,25/16]$ by 3000 exact cells with
  rigorous exponential enclosures. It also checks the text's hand factors:
  $e^{1/4}\le4/3$, $15/28\cdot1/32>1/64$, $23/48>3/8$, $e^{-25/32}>1/5$,
  $1-e^{-3/4}>2/5$.
- Assembly. Hessian $\ge\frac{n^2}{64\cdot64\sqrt y}\sum_p|\phi_p|^2$ and
  $\sum_p|\phi_p|^2\ge3^{d-4}\|d_cb\|^2$ (F1). $400^2/64^2=625/16>32$.
- Scope (L195) is stated correctly. This is an operator statement about the norm, not
  about the reached Wilson actions.

### F7. One-vertex bound (12) and twins (L197-218)

**Verdict: HOLDS** in its stated scope (law of the four logs fixed at the flat Gaussian).

- $\mathbb E\prod e^{sZ_i}=c(s)I$ by colour isotropy, $c$ real and even. The $q(P)$
  coefficient is $yc(1)$. Taylor to order four with $|c''''|\le\mathbb E(\sum|Z_i|)^4\le
  16\,\mathbb E(\sum|Z_i|^2)^2$.
- Covariance $\le7I/y$: a signed principal submatrix of the fibre covariance, by (1) at
  $j=0$. C2 checks $\mathbb E(\sum\lambda_jg_j^2)^2=(\sum\lambda)^2+2\sum\lambda^2\le12\cdot14\lambda_{\max}^2$.
  $\frac{16}{24}\cdot12\cdot14\cdot49=5488$ (C1).
- Normalization. Lower bound CF12 (F1). Upper bound by the trial lift: the identity
  $|e^{ip}-1|=3b|e^{ip/3}-1|$ holds exactly for all $p$ (G1(d) samples it), and the
  ratio is $3^{d-4}/b^4\to3^{d-4}$.
- $5488/560=49/5$, $5488/320=343/20$, $5488(16/7)^2=28672$, $28672/896=32$ (C1).
- Twins. U(1): $y|e^{-\tau/(2y)}-1+\tau/(2y)|\le\tau^2/(8y)$. 5D: factor $3^{d-4}=3$. K7:
  adjoint generator norm $2|Z|$ gives the factor 16, and $\chi_A/3$ has Hessian $8/3$ of
  the fundamental. The displayed K7 bound is a correct upper bound.

### F8. Prices (L220-222)

**Verdict: HOLDS** (as conditional prices for the reference Gaussian sum).
$25\cdot7\cdot28^2=137200$, $25\cdot7\cdot16^2=44800$, $25\cdot\frac{256}{19}\cdot28^2=5017600/19$,
$25\cdot\frac{256}{19}\cdot16^2=1638400/19<102400$ (C1). The text correctly keeps
admission at 102400 for the second case.

### F9. Items not on the brief's list

- CITED endpoints (L268) match `library/gap-band-ledger-opus.md`. A later ledger update
  (rows 1840, 1871) adds a wide-scope strong edge $219/500$. Row 1870 predates it. No
  error.
- ARGUED and GUESSED items (L12, L224-228) were read, not checked. They make no claim
  beyond what F1-F8 support.
- Notation: L106-116 uses $\mathrm e$ for $\exp(1)$ and $e$ for the pivot link. It is
  unambiguous in context.

### Corrections

1. K7 twin of (4): use $|\ddot q|\le(1+4h)(\sum_{e\in p}|a_e|)^2$. The 5D extra cost is
   $768h^2+1024h^3$, still inside the step-2 margin. No number changes.
2. The replay passes but checks only final arithmetic (F0). The load-bearing steps of
   (11) and (12) are checked by C1-C3 here, not by the replay.

### Scripts (exact, `python3 -I`, Fractions only; floats only in G1 and the S4 bisection)

C1 (constants, rigorous exponential enclosures, interval grids):

```python
# C1: independent exact replay of the finite constants in row 1870 (python3 -I, Fractions only).
from fractions import Fraction as Q
from math import comb, factorial
def expU(x, N=40):   # rigorous upper bound for e^x, rational x in [-3,3]: Taylor + geometric tail
    s=Q(0); t=Q(1)
    for k in range(N): s+=t; t=t*x/(k+1)
    return s+abs(t)*2
def expL(x, N=40):
    s=Q(0); t=Q(1)
    for k in range(N): s+=t; t=t*x/(k+1)
    return s-abs(t)*2
E_U, E_L = expU(Q(1)), expL(Q(1)); assert Q(27,10)<E_L and E_U<Q(11,4)
# ---- (2),(1): alias loss and constants
D=lambda l: 9*l*(6-l)/(3-l)**4
assert D(Q(1,2))<1 and D(Q(4,5))==Q(23400,14641)<Q(5,3)
# rigorous grid proof of (4/5-l)D(l) <= 6/5-l on [0,4/5], using D increasing
N=4000
for i in range(N):
    l0=Q(4,5)*i/N; l1=Q(4,5)*(i+1)/N
    assert (Q(4,5)-l0)*D(l1) <= Q(6,5)-l1
# D increasing on [0,1]: numerator 9l(6-l) increasing for l<3, denominator decreasing: trivial.
# shells and root-extension constants, d=4,5
for d,bound in ((4,Q(13,12)),(5,Q(9,8))):
    Nj=[comb(d,j)*2**j for j in range(d+1)]; assert sum(Nj)==3**d
    Ej=[2*(d-j)*Nj[j] for j in range(d)]
    fj=[Q(sum(Nj[j+1:]),3**d) for j in range(d)]
    w2=sum(f*f/e for f,e in zip(fj,Ej))
    assert 2*d*w2 < bound**2
    assert all(f/e <= Q(1,2*d) for f,e in zip(fj,Ej))      # column sum of T on internal edges
    print('d=%d w^2=%s  2d w^2=%s < %s ; max f/E=%s <= 1/%d'%(d,w2,2*d*w2,bound**2,max(f/e for f,e in zip(fj,Ej)),2*d))
assert Q(5,4)*(1+(1+Q(13,12))**2)==Q(3845,576)<7 and Q(5,4)*(1+(1+Q(9,8))**2)==Q(1765,256)<7
# ---- conditional precision bound
assert Q(1600**2,2*320**3)==Q(5,128) and Q(1,7)-Q(5,128)-Q(1,32)>Q(1,16)
# ---- (4), steps 1-4, d=4 and d=5 with the generic constants used in the text
h=Q(1,2**26)
for d,rho,ry,H2 in ((4,Q(1,1568),320,196),(5,Q(1,4552),700,569)):
    ell=2*d+3; col=1+Q(1,3**(d-1)); assert col<=Q(9,8)
    assert ell*col < 16                                    # ||T||^2 <= row*col < 16
    assert 2*ell*4/(1-ell*h) <= 112                        # ||Q_B-Q|| <= 112 h
    assert 3**(d-1) <= 81 and H2 <= 24**2                  # ||R||<=9, sqrt(2H)<=24
    assert 24+9*112 <= 1040
    assert 16*(4*2*(d-1)) <= 24**2                         # plaquette telescoping 4h*sqrt(4*2(d-1)) <= 24h
    assert Q(9,64) < Q(1,7)                                # 1/sqrt7 > 3/8
    assert Q(2,5)**2 > Q(1,7)                              # 1/sqrt7 < 2/5
    assert 1040*Q(2,5)+5*1040+24 <= 6300 and 4*d < 25      # ||d1||<=2sqrt d<5
    assert 4*2*(d-1) <= 32
    assert (Q(3,8)-6300*h)**2-128*h-768*h*h > Q(1,8)
    assert 2050*h <= rho/4
    assert ry**3 >= Q(64,5)/rho**2
    x=rho/2; assert expU(x)-1 <= rho/(2-rho)               # e^{rho/2}-1 <= rho/(2-rho)
    assert Q(17,32)/(rho**2*ry**3) < Q(3,64)
    assert 32*h==Q(1,2**21) and 1/(256*rho*ry**3) < Q(1,2**22)
    assert 2*81*(32*h+1/(256*rho*ry**3)) < Q(1,4096)
    assert ell*Q(9,8)/(1-ell*h) < 16
assert Q(1,8)-Q(3,64)-Q(1,256)==Q(19,256)
# larger bare tube, 4D, h=2^-17
hb=Q(1,2**17)
assert 11*Q(28,27) < Q(49,4) and 2*11*Q(7,2)/(1-11*hb) <= 80 and 27 < 36
assert 14+6*80==494 and 494*Q(2,5)+4*494+24 <= 2200
assert 2200*hb < Q(1,48) and Q(17,48)**2 > Q(1,8)
dfct=22*hb/(1-11*hb); assert 1/(1-dfct) < Q(1001,1000)
assert 27*24*Q(1001,1000) < 650 and 11*Q(28,27)/(1-11*hb) < 12
assert (96+12*650)*hb < Q(1,16) and (96+12*650)*hb+576*hb*hb < Q(1,16)
h5=Q(1,2**21); assert 6300*h5 < Q(1,48) and (128+16*2*81*32)*h5 < Q(1,16)
# ---- (5),(6)
assert 8*11*27==2376 and 2376*h < Q(1,2**14) and 1+6*313600 < 2**21
assert E_U*(1+6*313600)*(2376*h)**2 < Q(3,128)
assert 1/(12*E_U*(2376*h)**2)-Q(1,6) > 2**24
assert E_L*(1+6*102400)*(2376*hb)**2 > 1                   # bare tube: bound trivial
assert 8*13==104 and Q(125,128)/4 > Q(1,32)
# ---- (7)
for d,Dg,thr in ((4,20,928),(5,26,1480)):
    assert Dg==6*d-4 and Q(2,thr-2*Dg*Dg)==Q(1,64)
assert 2**10 > 928
# second stationary configuration: unit fibre Hessian negative
for d in (4,5):
    dl=Q(1,3**(d-1)-1); assert 2*(d-1)*(3**(d-2)*dl*dl-(1-dl)**2) < 0
    a=Q(1,3**(d-1)); k=(1-a)/a
    # d_+''(0) = -(1-a) - a k^2, d_-''(0) = -(1-a) + a k^2 ; check ratios k and -k
    assert (-(1-a)-a*k*k)/1 == -k and (-(1-a)+a*k*k)/(1-2*a) == k
assert (1-2*Q(1,27))**3 == Q(25,27)**3
# ---- (9)-(11)
assert expU(Q(1,98)) < Q(4,3) and expU(Q(50,49)) < 3 and expU(Q(100,49)) < 9
assert 4*400*Q(1,1568) <= Q(50,49)
Mbound = Q(3,4)+expU(Q(50,49))+expU(Q(100,49))/4; assert Mbound < 6
assert 8*Q(4,3)*Mbound/64 < 1                                # N_j < 1
for d in (4,5):
    assert Q(400**2,4*(d-1)*313600) > Q(1,32)
assert Q(400**2,102400)==Q(25,16)
def bracket_lo(x0,x1):   # rigorous lower bound of (1-x/3)e^{-x/2}-(1-4x/3)e^{-2x} on [x0,x1]
    t1=(1-x1/3)*expL(-x1/2)
    c=1-4*x0/3
    t2=c*expU(-2*x0) if c>0 else Q(0)
    return t1-t2
N=3000; x0=Q(1,32); x1=Q(25,16)
for i in range(N):
    a_=x0+(x1-x0)*i/N; b_=x0+(x1-x0)*(i+1)/N
    assert bracket_lo(a_,b_) > Q(1,64), (a_,b_)
# the hand bounds in the text
assert expU(Q(1,4)) <= Q(4,3) and Q(5,6)*Q(3,4)*Q(6,7)==Q(15,28) and Q(15,28)/32 > Q(1,64)
assert 1-Q(25,48) > Q(3,8) and expL(Q(-25,32)) > Q(1,5) and 1-expU(Q(-3,4)) > Q(2,5)
assert Q(3,8)*Q(1,5)*Q(2,5) > Q(1,64)
assert Q(400**2,64**2)==Q(625,16) > 32
# ---- (12)
assert Q(16,24)*12*(12+2)*49 == 5488 and Q(5488,560)==Q(49,5) and Q(5488,320)==Q(343,20)
assert 5488*Q(16,7)**2 == 28672 and Q(28672,896)==32
# ---- prices
assert [25*7*n*n for n in (28,16)]==[137200,44800]
assert [Q(25*256*n*n,19) for n in (28,16)]==[Q(5017600,19),Q(1638400,19)] and Q(1638400,19) < 102400
print('C1: all exact checks pass')
```

Output: `d=4 w^2=104/729 ... max f/E=10/81 <= 1/8`, `d=5 w^2=1246/10935 ... max f/E=121/1215 <= 1/10`, `C1: all exact checks pass`.

C2 (series identities for (10), moment bound for (12)):

```python
# C2: exact series check of (10) and of the Gaussian fourth moment used in (12). Fractions only.
from fractions import Fraction as Q
from math import factorial
def dfact(n):  # (n)!! for odd n, (-1)!!=1
    r=1
    while n>1: r*=n; n-=2
    return r
K=30
# (a) E cos(r|Z|), Z standard in R^3: moments E|Z|^{2k}=(2k+1)!!.  Compare with (1-r^2)e^{-r^2/2}.
for k in range(K):
    lhs=Q((-1)**k*dfact(2*k+1),factorial(2*k))
    rhs=Q((-1)**k,2**k*factorial(k)) - (Q((-1)**(k-1),2**(k-1)*factorial(k-1)) if k>0 else 0)
    assert lhs==rhs
# (b) Hessian at phi=0 of E cos(n|phi+sigma Z|) (scalar, isotropic). Coefficient of rho^2 in
#     E|rho e1 + sigma Z|^{2k} is sigma^{2k-2} (2k-1)!! k(2k+1)/3 (multinomial, E Z1^2 R^{2m}=E R^{2m+2}/3).
#     Hessian = 2 * coeff of rho^2.  Claim: Hessian of E[1-cos n|.|] = n^2 (1-x/3) e^{-x/2}, x=n^2 sigma^2.
#     Compare power series in n (sigma=1): term n^{2k}.
for k in range(1,K):
    # from series of cos: -sum_k (-1)^k n^{2k}/(2k)! * E|..|^{2k}; take 2*rho^2-coefficient
    hess_1mcos = -Q((-1)**k,factorial(2*k))*2*Q(dfact(2*k-1)*k*(2*k+1),3)
    # n^2 (1-x/3) e^{-x/2} with x=n^2 : coefficient of n^{2k}
    j=k-1
    c = Q((-1)**j,2**j*factorial(j)) - (Q(1,3)*Q((-1)**(j-1),2**(j-1)*factorial(j-1)) if j>0 else 0)
    assert hess_1mcos==c, k
# one colour: E cos(n(phi+sigma Z)) = cos(n phi) e^{-x/2}: Hessian of E[1-cos] = n^2 e^{-x/2} (direct).
# (c) E(sum_j l_j g_j^2)^2 = (sum l)^2 + 2 sum l^2  (E g^4=3): check on random rationals
import random; random.seed(3)
for _ in range(20):
    l=[Q(random.randint(0,50),7) for _ in range(12)]
    lhs=sum(l[i]*l[j]*(3 if i==j else 1) for i in range(12) for j in range(12))
    assert lhs==sum(l)**2+2*sum(x*x for x in l) <= 12*14*max(l)**2
print('C2: series identities for (10) and the moment bound for (12) pass')
```

Output: `C2: series identities for (10) and the moment bound for (12) pass`.

C3 (cochain for (9); argument d = 4 or 5):

```python
# C3: exact check of the cochain used for (9): tau_p >= 1/[4(d-1)].  Fractions only.
# Builds the straight average S of the ternary block on mu-links (period-9 torus), the unit
# cochain at l, the crossing-link compensators, and checks S psi = 0, |curl psi|_p = 1,
# ||curl psi||^2 <= 4(d-1). Loops over every residue class of l and every plaquette p containing l.
import sys
from fractions import Fraction as Q
from itertools import product
d=int(sys.argv[1]); L=9; mu=0
def add(x,e): return tuple((x[i]+e[i])%L for i in range(d))
def u(i,s=1): return tuple(s if j==i else 0 for j in range(d))
def root_of(z):   # cell partition C_y = y + {-1,0,1}^d, y in 3Z^d
    y=tuple(((c+1)//3*3)%L for c in z); t=tuple(((z[i]-y[i]+1)%L)-1 for i in range(d)); return y,t
def S_of(coch):   # coch: dict mu-link base point -> value ; returns dict coarse root -> value
    out={}
    for x,v in coch.items():
        for j in range(3):
            z=add(x,u(mu,-j)); y,t=root_of(z)
            out[y]=out.get(y,Q(0))+v*Q(1,3**d)
    return {k:v for k,v in out.items() if v!=0}
a=Q(1,3**(d-1))
# crossing links of the face of root y: base y+e_mu+s, s in {0}x{-1,0,1}^{d-1}
for y in [(0,)*d]:
    for s in product((-1,0,1),repeat=d-1):
        x=tuple((y[i]+(1 if i==0 else s[i-1]))%L for i in range(d))
        assert S_of({x:Q(1)})=={y:a}
def curl(coch):
    out={}
    for x,v in coch.items():
        for nu in range(1,d):
            p1=(x,nu); out[p1]=out.get(p1,Q(0))+v            # plaquette at x in (mu,nu): +a_mu(x)
            p2=(add(x,u(nu,-1)),nu); out[p2]=out.get(p2,Q(0))-v  # plaquette at x-e_nu: -a_mu(x)
    return {k:v for k,v in out.items() if v!=0}
worst=Q(0); cases=0
for r in product((-1,0,1),repeat=d):          # residue of l relative to root 0
    l=tuple(c%L for c in r)
    Sl=S_of({l:Q(1)}); assert sum(Sl.values())==a
    sl=r[1:]
    # compensator transverse offset differing from sl in >=2 coordinates
    comp_s=tuple((-1 if c!=-1 else 1) if i<2 else c for i,c in enumerate(sl))
    assert sum(1 for i in range(d-1) if comp_s[i]!=sl[i])>=2
    psi={l:Q(1)}
    for yc,val in Sl.items():
        x=tuple((yc[i]+(1 if i==0 else comp_s[i-1]))%L for i in range(d))
        psi[x]=psi.get(x,Q(0))-val/a
    assert S_of(psi)=={}
    C=curl(psi)
    for nu in range(1,d):
        for p in ((l,nu),(add(l,u(nu,-1)),nu)):
            assert abs(C[p])==1
            cases+=1
    nrm=sum(v*v for v in C.values()); worst=max(worst,nrm); assert nrm<=4*(d-1)
print('d=%d: %d (l,p) cases; S psi=0, |curl psi|_p=1, max ||curl psi||^2=%s <= %d'%(d,cases,worst,4*(d-1)))
```

Output: `d=4: 486 (l,p) cases; ... max ||curl psi||^2=12 <= 12`; `d=5: 1944 (l,p) cases; ... max ||curl psi||^2=16 <= 16`.

G1 (float guides only, not proofs):

```python
# G1: float guides only (not proofs).
import math, random, itertools
random.seed(7)
# (a) Parseval for the box symbol and the alias operator-norm bound 3 sqrt(1-b^2), d=4
worst=0
for _ in range(2000):
    k=[random.uniform(-math.pi/3,math.pi/3) for _ in range(4)]
    lam=sum(4*math.sin(x/2)**2 for x in k)
    tot=0; b0=None; rows=[0]*4
    for n in itertools.product(range(3),repeat=4):
        kp=[k[i]+2*math.pi*n[i]/3 for i in range(4)]
        b=math.prod((1+2*math.cos(x))/3 for x in kp); tot+=b*b
        if n==(0,)*4: b0=b; continue
        for m in range(4): rows[m]+=b*b*abs(1+complex(math.cos(kp[m]),math.sin(kp[m]))+complex(math.cos(2*kp[m]),math.sin(2*kp[m])))**2
    assert abs(tot-1)<1e-12
    worst=max(worst,max(math.sqrt(r) for r in rows)/(3*math.sqrt(max(1e-300,1-b0*b0))))
    assert b0>=1-lam/3-1e-12
print('Parseval sum=1; max ratio of alias row norm to 3sqrt(1-b^2):',round(worst,6))
# (b) (8): finite-difference second derivative of log(1+R(theta)) vs the closed form
for d,m in ((4,3),(5,3),(4,1)):
    a=3.0**(1-d); k=(1-a)/a; kap=0.37
    def logR(th):
        t=math.sqrt(1-k*k*math.sin(th)**2); dp=(1-a)*math.cos(th)+a*t; dm=(1-a)*math.cos(th)-a*t
        return math.log(1+(dm/dp)**m*math.exp(-2*kap*t*math.cos(th)))
    e=1e-4; fd=(logR(e)-2*logR(0)+logR(-e))/e**2
    R0=(1-2*a)**m*math.exp(-2*kap); cf=R0/(1+R0)*(2*m*k+2*kap*(1+k*k))
    print('d=%d m=%d: finite difference %.6f, formula (8) %.6f'%(d,m,fd,cf))
# (c) (5): Monte Carlo of disk density bound: tilted S^3 law, x = projection to a plane perp to s
for kap in (0.5,5.0,40.0):
    n=200000; cnt=0; eps=0.05
    # sample vMF on S^3 with mean direction e0 via rejection from uniform (small kap) / simple Wood alg skipped: use rejection
    acc=0; tries=0
    while acc<20000:
        g=[random.gauss(0,1) for _ in range(4)]; r=math.sqrt(sum(x*x for x in g)); uvec=[x/r for x in g]
        tries+=1
        if random.random()<math.exp(kap*(uvec[0]-1)):
            acc+=1
            if uvec[2]**2+uvec[3]**2<=eps*eps: cnt+=1
    print('kappa=%.1f: P(|x|<=%.2f)=%.5f  bound e(1+k)eps^2=%.5f'%(kap,eps,cnt/acc,math.e*(1+kap)*eps*eps))
# (d) trial lift identity |e^{ip}-1| = 3b|e^{ip/3}-1|, b=(1+2cos(p/3))/3
for p in (0.01,0.3,1.0,2.5):
    b=(1+2*math.cos(p/3))/3
    assert abs(abs(complex(math.cos(p)-1,math.sin(p)))-3*b*abs(complex(math.cos(p/3)-1,math.sin(p/3))))<1e-12
print('trial-lift identity holds at sampled p')
```

Output: Parseval sum 1, alias ratio max 1.0; (8) finite differences 180.4759/180.4754, 1600.667/1600.627, 169.4386/169.4381; Monte Carlo P = 0.0028, 0.0075, 0.0493 against bounds 0.0102, 0.0408, 0.2786.

S4 variant: the parent check script S4 (in `library/gap-weak-tool-astra62-check-opus.md`) with the single line `c2=F(5,4)*(1+(1+F(17,18))**2)`. Output: periods 9 and 12, PSD True, float best constants about 0.7236 and 1.0000 against 5.9761.

### Provenance

Checked line by line by Claude Opus 5.5 in this session. The C and G scripts are my own and do not reuse the author replay. No Lean run. The author is gpt-6.2-astra.

VERDICT: HOLDS WITH CORRECTIONS - every PROVED item, including (1), (3), (4) with yC <= 256/19, (5)-(6), (7), the negative result (11), the bound 5488/y in (12), the four prices and the twins, checks out with exact arithmetic, and the only corrections are a negligible (1+4h) factor in the K7 twin of (4) and the note that the author replay tests final arithmetic only.
