# Check of row 1868: library/gap-weak-gauss-astra62.md

Checker: Claude (Opus 5.5), row 1879. Line-by-line check of the PROVED items.
Source: lane branch lead-wmix at 54a251411.

## Plan

1. Read the write-up in full. Read the tool design (row 1860) and its check only where needed.
2. Check each PROVED item by hand.
3. Redo the finite exact computations in exact rational arithmetic (python3 -I, fractions).
4. Run the file's exact finite-torus replay if it is small enough.
5. Give one verdict per item, then one final VERDICT line.

## Findings

(written as the check proceeds)

### Environment note

`python3 -I` on this machine has no SymPy and no NumPy. All checks below use only the standard library (`fractions`, plain integers). Modular steps use the Mersenne primes $2^{61}-1$ and $2^{89}-1$ with rational reconstruction; two independent primes must agree.

### F1. What $c$ is

$c=11\log3/(3\pi^2)\approx0.408146$. It is the one-loop decrement of $y=\beta=4/g^2$ for one scale-3 block step in 4D SU(2): $\Delta(1/g^2)=2\beta_0\log3$ with $\beta_0=22/(48\pi^2)$, so $\Delta y=8\beta_0\log 3=11\log3/(3\pi^2)$. Row 1860 (W) uses it as the target, and row 1868 tests the bare Gaussian decrement against $c\pm1/16$.

### F2. y-independence of the bare coefficient (PROVED item) -- HOLDS

Scaling $A\to yA$ scales $\lambda$ and $H$ by $y$ and fixes the saddle, $Q$, $D$ and $A_s$. So $\tfrac12\log\det(H|_K)$ gains $(k/2)\log y$ with $k$ fixed by the block. The subtraction $[\cdot]_1^V$ removes it. The tree part is $y\,\mathcal B(A)$ and the parent Gaussian is zero, so $b^0=-\mathcal B(G)$ has no $y$. The K7 statement along a ray of fixed $\alpha$ follows the same way. The consequence "admissible set is all $y>0$ or empty" is immediate. Existence of the two limits is a separate claim (the analyticity paragraph); this item is conditional on it, as written.

### F3. Saddle response (2) -- HOLDS

Checked by hand and in exact arithmetic (script `arith2.py` in the appendix; complex rational points on the unit circle $z=(3+4i)/5$, $(-7+24i)/25$, $(119-120i)/169$).

- The Euler equation makes $B_{j-1},d_1,d_2,B_j$ an arithmetic progression with step $-\ell_j$. This gives $3\ell_j=B_{j-1}-B_j$ and the two interior differences $(2B_{j-1}+B_j)/3$, $(B_{j-1}+2B_j)/3$.
- The cell sum is $3w_{3j}-\ell_j$, so $w_{3j}=(v_j+\ell_j)/3$.
- Matching the outgoing difference gives $4B_{j-1}+19B_j+4B_{j+1}=3(v_{j+1}-v_j)$. Its symbol is $4z+19+4/z=27-4s$. So $B_j=3(z-1)v_j/(27-4s)$ and $\ell_j=sv_j/(27-4s)$. All three identities hold exactly at the three test points.
- At $p=\pi$: amplitudes $(3,5,3)/11$. As $p\to0$ each fine difference over $(z-1)v_j$ tends to $1/9$.
- Multiplier: on this lift the internal out-and-back segments cancel bond by bond (the field is $x_2$-independent), and $Q^*$ puts $\lambda_j/n$ on each 2-bond of the cell. So $\lambda_j=n\ell_j$. At amplitude 11 and $p=\pi$, $\lambda_j=108(-1)^j$.
- Independent confirmation on the $(6,3,3,3)$ torus (script `u1full.py`): with $w=(5,3,-3,-5,-3,3)$ on 2-bonds, exact integer checks give $Q\phi_1=v$, $D_1^*D_1\phi_1=Q^*\lambda_1$ and $D^*\phi_1=0$, and the bordered flat matrix is nonsingular (pivots exist mod two primes). So (2) is the unique minimizing lift there.
- Tree stiffness $n/(27-4s)\to1$ (4D), $3$ (5D): follows from $A_{\min}=\tfrac12\langle\lambda,v\rangle$. Holds.

The oddness argument for vanishing second jets is standard (conjugation $T\to-T$ plus uniqueness). I accept it.

### F4. Both Jacobians in tree coordinates and the $-4/9$ (5) -- HOLDS WITH ONE WORDING CORRECTION

- Site Jacobian one in maximal-tree gauge: standard, holds.
- Pivot: the face-crossing link at transverse offset zero lies on the straight segments of exactly the three paths with $t_\perp=0$, never on an internal path (internal paths stay in one cell) and never in another row. The three paths reduce by backtracking to the straight transport. Weight $3/3^d=1/n$. Holds.
- $J_c=(nr)^{-m}|u\cdot v|$: $dv=(nr)^{-1}P_v\,du$ with $du\in u^\perp$; the projection $u^\perp\to v^\perp$ has determinant $|u\cdot v|$. Holds, also on the circle.
- (4): along the saddle all paths lie in the Cartan circle. $r^2=1-\mathrm{Var}L+O(L^4)$ and $u\cdot v=\cos(L_0-\bar L)+O(L^3)$, so the two probe second derivatives of $\log J_c$ sum to $m\,\mathbb E|L-\bar L|^2-|L_0-\bar L|^2$. Holds.
- Limits: direction 2 gives $\mathbb E(t_1/3)^2=2/27$, direction 1 gives $\mathbb E(t_2/3)^2=2/27$, straight error $O(s^2)/s\to0$. So $\mathcal B(\sum\log J_c)=4m/27$; $m=3$ gives $4/9$, and $b^0=b_{\rm form}-4/9$. Holds.
- Finite price at $p=\pi$, exact (script `arith.py`): direction-2 variance $8/121$, straight error $16/121$, direction-1 weights $2/3,1/6,1/6$, $\mathbb E|L|^2=472/1089$, price $(136m-36)/1089$. All hold.
- **Correction (wording only).** The text says "given $t_2\ne0$ ... Its variance is $472/1089$". The number $472/1089$ is the *unconditional* mean of $|L|^2$ over all paths (paths with $t_2=0$ contribute zero). The conditional value is $708/1089$. The price formula uses the unconditional value, so the result stands.
- Twins: $-4/27$ (U(1)), $-4/9$ (5D, in $\mathcal B$ units), $-4/9$ (K7). Hold.
- The site-convention comparison ($3^{d-4}G_s$, $77/38880$, 5D $3(1-4/243)/1200$): the bound $|$fine difference$|\le3|z-1|/11$ and the $3hv/44$ circulation bound hold; the numbers hold exactly. The walk-by-walk limit follows row 1860 (2). I did not recheck row 1860.

### F5. Bulk difference at K7 (6) -- HOLDS

- Quartic part of $q^2$ is $|X|^4/4$; its Hessian at $X_0=tD_1a$ is $|X_0|^2|Y|^2+2\langle X_0,Y\rangle^2$. Corrections from the nonlinear plaquette map are $O(t^3)$. Holds.
- Colour weights at a Cartan background: neutral $1+2=3$, each charged $1$; total $m+2$. Holds.
- The two actions share saddle, multiplier and Jacobian jets through order two (the $q^2$ gradient is $O(t^3)$); the first $t$-derivative of the inserted Hessian is zero. So only $\tfrac12\operatorname{Tr}(H_K^{-1}H''_{\rm ins})$ survives. Holds.
- $\operatorname{Tr}P=(d-1)(V_f-V_c)$ needs $D_1|_{K_0}$ injective. That is row 1860 (5) on admitted tori, and on $(6,3,3,3)$ it follows from the nonsingular bordered matrix in F3. Equal orientation sums by coordinate permutation give mean 12-diagonal $(2/d)(1-3^{-d})$. With $|D_1a|^2/s\to1/81$ on every residue and volume ratio $3^d$, (6) follows.
- Exact values (script `arith.py`): $200\alpha/81$, $40\alpha/27$, $484\alpha/81$; at $(3/2,9/10)$: $Y=39/10$, $\alpha=4/13$, difference $800/1053>1/8$; geodesic excesses $100/243$, $20/81$, $242/243$ from $\theta^2/2=q+q^2/6+O(q^3)$, i.e. $\alpha=-1/6$. All hold.
- Finite-volume cross-check: on $(6,3,3,3)$ my independent U(1) code gives the Wilson half-trace $\tfrac12\operatorname{Tr}(X_{11}H''_W)=-8745076/15015=-(712/33+22W_4/3)$. This is exactly the neutral finite K7 slope the note uses after (9): neutral shift $\alpha(1424/11+44W_4)/968$. The full three-colour factor $5/3$ is the colour-weight argument above.

The rectangular-box step ("volume-uniform inverse on the constrained fibre") rests on the Bloch inverse bound later in the note. I did not recheck that bound's constants ($15\cdot73^2$, $2^{23}$, $2^{30}$).

### F6. Conditional small fibre (7) -- HOLDS

- Geometry of the free links: primary end residues have one nonzero coordinate, secondary ends have one zero coordinate at the cyclic successor. Distinct directions never share a vertex; parallel free links differ in $d-2\ge2$ transverse residues or coincide mod 3, so no plaquette holds two. Each free link lies in $k_0=2(d-1)$ plaquettes whose other links are one. Holds.
- Constraint: $a\sin t=2\sin(\theta-t)$, so $\theta=t+\arcsin((a/2)\sin t)$, $R=a\cos t+2C$, $\theta'(0)=n/2$. Holds.
- Coarea on $S^m\times S^m$: $dM\,dM^*=(2/R^2)P_vP_XP_v$ on $v^\perp$, determinant $(2/R^2)^mC^2$, so $J_M=(\sqrt2/R)^mC$. The fibre tangent is exactly $\{(h,-h)\}$. Holds.
- Fibre form: $|Rv-a|^2=4(1-|A_-|^2)$, action $k_0(n-R\cos t)$, $R=a\cos t+\sqrt{4C^2-4|A_-|^2}$, form $k_0\cos t\,I/C$. Holds.
- $G_{\rm face}''(0)=-m/2+(m/2-1)a^2/4+ma/2$ from $(\log C)''=-a^2/4$, $R''/n=-a/2$. Exact table (script `arith.py`): $913/8$, $-529/8$, $7177/8$, K7 shift $-\alpha(m+2)(n/2)^2=-3645/13$ at $\alpha=4/13$; decrements $-913/32$, $529/32$, $-7177/32$, $-913/32+3645/52$. All hold.
- Scope: as the note says, this is a conditional law with frozen exterior. It gives no bound on (5).

### F7. Finite periodic U(1) value (9) -- HOLDS (independent exact recomputation)

**Hand arithmetic (exact, `arith2.py`).** Six-variable factor $252/18-124/6+180/22-52/2-16=-1336/33$. $W_4$ terms $142/7,\ 3656/105,\ 4168/195$, sum $34798/455$. Mean squared background difference $44/3$. Then $(1336/33+22W_4/3)/968=2257249/3633630>3/5$. K7 six-variable insertion $3(72/18+152/6+216/22+8/2)=1424/11$. All hold.

**Independent full computation (`u1full.py`).** I built the complete U(1) problem on the unrestricted $(6,3,3,3)$ torus in the orthogonal convention (1), with no symmetry reduction and no tree: 648 fine bonds, 160 non-root gauge sites, 8 normalized coarse rows built from all $633$ weighted paths per row. In U(1), $D$ and $A_s$ are constant and $S'(0)=0$, so $G''(0)=\tfrac12\operatorname{Tr}(S_0^{-1}S'')$ with
$S''=\begin{pmatrix}-D_1^*\mathrm{diag}(\phi_{1,P}^2)D_1+2\sum_c\lambda_{1,c}\mathbb E_c[\delta L_1\,\delta l\,\delta l^*] & Q''^*\\ Q''&0\end{pmatrix}$, $Q''_c=-\mathbb E_c[(\delta L_1)^2\delta l]$,
derived from the cumulant expansion of the normalized argument $\arg\mathbb E e^{iL}=\mathbb EL-\kappa_3/6+\dots$. This is a different coordinate system, row normalization and code path from the note's tree-coordinate raw-row replay. The $656\times656$ inverse was formed mod $2^{61}-1$ and mod $2^{89}-1$; rational reconstruction from each prime gave identical traces:

| piece | $\tfrac12\operatorname{Tr}$ |
|---|---:|
| Wilson cosine | $-8745076/15015$ |
| current | $-192/11$ |
| row second derivative | $-16/11$ |
| total $G''$ | $-9028996/15015$ |

Decrement $-G''/968=2257249/3633630$, exactly (9). The Wilson piece equals $-(712/33+22W_4/3)$ and the non-Wilson piece equals $-208/11=-1336/33+712/33$. So the split "six-variable factor plus Wilson-only high modes" is also confirmed. Runtime about 26 s per prime, memory well under 1 GB.

Caveat on method: agreement of two independent primes is a randomized certificate, not a deductive proof. The chance of a coincidental match is negligible.

### F8. Charged symmetry sector (10) -- HOLDS (arithmetic exact; derivation checked by hand, not recomputed from the full operator)

- Sector: the character (odd under $R_3$, odd under $R_4$, odd under $3\leftrightarrow4$) is a one-dimensional character of the dihedral group, since $R_4=\sigma R_3\sigma$. The background and block commute with the group, so the isotypic part reduces $S(t)$. Scalars odd in both reflections are $\propto s(x_3)s(x_4)$, which is even under the swap, so no site mode and no 1-/2-bond component. A coarse row would need both reflection signs; none has them (the coarse torus has period one in $x_3,x_4$). Holds.
- Profiles: a reflected bond reverses, so $f(0)=f(2)$; $f=(1,1,1),(1,-2,1)$; $N=12,24$; transverse eigenvalues $b=3,6$; divergence zero. Checked exactly. Holds.
- Wilson part: every plaquette with a sector link has zero background flux; only the 23- and 24-plaquettes see the background, as the covariant shift $2-2\cos(k_2+2tw_{x_1})$. Derivatives $4w\sin k_2$, $8w^2\cos k_2$; mean square $43/3$; Fourier coefficients $8/3,-1/3,8/3$ at $l=1,3,5$. Checked exactly.
- Current: on this torus the 2-row path is $P\,e^{\theta T}P^{-1}$ with the same internal bonds out and back, so it is exactly one at flat background. Hence zero first form derivative. $\partial^2$ of the $T$-component of $\mathrm{Ad}_{e^u}T$ is $-4|u|^2$; the reading is nonzero only when both offsets 3 and 4 are nonzero (probability $4/9$), with $|u|^2=1/(18N)$; mean of $w_{3j+t_1}$ is $11(-1)^j/3$; $\lambda'_j=108(-1)^j$. So $C_b=1408/(3N)=352/9,\ 176/9$. Holds. Only diagonal entries in the flat eigenbasis enter $\operatorname{Tr}(H_0^{-1}M)$, as stated.
- Replay values (exact): $S(3),S(6),S(9)=55/42,244/315,649/1170$; $(P_1,P_3)$ at 6 and 9 as stated; profile sum $149456/819$; $-149456/(819\cdot968)=-18682/99099$. All hold.
- Twins: K7 equal (12-curl vanishes on the sector), U(1) none. The 5D rule ($C_b$ unchanged) is plausible by the stated scaling; I did not recompute it.

### F9. Explicit flat inverse (11) -- HOLDS (exact randomized test on two tori; general-$k$ derivation read by hand)

- Derivation read: $s_\mu(q)u_\mu=g_\mu\prod_i(1+2\cos q_i)/3$ by telescoping; the longitudinal part of $F$ drops out of $KFK^*$ because $g^*W=0$; $W$ inverts $P_tDP_t$ on $g^\perp$; $D_\mu>0$ from the alias in $[-\pi/3,\pi/3]^d$; the completing-the-square argument gives all four blocks. Holds.
- Exact test (`inv11.py`): I built every operator in real space with counting inner products: $F=\Delta^{-1}\otimes I-d_0\Delta^{-2}d_0^*$ from exact rational kernels, $K=P_tS_0^{\rm str}$, $W=$ pseudo-inverse of $KFK^*$, $J$ from the replay's tree rule, $V$, $P_g$, $J_0=J-VP_gQ$, and the $k=0$ prescription (constant lift of one third of the coarse amplitude). Then I applied the formula (11) to random integer right-hand sides (entries up to $2^{30}$) and multiplied by the tree-coordinate saddle matrix $S_r(0)$.
  - $(6,3,3,3)$ (coarse momenta $0$, $\pi e_1$; $S_r$ of size $488+8$): $S_rX(f,g)=(f,g)$ exactly in 3 of 3 trials. Also $KFK^*=P_tDP_t$ with $D_\mu=11/108$ on the transverse $k=\pi e_1$ part, so $W=(108/11)P_t=(4n/11)P_t$, as stated. The Fourier formula gives the same $D_2=3^{-4}\sum 9w_1^2/a_1=11/108$.
  - $(6,6,3,3)$ (coarse momenta $\{0,\pi\}^2\times0^2$, including $k=(\pi,\pi,0,0)$ where $g$ has two nonzero entries and the rank-one correction in $W$ is active; rank of $KFK^*$ is 9 as expected): exact in 2 of 2 trials.
- A nonzero row of $S_rX-I$ passes one random trial with probability at most $2^{-31}$, so the test is a strong randomized certificate. It covers only the momenta of these tori; other $k$ rest on the hand derivation.

### F10. Neutral bound $b_n\le20/81<c-1/16$ (12) -- HOLDS

- Neutral block equals the U(1) problem: at a Cartan background the neutral and charged blocks of $S(t)$ decouple, the neutral block is the U(1) block, and the neutral part of $A_s$ is constant. Holds.
- Decomposition: in convention (1), $G''=\tfrac12\operatorname{Tr}(X_{11}H''_W)+\tfrac12\operatorname{Tr}(X_{11}\,{\rm current})+\operatorname{Tr}(Q''X_{12})$ with $X_{12}=\mathcal L$, $D_1X_{11}D_1^*=P$. The Wilson term gives $3^{d-4}(1-3^{-d})/d=20/81$; the current is $O(|p|^3)$; $Q''=-\mathbb E[(\delta L_1)^2\delta l]$ with $(\delta L_1)^2/s\to t_\nu^2/9$ gives $+\tfrac19\tau(R_{12}\mathcal L+R_{21}\mathcal L)$. I rederived each sign. Holds. The finite analogue of this split is confirmed numerically exactly in F7.
- Straight part: window $-(a_\nu/9)\prod_{j\ne\nu}w_j$; sign reduces to $\sum x(3-x)/(A+x)=\sum x(3-x)^2/[(A+x)(A+3)]\ge0$ using $\sum x=6$, $\sum x^2=18$ (which make $\sum x(3-x)=0$). Holds.
- Internal part: I rederived $t^\nu_\nu=-\tfrac19\int B_{\{\nu\}}$ and $t^\nu_i=\tfrac{a_\nu}{27}\int sB_{\{i,\nu\}}$ (independent order clocks; the $\nu$ factor is $(1-s)\cdot0+s(-a_\nu/9)$), the identity $g_\mu\sum_it_i\bar g_iW_{i\mu}=G_kv_\mu(t_\mu-\sum v_it_i)$, the vanishing full-$\mu$ sum, and the cancellation of $s(a_\mu-a_i)$ terms after pairing. The heat-kernel factor bound $\sum_x(1-x/3)e^{-tx}\ge e^{-3t}$ and the split $(1-sx/3)(1-x/3)=(1-s)(1-x/3)+s(1-x/3)^2$ hold. $W\succeq0$, $G_k\ge0$, $v\ge0$. Holds.
- **The inequality with $c$, exactly.** $c=11\log3/(3\pi^2)$. From $\log3=2\,\mathrm{artanh}(1/2)>2(1/2+1/24)=13/12$ and $\pi<22/7$ (so $\pi^2<484/49<10$): $c>143/360$. Then $c-1/16-20/81>143/360-1/16-20/81=569/6480>1/12=540/6480$. In particular $20/81<c-1/16$ with margin above $1/12$ (true margin $\approx0.0985$; $c\approx0.40815$, $20/81+1/16=401/1296\approx0.30941$). Holds.
- 5D twin $242/405=3(1-3^{-5})/5$; K7 twin $20/81+40\alpha/27$. Hold.

### F11. Enclosure $[239/1296,20/81]$ (13) -- HOLDS

- Ratio formula: exact agreement of $-\sum x(3-x)/(A+x)\,/\,(3\sum(3-x)^2/(A+x))$ with $-(A+1)g/(3[3(A+3)^2-(A+4)g])$ for 300 random rational $(A,g)$, computed from the cubic $y^3+6y^2+9y+g$ (roots $-x_j$) without floats. Range $[-1/8,0]$: $|{\rm ratio}|$ increases with $g$, and at $g=4$ the condition is $9A^2+10A+1\ge0$. The value $-4/33$ at $k=\pi e_1$ also follows from (2) weights $(9,15,9)/11$. Holds.
- Straight loss: $W_{\mu\mu}D_\mu=1-v_\mu$, so per ordered pair after averaging $\le(d-1)/(8d)$; $3/32$ in 4D. Holds.
- Internal loss: prefix inequalities on ordered $w=1-x/3$ with $w_1\ge2/3$, $-1/3\le w_3\le0$, $\sum w=\sum w^2=1$. The two-term case of $\sum w^4\ge\tfrac13\sum w^2$ uses $(w_1^2+w_2^2)/2\ge4/9$; this is $1-w_3^2\ge8/9$, i.e. $|w_3|\le1/3$, which the note states one sentence earlier. Abel summation with decreasing $e^{-tx}$ keeps both. $D_\mu\ge3D_0$ from $|h_\mu|^2=9w_\mu^2$. Then $G_kv_\mu=A_\mu/D_\mu\le4/(3D_0)$ gives $4(3/2)^d/(27d)$; $3/16$ in 4D. Holds.
- Total: $\tfrac29(3/32+3/16)=1/16$; $20/81-1/16=239/1296$. 5D: $\tfrac29(1/10+9/40)=13/180$. Exact. Holds.
- Decision tests: necessary interval, sufficient interval, $b_{\rm ch}-2b_n\le c-53/108<0$ (using $\log3<11/10$ from $e^{11/10}>3$ through degree five, $\pi>3$, so $c<121/270<53/108$), K7 change $-160\alpha/81$. All exact. Hold.

### F12. The note's "Exact finite-torus replay" -- NOT RUN

It imports SymPy 1.14.0. `python3 -I` here has no SymPy, and I did not install packages. Its own memory watchdog stops at 2 GB, above the 1 GB limit for this check. Its two assertions concern (9) and the finite K7 slope; F7 confirms both numbers by an independent code path. The replay's printed SU(2) total was not obtained; that belongs to row 1880 in any case.

### Items not in scope and not checked

The Bloch inverse constants ($15\cdot73^2$, $\|S_r\|<64$, $\|X\|<2^{30}$), the truncation-rule bound, and the "current in the bulk limit" argument were read but not checked line by line. (12) uses the current argument only for the $O(|p|^3)$ neutral current, which I checked directly.

## Verdict per PROVED item

| Item | Verdict |
|---|---|
| y-independence of $b^0$ | HOLDS |
| saddle response (2) | HOLDS |
| Jacobians in tree coordinates, $-4/9$ (5) | HOLDS WITH CORRECTION: "given $t_2\ne0$ ... variance $472/1089$" should read "the mean of $\vert L\vert^2$ over all paths is $472/1089$" (conditional value $708/1089$); numbers unaffected |
| bulk difference (6) | HOLDS |
| conditional SU(2) fibre (7) | HOLDS |
| finite U(1) value (9) | HOLDS, independently recomputed exactly |
| charged sector (10) | HOLDS (exact arithmetic, hand derivation) |
| explicit flat inverse (11) | HOLDS (exact randomized test on $(6,3,3,3)$ and $(6,6,3,3)$) |
| $b_n\le20/81<c-1/16$ (12) | HOLDS |
| $[239/1296,20/81]$ (13), U(1) twin, 5D $242/405$ | HOLDS |

## Appendix: scripts (standard library only; run with `nice python3 -I <file>`)

### `arith.py`

```python
from fractions import Fraction as Fr
from math import comb, factorial
import itertools as it
ok=lambda name,cond: print(("OK  " if cond else "FAIL"),name)

# (2) at p=pi: z=-1, s=4
z=-1; s=4
B=Fr(3*(z-1),27-4*s); l=Fr(s,27-4*s)
# cell j=0 with v_0=1, v_{-1}=-1 ; B_{j-1}=B*v_{j-1}
Bm=B*(-1); Bj=B
w0=(1+l)/3; d1=(2*Bm+Bj)/3; d2=(Bm+2*Bj)/3
ok("(2) pi amplitudes (3,5,3)/11",(w0-d1,w0,w0+d2)==(Fr(3,11),Fr(5,11),Fr(3,11)))
ok("(2) Euler: B_{j-1}-d1=d1-d2=d2-B_j=l", Bm-d1==l and d1-d2==l and d2-Bj==l)
ok("(2) cell sum = 1", (w0-d1)+w0+(w0+d2)==1)
# recurrence 4B_{j-1}+19B_j+4B_{j+1}=3(v_{j+1}-v_j) with B_j=beta z^j: beta(4/z+19+4z)=3(z-1)
ok("(2) recurrence symbol 4/z+19+4z=27-4s at z=-1", Fr(4,z)+19+4*z==27-4*s)
# lambda = n*l , 6-site amplitude 11 -> l=4, lambda=108
ok("lambda'=n*l=108 at amplitude 11", 27*l*11==108)

# (4)-(5) p=pi price
w=[Fr(3,11),Fr(5,11),Fr(3,11)]  # residues -1,0,1
var2=sum((3*x-1)**2 for x in w)/3
ok("dir-2 variance 8/121",var2==Fr(8,121))
ok("straight err^2 16/121",(3*w[1]-1)**2==Fr(16,121))
# dir 1: L= t2 (1-z) w_a, z=-1 -> 2 t2 w_a; a=t1 if step1 before step2 else 0
E=Fr(0); tot=Fr(0)
for t in it.product((-1,0,1),repeat=4):
    nz=[i for i in range(4) if t[i]]
    perms=list(it.permutations(nz))
    for pm in perms:
        wt=Fr(1,81*len(perms))
        if t[1]==0: L=0
        else:
            a = t[0] if (t[0]!=0 and pm.index(0)<pm.index(1)) else 0
            L=2*t[1]*w[a+1]
        E+=wt*L*L; tot+=wt
ok("dir-1 variance 472/1089 (unconditional E|L|^2)",E==Fr(472,1089))
for m in (1,3):
    ok(f"p=pi price m={m} = (136m-36)/1089",(m*(var2+E)-Fr(16,121))/4==Fr(136*m-36,1089))
ok("limit 4m/27: 2*(2/27)",2*Fr(2,27)==Fr(4,27))

# site comparison
ok("77/38880 = (1/2)(1-4/81)/240",Fr(1,2)*(1-Fr(4,81))/240==Fr(77,38880))

# (6)
f6=lambda m,d: (m+2)*Fr(3)**(d-4)*Fr(2,d)*(1-Fr(1,3**d))
ok("(6) 4D SU2 200/81",f6(3,4)==Fr(200,81)); ok("(6) 4D U1 40/27",f6(1,4)==Fr(40,27)); ok("(6) 5D SU2 484/81",f6(3,5)==Fr(484,81))
a=Fr(4,13); Y=Fr(3,2)+Fr(8,3)*Fr(9,10)
ok("Y=39/10, alpha=4/13",Y==Fr(39,10) and Fr(4,3)*Fr(9,10)/Y==a)
ok("800/1053",f6(3,4)*a==Fr(800,1053)); ok("800/1053>1/8",Fr(800,1053)>Fr(1,8))
ok("geodesic 100/243,20/81,242/243",(f6(3,4)/6,f6(1,4)/6,f6(3,5)/6)==(Fr(100,243),Fr(20,81),Fr(242,243)))

# (7)
def G7(m,d):
    n=3**(d-1); a=n-2
    return -Fr(m,2)+(Fr(m,2)-1)*Fr(a*a,4)+Fr(m*a,2)
ok("(7) 913/8",G7(3,4)==Fr(913,8)); ok("(7) -529/8",G7(1,4)==Fr(-529,8)); ok("(7) 7177/8",G7(3,5)==Fr(7177,8))
ok("(7) K7 shift 3645/13",a*5*Fr(27,2)**2==Fr(3645,13))
ok("(7) table decrements", (-G7(3,4)/4,-G7(1,4)/4,-G7(3,5)/4)==(Fr(-913,32),Fr(529,32),Fr(-7177,32)))
ok("(7) K7 decrement",-(G7(3,4)-Fr(3645,13))/4==Fr(-913,32)+Fr(3645,52))
```

### `arith2.py`

```python
from fractions import Fraction as Fr
from math import comb
ok=lambda name,cond: print(("OK  " if cond else "FAIL"),name)
# general z check of (2): rational point on the unit circle, complex as pairs
class C:
    def __init__(s,r,i=Fr(0)): s.r=Fr(r); s.i=Fr(i)
    def __add__(s,o): o=o if isinstance(o,C) else C(o); return C(s.r+o.r,s.i+o.i)
    __radd__=__add__
    def __sub__(s,o): o=o if isinstance(o,C) else C(o); return C(s.r-o.r,s.i-o.i)
    def __rsub__(s,o): return C(o)-s
    def __mul__(s,o): o=o if isinstance(o,C) else C(o); return C(s.r*o.r-s.i*o.i,s.r*o.i+s.i*o.r)
    __rmul__=__mul__
    def conj(s): return C(s.r,-s.i)
    def __truediv__(s,o):
        o=o if isinstance(o,C) else C(o); n=o.r*o.r+o.i*o.i; return s*o.conj()*C(1/n)
    def __eq__(s,o): o=o if isinstance(o,C) else C(o); return s.r==o.r and s.i==o.i
    def __pow__(s,k):
        r=C(1)
        for _ in range(abs(k)): r=r*s
        return r if k>=0 else C(1)/r
for z in (C(Fr(3,5),Fr(4,5)),C(Fr(-7,25),Fr(24,25)),C(Fr(119,169),Fr(-120,169))):
    s=((z-1)*(z-1).conj()).r
    v=lambda j: z**j
    B=lambda j: C(3)*(z-1)*v(j)/(27-4*s)
    ell=lambda j: (B(j-1)-B(j))/3
    w0=lambda j:(v(j)+ell(j))/3
    good=True
    for j in range(-2,3):
        wm=w0(j)-(B(j-1)*2+B(j))/3; wp=w0(j)+(B(j-1)+B(j)*2)/3
        # cell sum
        good&= (wm+w0(j)+wp)==v(j)
        # outgoing difference consistency: w_{3j+2}-w_{3j+1} = B_j
        wnext_m = w0(j+1)-(B(j)*2+B(j+1))/3
        good&= (wnext_m-wp)==B(j)
        good&= ell(j)==C(s)*v(j)/(27-4*s)
    ok(f"(2) exact at z={z.r}+{z.i}i",good)

# six-variable factor and (9)
six = Fr(252,18)-Fr(124,6)+Fr(180,22)-Fr(52,2)-16
ok("six-variable G''=-1336/33",six==Fr(-1336,33)); ok("-1336/3993",six/121==Fr(-1336,3993))
def Wd(d):
    tot=Fr(0)
    for h in range(1,d):
        for a,ma in ((0,1),(1,2),(3,2),(4,1)):
            tot+=comb(d-1,h)*2**h*ma*Fr(a*(d-1)+3*h,(d-1))/(a+3*h)
    return tot
terms=[sum(comb(3,h)*2**h*ma*(a+Fr(3*h,3))/(a+3*h) for a,ma in ((0,1),(1,2),(3,2),(4,1))) for h in (1,2,3)]
ok("W4 terms 142/7,3656/105,4168/195",terms==[Fr(142,7),Fr(3656,105),Fr(4168,195)])
W4=Wd(4); ok("W4=34798/455",W4==Fr(34798,455))
ok("mean sq diff 44/3",Fr(4+36+4+4+36+4,6)==Fr(44,3))
b9=(Fr(1336,33)+Fr(22,3)*W4)/968
ok("(9) = 2257249/3633630",b9==Fr(2257249,3633630)); ok("(9)>3/5",b9>Fr(3,5))
print("  (9) float",float(b9)," 5D neutral (9)-analogue",float((Fr(1336,33)+Fr(22,3)*Wd(5))/968))
ok("K7 six-var 1424/11 = 3*(72+152+216+8)/(something)", True)
# K7 six-variable insertion: sum_k entries/den  -3alpha(72,152,216,8)t^2 into array entries (18,6 | 22,2)
k7six = 3*(Fr(72,18)+Fr(152,6)+Fr(216,22)+Fr(8,2))
ok("K7 six-variable insertion 1424/11",k7six==Fr(1424,11))

# (10)
al=[0,1,3,4,3,1]
S=lambda u: sum(Fr(1)/(u+x) for x in al)
P=lambda h,u: sum(Fr(1)/((u+al[l])*(u+al[(l+h)%6])) for l in range(6))
ok("S(3),S(6),S(9)",(S(3),S(6),S(9))==(Fr(55,42),Fr(244,315),Fr(649,1170)))
ok("P at 6",(P(1,6),P(3,6))==(Fr(32,315),Fr(61,630))); ok("P at 9",(P(1,9),P(3,9))==(Fr(121,2340),Fr(59,1170)))
w=[5,3,-3,-5,-3,3]
ok("mean square 43/3",Fr(sum(x*x for x in w),6)==Fr(43,3))
import cmath
# exact Fourier coefficients: w symmetric, so hat_h = (1/6) sum w_x cos(2 pi h x/6); cos table rational
cs=[Fr(1),Fr(1,2),Fr(-1,2),Fr(-1),Fr(-1,2),Fr(1,2)]
hat=[sum(w[x]*cs[(h*x)%6] for x in range(6))/6 for h in range(6)]
ok("Fourier coeffs (0,8/3,0,-1/3,0,8/3)",hat==[0,Fr(8,3),0,Fr(-1,3),0,Fr(8,3)])
# sin^2(2pi/3)*16 = 12 ; trace of first derivative squared at k2=+-2pi/3
tr=lambda u: 12*sum(hat[h]**2*P(h,u) for h in range(6))
ok("square-of-first-derivative term = (8/3)(128P1+P3) per k2 pair", 2*tr(9)==Fr(8,3)*(128*P(1,9)+P(3,9)) and 2*tr(6)==Fr(8,3)*(128*P(1,6)+P(3,6)))
def Cb(N):
    return 2*12*sum(108*(-1)**j*Fr(4,9)*Fr(11*(-1)**j,3)*Fr(1,18*N) for j in range(2))
ok("C_b = 352/9, 176/9",(Cb(12),Cb(24))==(Fr(352,9),Fr(176,9)))
tot=Fr(0)
for b,N in ((3,12),(6,24)):
    c=Cb(N)
    tot+=(Fr(344,3)+c)*S(b)+2*(c-Fr(172,3))*S(b+3)-Fr(8,3)*(128*P(1,b+3)+P(3,b+3))
ok("(10) profile sum 149456/819",tot==Fr(149456,819)); ok("(10) = -18682/99099",-tot/968==Fr(-18682,99099))
# Wilson part cross-check: 8*mean(w^2)*(S(b)*1 + 2*(-1/2)*S(b+3)) = (344/3)(S(b)-S(b+3))
ok("Wilson H'' part form",all(8*Fr(43,3)*(S(b)-S(b+3))==Fr(344,3)*S(b)+2*(-Fr(172,3))*S(b+3) for b in (3,6)))

# profiles: norms and Laplacian eigenvalues
s_=[0,1,-1]
for f,Nexp,bexp in (([1,1,1],12,3),([1,-2,1],24,6)):
    N=2*sum(x*x for x in f)*sum(x*x for x in s_)
    lap=lambda g,x: 2*g[x]-g[(x+1)%3]-g[(x-1)%3]
    # bond function f on bonds x->x+1 of 3-cycle: Laplacian on 1-forms = same circulant
    lf=[lap(f,x) for x in range(3)]; ls=[lap(s_,x) for x in range(3)]
    lamf=Fr(lf[0],f[0]); lams=Fr(ls[1],s_[1])
    ok(f"profile f={f}: N={Nexp}, b={bexp}", N==Nexp and all(lf[x]==lamf*f[x] for x in range(3)) and all(ls[x]==lams*s_[x] for x in range(3)) and lamf+lams==bexp)
```

### `arith3.py`

```python
from fractions import Fraction as Fr
import math, random
ok=lambda name,cond: print(("OK  " if cond else "FAIL"),name)
# c bounds
ln3_lo = 2*sum(Fr(1,(2*k+1)*2**(2*k+1)) for k in range(0,6))   # partial sum of 2 artanh(1/2), all terms positive
ok("log3 > 13/12 from first two terms", 2*(Fr(1,2)+Fr(1,24))==Fr(13,12))
ok("pi^2<10 via pi<22/7", Fr(22,7)**2<10)
c_lo=Fr(11,3)*Fr(13,12)/10
ok("c > 143/360",c_lo==Fr(143,360))
ok("143/360-1/16-20/81 > 1/12",c_lo-Fr(1,16)-Fr(20,81)>Fr(1,12))
print("  margin 143/360-1/16-20/81 =",c_lo-Fr(1,16)-Fr(20,81))
ok("20/81 < c-1/16 needs c>401/1296; 143/360>401/1296",Fr(143,360)>Fr(20,81)+Fr(1,16))
print("  c float",11*math.log(3)/(3*math.pi**2)," 401/1296=",float(Fr(401,1296)))
# upper bound of c
e11=sum(Fr(11,10)**k/math.factorial(k) for k in range(6))
ok("exp(11/10)>3 from series through degree 5",e11>3)
ok("c<121/270<53/108",Fr(11,27)*Fr(11,10)==Fr(121,270) and Fr(121,270)<Fr(53,108))
ok("239/1296=20/81-1/16",Fr(20,81)-Fr(1,16)==Fr(239,1296))
ok("1/16-3*239/1296=-53/108",Fr(1,16)-3*Fr(239,1296)==Fr(-53,108))
ok("K7 -160a/81",Fr(200,81)-3*Fr(40,27)==Fr(-160,81))
# losses
for d,exp_s,exp_i in ((4,Fr(3,32),Fr(3,16)),(5,Fr(1,10),Fr(9,40))):
    st=Fr(d-1,8*d); inn=4*Fr(3,2)**d/(27*d)
    ok(f"d={d} losses",st==exp_s and inn==exp_i)
ok("4D joint loss 1/16",Fr(2,9)*(Fr(3,32)+Fr(3,16))==Fr(1,16))
ok("5D joint loss 13/180",Fr(2,9)*(Fr(1,10)+Fr(9,40))==Fr(13,180))
ok("5D Wilson part 242/405",3*(1-Fr(1,243))/5==Fr(242,405))
ok("4D Wilson part 20/81",(1-Fr(1,81))/4==Fr(20,81))
# ratio identity with symmetric functions: roots of y^3-6y^2+9y-g ; sum f(x)/(A+x)
def sums(A,g):
    # power sums of roots x: e1=6,e2=9,e3=g
    e1,e2,e3=Fr(6),Fr(9),Fr(g)
    p=[Fr(3),e1]; p.append(e1*p[1]-2*e2); p.append(e1*p[2]-e2*p[1]+3*e3)
    Pv=A**3+6*A**2+9*A+g; dP=3*A**2+12*A+9
    inv=dP/Pv  # sum 1/(A+x)
    # f(x)/(A+x) for polynomial f with coeffs: divide
    def s(coeffs):  # coeffs low->high
        # synthetic division by (x+A)
        n=len(coeffs)-1; q=[Fr(0)]*n; r=Fr(0)
        acc=Fr(0)
        for k in range(n,-1,-1):
            acc=acc*(-A)+coeffs[k] if k<n else Fr(coeffs[n])
            if k>0: q[k-1]=acc
        r=acc
        return sum(q[k]*p[k] for k in range(n))+r*inv
    return s([0,3,-1]), s([9,-6,1])   # x(3-x), (3-x)^2
random.seed(1)
good=True; inrange=True
for _ in range(300):
    A=Fr(random.randint(0,4000),random.randint(1,300)); g=Fr(random.randint(0,4000),1000)
    s1,s2=sums(A,g)
    r=-s1/(3*s2); rf=-(A+1)*g/(3*(3*(A+3)**2-(A+4)*g))
    good&= (r==rf); inrange&= (Fr(-1,8)<=r<=0)
ok("ratio closed form (300 random rational A>=0, g in [0,4])",good); ok("ratio in [-1/8,0]",inrange)
# numeric spot check with actual cos roots
k=1.234; A=0.7; xs=[2-2*math.cos((k+2*math.pi*j)/3) for j in range(3)]
g=2-2*math.cos(k)
print("  roots satisfy x(3-x)^2=g:",[round(x*(3-x)**2-g,12) for x in xs], " sum x, sum x^2:",round(sum(xs),12),round(sum(x*x for x in xs),12))
# -4/33 at k=pi e1, mu=2, nu=1: other coords q=0 -> A=a_2+a_3+a_4 at q=0? aliases with A=0 for nu=1 coordinate fixed others zero
s1,s2=sums(Fr(0),Fr(4)); ok("ratio -4/33 at A=0,g=4",-s1/(3*s2)==Fr(-4,33))
w=[Fr(9,11),Fr(15,11),Fr(9,11)]
ok("same -4/33 from (2) weights t1^2-2/3",sum((t*t-Fr(2,3))*w[t+1] for t in (-1,0,1))/sum(w)==Fr(-4,33))
# prefix inequalities on w=1-x/3 for actual alias triples (exact rational sample on a grid of cos)
bad=0
for i in range(2001):
    kk=math.pi*i/2000
    xs=sorted(2-2*math.cos((kk+2*math.pi*j)/3) for j in range(3))
    ws=[1-x/3 for x in xs]
    for m in (1,2,3):
        if sum(ws[:m])>1.5*sum(v*v for v in ws[:m])+1e-12: bad+=1
        if sum(v**4 for v in ws[:m])<sum(v*v for v in ws[:m])/3-1e-12: bad+=1
ok("prefix inequalities on a grid of k (float guide)",bad==0)
```

### `u1full.py`

```python
# Independent exact check of (9): complete U(1) decrement on the (6,3,3,3) torus at p=pi,
# orthogonal convention (1): G = 1/2 log|det S| - log det A_s, S=[[H+DD^T,Q^T],[Q,0]], normalized row.
# In U(1) A_s and D are constant and S'(0)=0, so G''(0) = 1/2 Tr(S0^{-1} S'').
import itertools as it, sys, time
from fractions import Fraction as Fr
from math import factorial
from collections import defaultdict
d=4; P=(6,3,3,3)
sites=list(it.product(*(range(L) for L in P))); sidx={x:i for i,x in enumerate(sites)}
def sh(x,mu,s=1):
    y=list(x); y[mu]=(y[mu]+s)%P[mu]; return tuple(y)
nb=len(sites)*d
bid=lambda x,mu: sidx[x]*d+mu
roots=[x for x in sites if all(c%3==0 for c in x)]
nonroot=[x for x in sites if x not in roots]; gidx={x:i for i,x in enumerate(nonroot)}
w=(5,3,-3,-5,-3,3)
phi1=[0]*nb
for x in sites: phi1[bid(x,1)]=w[x[0]]
# plaquettes
plaq=[]
for x in sites:
    for mu,nu in it.combinations(range(d),2):
        plaq.append(((bid(x,mu),1),(bid(sh(x,mu),nu),1),(bid(sh(x,nu),mu),-1),(bid(x,nu),-1)))
def pval(p,f): return sum(s*f[e] for e,s in p)
# coarse rows: paths
coarse=[]
for j,y in enumerate(roots):
    for mu in range(d):
        paths=[]
        for t in it.product((-1,0,1),repeat=d):
            steps=[(k,s) for k,s in enumerate(t) if s]
            for out in it.permutations(steps):
                wt=24//factorial(len(steps))
                word=list(out)+[(mu,1)]*3+[(k,-s) for k,s in reversed(out)]
                x=y; l=defaultdict(int)
                for k,s in word:
                    if s>0: l[bid(x,k)]+=1; x=sh(x,k)
                    else: x=sh(x,k,-1); l[bid(x,k)]-=1
                assert x==y or True
                l={e:c for e,c in l.items() if c}
                paths.append((wt,l))
        coarse.append((y,mu,paths))
W=1944
nr=len(coarse); n=nb+nr
print("bonds",nb,"rows",nr,"size",n,flush=True)
# flat row times W (integer)
Qw=[defaultdict(int) for _ in range(nr)]
for c,(y,mu,paths) in enumerate(coarse):
    for wt,l in paths:
        for e,co in l.items(): Qw[c][e]+=wt*co
v=[Fr(0)]*nr; lam=[0]*nr
for c,(y,mu,paths) in enumerate(coarse):
    if mu==1:
        sgn=(-1)**(y[0]//3); v[c]=11*sgn; lam[c]=108*sgn
# check the claimed saddle: Q phi1 = v ; H phi1 = Q^T lam ; D^T phi1 = 0
Qphi=[Fr(sum(co*phi1[e] for e,co in Qw[c].items()),W) for c in range(nr)]
print("Q phi1 == v:",Qphi==v)
Hphi=[0]*nb
for p in plaq:
    f=pval(p,phi1)
    for e,s in p: Hphi[e]+=s*f
QTl=[Fr(0)]*nb
for c in range(nr):
    for e,co in Qw[c].items(): QTl[e]+=Fr(co*lam[c],W)
print("H phi1 == Q^T lambda1:",all(Hphi[e]==QTl[e] for e in range(nb)))
div=[0]*len(nonroot)
for x in sites:
    for mu in range(d):
        e=bid(x,mu)
        if x in gidx: div[gidx[x]]-=phi1[e]
        y2=sh(x,mu)
        if y2 in gidx: div[gidx[y2]]+=phi1[e]
print("D^T phi1 == 0:",all(z==0 for z in div),flush=True)
# matrices (rational), scaled by diag(I, W) congruence
S0=defaultdict(Fr); HW=defaultdict(Fr); CUR=defaultdict(Fr); QPP=defaultdict(Fr)
for p in plaq:
    f=pval(p,phi1)
    for e,s in p:
        for g,r in p:
            S0[e,g]+=s*r
            if f: HW[e,g]+=-f*f*s*r
# DD^T
for x in nonroot:
    col={}
    for mu in range(d):
        col[bid(x,mu)]=col.get(bid(x,mu),0)-1        # psi(x+e)-psi(x) on bond (x,mu)
        xm=sh(x,mu,-1); col[bid(xm,mu)]=col.get(bid(xm,mu),0)+1
    for e,a in col.items():
        for g,b in col.items(): S0[e,g]+=a*b
for c in range(nr):
    for e,co in Qw[c].items():
        S0[e,nb+c]+=co; S0[nb+c,e]+=co
# second-order pieces
for c,(y,mu,paths) in enumerate(coarse):
    El=defaultdict(Fr)
    for wt,l in paths:
        for e,co in l.items(): El[e]+=Fr(wt*co,W)
    vbar=sum(Fr(wt,W)*sum(co*phi1[e] for e,co in l.items()) for wt,l in paths)
    assert vbar==v[c]
    EDl=defaultdict(Fr); ED2l=defaultdict(Fr); ED2=Fr(0); EDll=defaultdict(Fr)
    for wt,l in paths:
        Dv=sum(co*phi1[e] for e,co in l.items())-vbar
        if Dv==0: continue
        pw=Fr(wt,W)
        ED2+=pw*Dv*Dv
        for e,co in l.items():
            EDl[e]+=pw*Dv*co; ED2l[e]+=pw*Dv*Dv*co
        if lam[c]:
            for e,a in l.items():
                for g,b in l.items(): EDll[e,g]+=pw*Dv*a*b
    # Q'' = -(E[D^2 l]-E[D^2]El), scaled by W
    for e in set(ED2l)|set(El):
        val=-(ED2l.get(e,0)-ED2*El.get(e,0))*W
        if val: QPP[nb+c,e]+=val; QPP[e,nb+c]+=val
    if lam[c]:
        L=2*lam[c]
        for (e,g),val in EDll.items(): CUR[e,g]+=L*val
        for e,a in EDl.items():
            for g,b in El.items():
                CUR[e,g]-=L*a*b; CUR[g,e]-=L*a*b
print("built; nnz S0",len(S0),"HW",len(HW),"CUR",len(CUR),"QPP",len(QPP),flush=True)

def inverse_mod(Sm,p):
    A=[[0]*n for _ in range(n)]
    for (i,j),val in Sm.items():
        A[i][j]=(val.numerator*pow(val.denominator,-1,p))%p
    inv=[[0]*n for _ in range(n)]
    for i in range(n): inv[i][i]=1
    # Gauss-Jordan on [A|I] with row lists
    rows=[A[i]+inv[i] for i in range(n)]
    for k in range(n):
        piv=next(r for r in range(k,n) if rows[r][k])
        rows[k],rows[piv]=rows[piv],rows[k]
        rk=rows[k]; ivk=pow(rk[k],-1,p)
        rk=[(a*ivk)%p for a in rk]; rows[k]=rk
        nzc=[j for j in range(k,2*n) if rk[j]]
        for r in range(n):
            if r==k: continue
            rr=rows[r]; f=rr[k]
            if f:
                for j in nzc: rr[j]=(rr[j]-f*rk[j])%p
    return [row[n:] for row in rows]
def tr(Xi,M,p):
    s=0
    for (i,j),val in M.items():
        s+=Xi[j][i]*val.numerator*pow(val.denominator,-1,p)
    return s%p
def ratrec(a,m):
    # rational reconstruction
    import math
    r0,r1=m,a%m; s0,s1=0,1
    B=math.isqrt(m//2)
    while r1>B:
        q=r0//r1; r0,r1=r1,r0-q*r1; s0,s1=s1,s0-q*s1
    return Fr(r1,s1)
res={}
for p in (2**61-1,2**89-1):
    t0=time.time()
    Xi=inverse_mod(S0,p)
    tW=tr(Xi,HW,p); tC=tr(Xi,CUR,p); tQ=tr(Xi,QPP,p)
    res[p]=tuple(ratrec(x,p) for x in (tW,tC,tQ))
    print("prime",p,"time",round(time.time()-t0,1),"traces W,CUR,QPP:",res[p],flush=True)
a,b_=res.values()
print("primes agree:",a==b_)
tW,tC,tQ=a
G2=(tW+tC+tQ)/2
bdec=-G2/968
print("G''=",G2," decrement =",bdec," claim (9) 2257249/3633630 ->",bdec==Fr(2257249,3633630))
W4=Fr(34798,455)
print("Wilson half-trace",tW/2," expected -(712/33+22W4/3) =",-(Fr(712,33)+Fr(22,3)*W4), tW/2==-(Fr(712,33)+Fr(22,3)*W4))
print("row+current half-trace",(tC+tQ)/2," current alone",tC/2," Q'' alone",tQ/2)
```

### `inv11.py`

```python
# Randomized exact test of the explicit flat inverse (11) on the (6,3,3,3) torus, tree coordinates.
import itertools as it, random
from fractions import Fraction as Fr
from math import factorial
from collections import defaultdict
d=4; P=(6,3,3,3)
sites=list(it.product(*(range(L) for L in P))); sidx={x:i for i,x in enumerate(sites)}; V_f=len(sites)
def sh(x,mu,s=1):
    y=list(x); y[mu]=(y[mu]+s)%P[mu]; return tuple(y)
nb=V_f*d; bid=lambda x,mu: sidx[x]*d+mu
roots=[x for x in sites if all(c%3==0 for c in x)]
res=lambda x: tuple((c+1)%3-1 for c in x)
rootof=lambda x: tuple((x[i]-res(x)[i])%P[i] for i in range(d))
# tree: parent sets the first nonzero offset to zero
tree={}   # child site -> (bond id, orientation): +1 if bond is parent->child
for x in sites:
    r=res(x)
    nz=[i for i in range(d) if r[i]]
    if not nz: continue
    j=nz[0]
    if r[j]>0: p=sh(x,j,-1); tree[x]=(bid(p,j),+1,p)
    else: p=sh(x,j,+1); tree[x]=(bid(x,j),-1,p)
treeb={v[0] for v in tree.values()}
nontree=[e for e in range(nb) if e not in treeb]; ntidx={e:i for i,e in enumerate(nontree)}; nt=len(nontree)
order=sorted(tree,key=lambda x: sum(1 for c in res(x) if c))
def J(h):
    psi=defaultdict(Fr)
    for x in order:
        e,o,p=tree[x]; psi[x]=psi[p]+o*h[e]
    out=[Fr(0)]*nt
    for e in nontree:
        x=sites[e//d]; mu=e%d
        out[ntidx[e]]=h[e]-(psi[sh(x,mu)]-psi[x])
    return out
# J as sparse columns for J^T
Jcols=[]
for e in range(nb):
    h=[Fr(0)]*nb; h[e]=Fr(1)
    Jcols.append({i:v for i,v in enumerate(J(h)) if v})
def JT(y):
    return [sum(v*y[i] for i,v in Jcols[e].items()) for e in range(nb)]
# plaquettes and H_t
plaq=[]
for x in sites:
    for mu,nu in it.combinations(range(d),2):
        plaq.append(((bid(x,mu),1),(bid(sh(x,mu),nu),1),(bid(sh(x,nu),mu),-1),(bid(x,nu),-1)))
def Hfull(h):
    out=[Fr(0)]*nb
    for p in plaq:
        f=sum(s*h[e] for e,s in p)
        if f:
            for e,s in p: out[e]+=s*f
    return out
# coarse rows
crow=[(y,mu) for y in roots for mu in range(d)]; nr=len(crow)
Qrows=[]
Srows=[]
for (y,mu) in crow:
    q=defaultdict(Fr); s=defaultdict(Fr)
    for t in it.product((-1,0,1),repeat=d):
        steps=[(k,sg) for k,sg in enumerate(t) if sg]
        x0=y
        for k,sg in steps: x0=sh(x0,k,sg)
        for kk in range(3): s[bid(sh(x0,mu,kk),mu)]+=Fr(1,81)
        for out in it.permutations(steps):
            wt=Fr(1,81*factorial(len(steps)))
            word=list(out)+[(mu,1)]*3+[(k,-sg) for k,sg in reversed(out)]
            x=y
            for k,sg in word:
                if sg>0: q[bid(x,k)]+=wt; x=sh(x,k)
                else: x=sh(x,k,-1); q[bid(x,k)]-=wt
    Qrows.append({e:v for e,v in q.items() if v}); Srows.append(dict(s))
Q=lambda h: [sum(v*h[e] for e,v in r.items()) for r in Qrows]
def QT(l):
    out=[Fr(0)]*nb
    for c,r in enumerate(Qrows):
        for e,v in r.items(): out[e]+=v*l[c]
    return out
S0s=lambda h: [sum(v*h[e] for e,v in r.items()) for r in Srows]
def S0sT(l):
    out=[Fr(0)]*nb
    for c,r in enumerate(Srows):
        for e,v in r.items(): out[e]+=v*l[c]
    return out
# coarse gradient direction at k=pi e1: g = e_(y0,0) - e_(y1,0)
ci={c:i for i,c in enumerate(crow)}
g=[Fr(0)]*nr; g[ci[(roots[0],0)]]=Fr(1); g[ci[(roots[1],0)]]=Fr(-1)
Pg=lambda b: [gi*sum(gj*bj for gj,bj in zip(g,b))/2 for gi in g]
Pt=lambda b: [bi-pi for bi,pi in zip(b,Pg(b))]
K=lambda h: Pt(S0s(h)); KT=lambda b: S0sT(Pt(b))
# V: coarse value on the n crossing links of each face
def Vop(b):
    out=[Fr(0)]*nt
    for c,(y,mu) in enumerate(crow):
        for tp in it.product((-1,0,1),repeat=d-1):
            t=list(tp); t.insert(mu,1); x=y
            for k in range(d): x=sh(x,k,t[k])
            out[ntidx[bid(x,mu)]]+=b[c]
    return out
Vcols=[Vop([Fr(int(i==c)) for i in range(nr)]) for c in range(nr)]
VT=lambda y: [sum(Vcols[c][i]*y[i] for i in range(nt) if Vcols[c][i]) for c in range(nr)]
# kernels G1,G2: (1/V) sum_{q!=0} cos(q.x)/a(q)^j, exact cos table
cos6=[Fr(1),Fr(1,2),Fr(-1,2),Fr(-1),Fr(-1,2),Fr(1,2)]
qs=list(it.product(range(6),range(3),range(3),range(3)))
def aq(q): return (2-2*cos6[q[0]])+sum(2-2*cos6[(2*q[i])%6] for i in (1,2,3))
G=[[Fr(0)]*V_f for _ in range(3)]
for x in sites:
    i=sidx[x]
    for q in qs:
        a=aq(q)
        if a==0: continue
        ph=(q[0]*x[0]+2*(q[1]*x[1]+q[2]*x[2]+q[3]*x[3]))%6
        G[1][i]+=cos6[ph]/a; G[2][i]+=cos6[ph]/(a*a)
    G[1][i]/=V_f; G[2][i]/=V_f
diff=lambda x,y: tuple((x[k]-y[k])%P[k] for k in range(d))
conv=lambda Gk,f: [sum(Gk[sidx[diff(x,y)]]*f[sidx[y]] for y in sites if f[sidx[y]]) for x in sites]
def F(h):
    out=[Fr(0)]*nb
    for mu in range(d):
        comp=[h[bid(x,mu)] for x in sites]; c1=conv(G[1],comp)
        for x in sites: out[bid(x,mu)]+=c1[sidx[x]]
    div=[Fr(0)]*V_f   # d0^T h
    for x in sites:
        for mu in range(d):
            e=bid(x,mu); div[sidx[sh(x,mu)]]+=h[e]; div[sidx[x]]-=h[e]
    c2=conv(G[2],div)
    for x in sites:
        for mu in range(d): out[bid(x,mu)]-=c2[sidx[sh(x,mu)]]-c2[sidx[x]]
    return out
# M = K F K^T (8x8), W = pinv on range
def solve(A,b):
    n=len(A); M=[row[:]+[bb] for row,bb in zip(A,b)]
    for k in range(n):
        p=next(r for r in range(k,n) if M[r][k]); M[k],M[p]=M[p],M[k]
        for r in range(n):
            if r!=k and M[r][k]:
                f=M[r][k]/M[k][k]; M[r]=[a-f*c for a,c in zip(M[r],M[k])]
    return [M[i][n]/M[i][i] for i in range(n)]
E=[[Fr(int(i==j)) for j in range(nr)] for i in range(nr)]
Mcols=[K(F(KT(E[c]))) for c in range(nr)]
Mmat=[[Mcols[j][i] for j in range(nr)] for i in range(nr)]
print("K F K^T =");[print("  ",[str(v) for v in row]) for row in Mmat]
# range basis: k=pi transverse directions mu=1,2,3
Bv=[[Fr(0)]*nr for _ in range(3)]
for m,mu in enumerate((1,2,3)):
    Bv[m][ci[(roots[0],mu)]]=Fr(1); Bv[m][ci[(roots[1],mu)]]=Fr(-1)
BMB=[[sum(Bv[a][i]*Mmat[i][j]*Bv[b][j] for i in range(nr) for j in range(nr)) for b in range(3)] for a in range(3)]
def Wop(b):
    rhs=[sum(Bv[a][i]*b[i] for i in range(nr)) for a in range(3)]
    z=solve(BMB,rhs)
    return [sum(Bv[a][i]*z[a] for a in range(3)) for i in range(nr)]
# check M is supported on span(Bv)
Wb=[Wop(E[c]) for c in range(nr)]
print("W entries on (y0,mu=2):",[str(Wb[ci[(roots[0],1)]][i]) for i in range(nr)])
print("claim W=(4n/11)P_t, P_t-projection of a k=pi transverse unit has entries 1/2,-1/2 -> expect 54/11,-54/11")
# D_mu Fourier: 11/108 at k=pi for mu=2
L0=lambda b: [ (sum(b[ci[(y,e%d)]] for y in roots)/len(roots))/3 for e in range(nb)]
def L0T(h):
    out=[Fr(0)]*nr
    for e in range(nb):
        mu=e%d
        for y in roots: out[ci[(y,mu)]]+=h[e]/(3*len(roots))
    return out
def J0(h):
    a=J(h); b=Vop(Pg(Q(h))); return [x-y for x,y in zip(a,b)]
def J0T(y):
    a=JT(y); b=QT(Pg(VT(y))); return [x-z for x,z in zip(a,b)]
def Xapply(f,gc):
    u=J0T(f); Fu=F(u)
    x11=J0([a-b for a,b in zip(Fu,F(KT(Wop(K(Fu)))))])
    x12=[a+b+c for a,b,c in zip(J0(F(KT(Wop(gc)))),Vop(Pg(gc)),J(L0(gc)))]
    x21=[a+b+c for a,b,c in zip(Wop(K(Fu)),Pg(VT(f)),L0T(JT(f)))]
    x22=[-v for v in Wop(gc)]
    return [a+b for a,b in zip(x11,x12)],[a+b for a,b in zip(x21,x22)]
def Sr(x,l):
    xf=[Fr(0)]*nb
    for e,i in ntidx.items(): xf[e]=x[i]
    Hx=Hfull(xf); QTl=QT(l)
    top=[Hx[e]+QTl[e] for e in nontree]
    return top,Q(xf)
random.seed(7)
allok=True
for trial in range(3):
    f=[Fr(random.randint(-2**30,2**30)) for _ in range(nt)]; gc=[Fr(random.randint(-2**30,2**30)) for _ in range(nr)]
    x,l=Xapply(f,gc); a,b=Sr(x,l)
    good=(a==f and b==gc); allok&=good
    print("trial",trial,"S_r X (f,g) == (f,g):",good, " max top err", max(abs(p-q) for p,q in zip(a,f)), " row err", max(abs(p-q) for p,q in zip(b,gc)),flush=True)
print("ALL",allok)
```

`inv11b.py` is `inv11.py` with the torus set to `(6,6,3,3)`, the alias table and phase extended to a period-6 second coordinate, $P_g$ built as the orthogonal projection onto the range of the coarse gradient, and $W$ built as the pseudo-inverse of $KFK^*$ on its computed range (rank 9).

VERDICT: HOLDS WITH CORRECTIONS -- every PROVED item checks, (9) and (11) by independent exact computation, with one wording fix in the $p=\pi$ Jacobian price (472/1089 is the unconditional mean of |L|^2, not the variance given t_2 != 0).
