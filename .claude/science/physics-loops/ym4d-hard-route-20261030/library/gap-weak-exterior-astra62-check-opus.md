# Check of gap-weak-exterior-astra62.md (row 1878)

Checker: Claude Opus 5.5 (Anthropic), line by line. Not an independent
derivation of the whole design. Exact checks use Python `fractions`.

## Plan

1. Read the file in full. List every PROVED item.
2. Read the tool (row 1860) and return (row 1870) notes only where the file
   relies on them.
3. Check each PROVED item: (2) density, positivity, C^2; (13) plaquette
   probabilities; (15)-(16) mean diagonal covariance; (20)-(22) correlations
   after finitely many blocks; (25) rooted mass bound; the negative result on
   diagonal data; the fold; the twins (U(1), 5D SU(2), K7).
4. Redo finite exact computations with exact rationals.
5. Run the file's exact arithmetic replay if it is cheap. Say if it tests a
   load-bearing step.
6. Verdict per item and a final VERDICT line.

## Findings (written as I go)

### Replay

The file's "Exact arithmetic replay" ran with `nice python3 -I`. It took
0.14 s and about 16 MB. Exit status 0. All 44 assertions passed. It checks
path counts, the visit bound $p_i\le 1/(2d)+a$, the shared-word fraction
$2/3$, link counts, and the rational margins. It does not test a proof
step by itself. It does test load-bearing finite inputs: the $2/3$ fraction
behind $\sigma_{\min}(M_e)\ge a/3$ (used by (4)), the visit bound and mean
length in (11), the counts $240$, $212$, $365$ in (10)-(13), and the margins
in (13), (15), (16), (25).

### Item 1. Formula (2), the exterior density

Checked line by line. $U_e=w_c s_e$, $s_{e_0}=1$, preserves product Haar.
The face mean is $D_c(b)w_c$ with $D_c$ as in (1), since
$\sum_P\pi_P=1$ gives $D_c=I$ at all links one. The push-forward of uniform
$w$ under $w\mapsto Dw/|Dw|$ has density $|\det D|^{-1}|D^{-1}v|^{-n}$
against normalized Haar. This is the angular central Gaussian density with
$\Sigma=DD^t$. So $J_c$ is right. The null set of $\det D_c=0$ follows from
real analyticity and $\det D_c=1$ at the identity on a connected product of
spheres. The extension to every prescribed $V$ (the gauge-equivariance step
for $E_c$, then the cutoff and monotone limit) is sound. I checked
$D'_c(AqB^{-1})=A(D_cq)B^{-1}$ under $U_e\mapsto AU_eB^{-1}$, internal links
conjugated, $s_e\mapsto Bs_eB^{-1}$.

Twins. U(1): $D_c$ is multiplication by $D_c(1)$; then
$|D^{-1}v|^{-2}=|D_c(1)|^2$ and $\det=|D_c(1)|^2$, so $J_c=1$. K7: with
$x=\operatorname{tr}U/2=1-q$, $(4x^2-1)/3=1-8q/3+4q^2/3$, so the weight is
$\exp[-Yq+(4\beta_A/3)q^2]$ up to a constant, $Y=\beta_F+8\beta_A/3$.
Correct. 5D: $3^4$ crossings. Correct.

Verdict: **HOLDS.**

### Item 2. Positivity and twice differentiability, (3)-(8)

- (3): $\|M_e\|\le a$ by the triangle inequality. Each transverse offset
  has total path weight $3\cdot3^{-d}=a$. The central matrix is $a$ times an
  orthogonal map (all three longitudinal offsets reduce to the same word;
  I checked this by hand). For $\pm e_\nu$ the fraction $2/3$ shares one
  reduced word, so $\sigma_{\min}\ge 2a/3-a/3=a/3$.
- (4): one integration by parts in $t$ costs $(4/\pi)(1+\text{derivative
  bound})/|M_e^t\xi|$. Total variation of $2\sqrt{1-t^2}/\pi$ is $4/\pi$;
  $\rho|A'|\le(2/\pi)|\partial_\theta A|$ integrates to $(4/\pi)$. Seven
  steps give at most $C(8/\pi)^7(3/a)^7|\xi|^{-7}<C(9/a)^7|\xi|^{-7}$.
  Correct.
- (5): $(2\pi)^{-4}|S^3|=1/(8\pi^2)$; the two radial integrals give
  $D^{4+l}/(4+l)$ and $D^{4+l}/(3-l)$. Correct for $l\le2$.
- (6): $K(v)=2\pi^2\int_0^1t^3f(tv)dt$ against normalized Haar. The
  second great-circle derivative is $t^2D^2f[v',v']+t\nabla f\cdot v''$,
  giving $H_2/6+H_1/5$. Correct.
- (7): cap mass $(2/\pi)\int_0^\epsilon\sin^2\ge 8\epsilon^3/(3\pi^3)
  \ge\epsilon^3/24$. Noncentral deviation is at most
  $\epsilon\sum\|M_e\|\le\epsilon=a/4$. The radial root is
  $r\ge -a/4+\sqrt{a^2-a^2/16}=a(\sqrt{15}-1)/4>a/2$. I rederived the row 1870
  (7) branch density $(r/a)^{n-1}a/\sqrt f$ from the surface-projection
  factor $r^{n-1}/(a^{n-1}|\cos\alpha|)$, $\cos\alpha=\pm\sqrt f/a$. So the
  branch gives at least $(1/2)^3$. Correct.
- (8) and the iteration: the selected crossing sets of distinct faces are
  disjoint, the transform factorizes in its bound, and Fourier inversion
  with at most two frequency powers per face converges. Positivity by
  comparison with $(\min g)$ times Haar and (7) per face. Correct.

Twins: U(1) short proof by the common phase and $J=1$ is correct. 5D
($m=81$) and K7 ($B_*$ uses $|(4x^2-1)/3|\le(4e^8+1)/3$ for $|x|\le e^4$)
are correct.

Verdict: **HOLDS.** The constants are huge in $\beta$; the file says so.

### Independent computations

I wrote two exact scripts and one float guide. They use a different
encoding from the replay. Each script ran in under one second.

- Combinatorics (exact). The tree "coordinates $\nu>\mu$ at root" has
  $80$ links in 4D and $242$ in 5D. It is a spanning tree. Free links:
  $136$ and $568$. Each free link pairs with a distinct plaquette whose two
  transverse sides are tree links, and the paired edge has strictly fewer
  displaced higher coordinates. So the triangular change of variables in
  (10) is valid. Cut counts per cell: $(216,216,54)$ in 4D and
  $(1080,1080,270)$ in 5D. The face graph after removing the seven selected
  crossings has $20$ vertices, $24$ edges, one component in 4D. In 5D it has
  $74$ vertices, one component. The (14) average is
  $\mathbb E(j^2+4j)^2=1802/9<201$.
- Margins (exact rationals; logs bounded by a truncated atanh series with a
  rational tail bound and range reduction). Results:
  $K_0=7\cdot243^4/192<2^{32}$ and $2K_0<243^4$. The bracket of (13) is at most
  $2474$ at $y=102400$ and $2521$ at $y=313600$, below $2671$.
  $\mathbb E[S_C\mid V=1]\le0.0277$ and $\le0.0092$ there. The (16) brackets
  are at most $2266$ ($y\ge2^{32}$) and $2921$ ($y\le2^{32}$). They give
  $y\cdot$(mean diagonal) $\le7.2$ and $\le9.3$, below $10$. The (11)
  constants are $1.519$ (4D) and $1.222$ (5D), both below $25/16$. The cap
  energies are $729/2<365$ and $3645/2<1823$. $\log_2 L_4^{-1}<649.1$, below
  $679$. $\sum(n+1)^2\theta^n=(1+\theta)/(1-\theta)^3$ was checked at
  $\theta=1/2$. The rooted sum $2\xi/(1-2\Delta^2\xi)=1/(3\Delta^2)$ is exact.
- Float guide only. With random Haar links I computed $\sigma_{\min}(M_e)/a$
  for the axial offsets. The minimum over 30 4D samples was $0.3372$. In 5D,
  over 4 samples on all four axes, it was $0.3373$. Both are above $1/3$, as
  claimed. So the bound $a/3$ is nearly sharp.

### Item 3. Plaquette probabilities (13)

(9): $\log Z_t(1)$ is the log of a Laplace transform of a positive measure,
so it is convex. The tangent inequality gives
$(y-t)\langle S\rangle_y\le\log Z_t-\log Z_y$. Correct.

(10): I checked the tree gauge, the pairing (see above), the $19$-edge tree on
the $20$ remaining crossings, and $K_0=2\pi^2H_0/4$ at $C=1$. The seven
selected crossings appear in no kept term, so $C=1$ is right. The Haar law of
$q=1-\operatorname{Re}U$ is $2\sqrt{q(2-q)}/\pi$ and
$I(t)\le\sqrt{2/\pi}\,t^{-3/2}$. Correct.

(11)-(12): cap mass, $\sigma^2\le3\eta^2/5$ (association inequality),
$\|D-I\|\le\bar\ell\eta<1/32$, $J\ge(31/32)^4$, the identity
$|w-1|^2=2|u|^2/(1+r)$, and $|u|\le|\operatorname{Im}D1|/(1-\delta)$ all
check. Efron-Stein with the visit weights $p_i$ gives (11). The plaquette
chords $2\sigma$, $(2+5\eta/2)\sigma$, $7\sigma$ check. For a single cut the
cyclic trace puts $w$ only in $w^{-1}Bw$ with $B$ in cell one. For a double
cut all four links are crossings of four different faces. Hence four
restorations.

(13): I rederived the bracket from (9), (10), (12) with $t=y/8$. The
$\log y$ coefficient is $360-318=42$. $240\log40=240\log5+720\log2$
comes from the cap mass. The term $212\log\sqrt{2/\pi}<0$ is dropped
legitimately. The probability step is Markov on $S_C\ge1$, since a
nonpositive trace gives $q\ge1$. The right side of (13) is decreasing for
$y\ge102400$, so the bound holds at and above each floor.

Twins. U(1): I rederived $(7y/8)\mathbb E S_C\le365+240\log(2\pi)+120\log8$
(cap mass $\eta/\pi$, $I_1(t)\le t^{-1/2}$, no $K_0$, $J=1$). 5D: counts
$568,73,933,968,1823$ and the bracket coefficients $105/2$ and $2799/2$ check.
K7: $bq\le q-\kappa q^2\le q$ on $[0,2]$ holds because $1-b=2\kappa$. It gives
the extra $318\log(1/b)$.

Verdict: **HOLDS.** Scope as stated: untwisted torus, $V=1$, bare entry, one
cell, no product over cells.

### Item 4. Mean diagonal covariance (15)-(16)

(15): the 240 coordinates are distinct fine plaquettes over the whole torus.
So by translation their expected deficit sum per cell is at most
$\langle S_C\rangle$. Global conjugation gives zero means and scalar
$3\times3$ blocks. $|\operatorname{Im}G|^2\le2q(G)$. The constant
$2\cdot3072/720=128/15$ checks.

(16): with the frames of (15), $(j^2+6j)s\le40s$ for $j\le4$. At $s=1/64$
this gives $\langle q,Dq\rangle\ge1-1600/8192>1/2$, so the condition number
is below two. A bad face forces a plaquette with $q>2^{-13}$. Each plaquette
lies in at most $2d$ double cells, so $S\ge2^{-17}l$. On good faces
$J\le\sigma_{\max}^4/\sigma_{\min}^4\le16$. On bad faces the integral of $J$
over the relative links is the Haar angular density, at most $K_0$. The
transverse tree plaquettes are $s_f^{-1}s_e$ up to conjugation and do not see
$w$. The subset sum gives (16). The step $K_0e^{-t/2^{18}}\le z^{-39}$ at
$t\ge2^{29}$ and the final constants check. Note $17^4<32^4$ is used
loosely, which is harmless.

Twins: 5D ($568,80,5$; $z^{-120}$ at $t\ge2^{37}$; $\log_2K_0<33.3$) and
K7 ($Z^{\rm mix}_t\le Z^{\rm Wilson}_{bt}$, $+360\log(1/b)$) check. U(1)
needs no bad-face split.

Verdict: **HOLDS.** It is a trace average of diagonal blocks only, as the
file says.

### Item 5. Correlations after finitely many blocks (20)-(22)

(20): at fixed terminal interiors each terminal face depends only on its
own interface crossings. Recursion over nested disjoint patches is correct.
The recursion $e_{k+1}=1+me_k$ matches $e_k=1+\dots+m^{k-1}$.

(21): the numerator propagates as $e^{B_k+B_{*,k}}U_d^{e_k}$. The
denominator is at least $e^{-2B_k}L_d^{e_k}$. The ratio is $M_k$. Correct
as a bound. Small editorial point: $B,B_*$ are defined in the display after
(3), not in "(3)-(4)".

(22): the reference law (internal Haar plus one uniform sampler per face)
gives the weight $\prod_c k_H(v_c\mid I)\prod_pe^{-y_0q_p}$. Each factor is
local to slabs $i,i+1$. The bounds $[e^{-2y_0N}L_d^{dhe_k},K_0^{dhe_k}]$
give the stated ratio. The Doeblin bridge argument and the covariance bound
are standard and correct.

Twins: U(1) angular density one; $|S_c|\le N_ky_0$ with
$N_k=2(d-1)3^{k(d-2)}$ double cuts at the interface boundary; the strip
condition $N_ky_0\sinh|\operatorname{Im}z|<\pi/2$ gives positive real parts.
5D and K7 substitutions check.

Verdict: **HOLDS.** The constant $\epsilon_{h,k}$ tends to zero
exponentially in $h$. So this gives no volume-uniform decay, as stated.

### Item 6. Rooted mass bound (25), with (23)-(24)

(23): at most $4d-1$ incident faces and $8{d\choose2}3^{kd}$ changeable
plaquettes. The marginal of $v_c$ under Haar is Haar, and $p_H(E\mid v_c)$
is constant. So the numerator integral equals $p_H(E)$. Correct.

(24): $N=4dm+m-1$ (4D: $458$), degree $b_0=8(2d+3)$ as a polynomial in
$e^{it}$. I rederived the Lagrange step:
$1\le(b_0+1)u[2\pi(b_0+1)/L]^{b_0}$, then probability at most
$8(b_0+1)u^{1/b_0}$. The exposure argument with levels $\delta^{i/N}$ and
the union bound give $8N(b_0+1)\delta^{1/(Nb_0)}$. $\sigma_c\le\delta$
implies $|\det D_c|\le\delta$ since $\|D_c\|\le1$. The depth-$k$ density
factor $K_0^{(N+1)e_{k-1}}$ and the inverse moment formula check.

(25): disjoint-endpoint subsets of size at least $|X|/(4d-1)$; iterated
conditioning; the connected-set count $\Delta^{2(n-1)}$ with $\Delta=6d-4$
from row 1860 (its line on link adjacency); the sum $1/(3\Delta^2)$. The
rational cutoff $2^{-40304(15552y+10864)}$ is smaller than $\delta_{1,y}$, so
the bound applies. It gives $1/1200$ in 4D.

Twins: U(1) ($|D_c(1)|^2$ has degree at most $b_0$), 5D
($N=1700$, $b_0=104$, $\Delta=26$), K7 (cost $2Y_0$ per changed plaquette)
check.

Verdict: **HOLDS.** It prices only the extreme cutoff in (25), as the file
says.

### Item 7. Negative result on diagonal data

On direction-1 faces the crossings at $\pm e_2$ are $e^{\pm aT}$. All other
links are one. Then each polar mean is $a(25+2\cos a)$ times one. Paths of
other faces never use these links. So the field lies on the flat fibre.
Chords are at most $4a$, so each deficit is at most $1/(2y)$ and
$S_C\le243/y$. The coordinate $X=T\sin a$ is the same in every cell. Its
spatial covariance is $(\sin^2a/3)J_n\otimes I_3$, with top eigenvalue
$n\sin^2a/3$. With $\sin a\ge a/2$, $y$ times it is at least $n/192$.
Correct. Note that this is a test law on the fibre, not the Wilson
posterior. The file says this.

Twins (U(1) fair sign, no factor $3$; 5D; K7 with $q-\kappa q^2\le q$)
check.

Verdict: **HOLDS.**

### Item 8. The fold

$f=a^2-(1-a)^2\sin^2(\theta-t)$ on the test configuration. At $\theta_0$:
$f=0$, $H\cdot1=h_0=\sqrt{1-2a}$, $\partial_\theta f=-2ah_0$,
$\partial_tf=2ah_0$. All check. On the strip $-ah_0t/2<x<-ah_0t/4$ the bounds
$ah_0<\partial_tf<3ah_0$ give $0<f(b,t)<3ah_0t$. At $t=0$ the strip has
$f<0$, so its conditional mass is zero. The branch density is
$(r/a)^{n-1}a/\sqrt f\ge c/\sqrt t$; I rederived it above. The strip volume
is of order $t$. So total variation is at least $c\sqrt t$, which is not
$O(t)$. The pointwise-convention remark (closed inner strip, cutoff) closes
the measure-zero issue.

Twins: the circle fold with $n=2$ is the same geometry. 5D uses
$a=1/81$. K7 has a positive weight on the patch. All check. The fold concerns
raw nonpivot coordinates. It does not conflict with the smooth law in
relative coordinates or with the $C^2$ marginal.

Verdict: **HOLDS.**

### Item 9. Twins, summary

U(1), 5D SU(2) and K7 readings were checked with each item above. All hold.

### PROVED items outside the requested list (spot checks)

- (14) and the analytic ball: the swap counts give $(j^2+4j)s$. The
  continuation bound $4\epsilon+4\epsilon^2$ uses $|D^{-1}v|\ge1$ and
  $\|D^{-1}\|\le2$. It checks.
- (17)-(19): $\partial_c\partial_f\log Z$ is the covariance of the scores.
  The (18) quotient bound is $(z_1^2+z_2^2)/2$. The (19) second derivative is
  $\langle A''\rangle+\operatorname{Var}A'$ with the sign for $\Gamma=-\log Z$.
  These check.
- Nonflat coarse data, $(\sqrt{365}+\sqrt{ys_V})^2$: the $L^2$ triangle
  inequality structure checks. I did not redo every chord constant.
- Sector and period scope: read, not re-derived.

## Scope of this check

- No step failed. I found no counterexample.
- One editorial slip only: (21) cites "(3)-(4)" for $B,B_*$. They are defined
  in the display after (3). This does not change any statement.
- The ARGUED and GUESSED parts (target (26), the band prices) were not
  checked as proofs. The file leaves them open, and so does this check.
- This check reads the file and rederives its steps. It is not an
  independent derivation of the design. The replay is the author's own
  script. My scripts use a different encoding of the same counts.

VERDICT: HOLDS — every requested PROVED item (2), (13), (15)-(16), (20)-(22), (25), the diagonal-data test law, the fold and the U(1)/5D/K7 twins rederives correctly by hand and with independent exact arithmetic, with only a cosmetic cross-reference slip in (21).
