# Check of gap-weak-tool-astra62.md (line by line)

Checker: Claude Opus 5.5 (one reading, one derivation path per item).
Source checked: library/gap-weak-tool-astra62.md (author gpt-6.2-astra).

## Plan

1. Read the source in full.
2. For each item labelled PROVED or "PROVED conditional arithmetic", redo the
   step. Redo finite exact computations with exact rationals (python3 -I,
   fractions). Record each script inline.
3. Give each item a verdict: HOLDS, HOLDS WITH CORRECTION, FAILS, or
   NOT CHECKABLE AS WRITTEN.
4. Check the U(1), 5D SU(2) and K7 readings against the main claims.
5. Check the "both band endpoints moved by zero" statement and the strong
   endpoint citation.
6. End with one VERDICT line.

## Findings

Note on the checkout. The brief names branch `claude/ym4d-hard-route`. The
clone was on branch `lead-wmix` when I read the file. I checked the file as it
stands there (270 lines). I wrote only this file.

### 0. Exact block map and flat differential (source L27-29)

**Verdict: HOLDS.** Unit-quaternion left and right multiplication are linear
isometries. A gauge change multiplies every path transport from $y$ to
$y+3e_\mu$ by $g_y$ on the left and $g_{y+3e_\mu}^{-1}$ on the right. The
weighted sum, its norm, the zero set and the straight fallback are therefore
equivariant. At the identity the derivative of $q\mapsto q/|q|$ is the
identity on imaginary directions, so the flat differential is the weighted
path sum. The path count is at most $3^d$ offsets times at most $d!$ orders.
Mass preservation under a pushforward is a tautology. The twist and seam
remarks are ARGUED, not PROVED; they are not used below.

### 0b. Gauge measure convention (source L86)

**Verdict: HOLDS** (linear level, at a regular point). With $D=D_B|_F$, the map
$w\mapsto Dw$ has volume factor $\det(D^*D)^{1/2}=(\det A_B)^{1/2}$. In
orthonormal orbit coordinates $\xi=A_B^{1/2}w$ the gauge condition has
derivative $J A_B^{-1/2}$, which is $A_B^{1/2}$ at $V=1$. So the delta function
gives $(\det A_B)^{-1/2}$, and with the factor $\det A_B$ the orbit leaves
$(\det A_B)^{1/2}$. The magnetic coefficient $G/2$ in that convention follows.

### 1. Root-fixed site determinant and escape to a root (source L77-111)

**Verdict: HOLDS.**

- $A_B=(D_B|_F)^*(D_B|_F)=2d(I-P_B)$: each site of $F$ lies on $2d$ bonds;
  neighbours on $R$ or outside drop out. Checked.
- Transition law of $k$ (number of nonzero coordinates mod $b$): to $k+1$ with
  probability $(d-k)/d$; to $k-1$ with probability $k/((b-1)d)$; stay with
  probability $k(b-2)/((b-1)d)$. Then $h_k-(Ph)_k=1$ is, after multiplying by
  $d(b-1)$, exactly $k\Delta_k-(b-1)(d-k)\Delta_{k+1}=d(b-1)$. I derived this
  myself and it matches L102. $k=d$ gives $\Delta_d=b-1$.
- All four table rows recomputed exactly (script S1). All $\Delta_k>0$, so
  $h$ increases, $1\le h/h_1$ off $R$ and $h\le H$. Then $Ph=h-1\le\rho h$,
  $P^n\mathbf 1\le C\rho^n$. I also checked $Ph=h-1$ exactly at every nonroot
  site of a torus (period 4 for $b=2$, 6 for $b=3,d=4$, 3 for $b=3,d=5$):
  zero failures.
- Operator step: each block of $P_B^n$ is a sum over scalar paths of products
  of orthogonal matrices, so its norm is at most the scalar entry of $P^n$.
  $P$ is symmetric, so the Schur test gives $\|P_B^n\|\le C\rho^n$. Then
  $\|P_B\|^n=\|P_B^n\|$ (self-adjoint) gives $\|P_B\|\le\rho$ and (1).
- Constants used later: $C=49/40<5/4$ ($b=3$), $C=64/45<3/2$ ($b=2$).
  $(1-\sqrt\rho)^{-1}<2H$ strictly, because $1-\sqrt{1-x}>x/2$ for $0<x<1$.
  So $<196$ and $<128/3<48$. Note: $2H=196$ exactly for $b=3$; the strict
  inequality needs the strict form of $1-\sqrt{1-x}>x/2$, which holds.

Script S1 (python3 -I):

```python
from fractions import Fraction as F
from itertools import product
def table(b,d):
    D=[None]*(d+2); D[d]=F(b-1)
    for k in range(d-1,0,-1):   # k D_k - (b-1)(d-k) D_{k+1} = d(b-1)
        D[k]=(d*(b-1)+(b-1)*(d-k)*D[k+1])/k
    h=[F(0)]
    for k in range(1,d+1): h.append(h[-1]+D[k])
    return D[1:d+1],h
claimed={(2,4):[15,F(11,3),F(5,3),1],(3,4):[80,12,4,2],
         (2,5):[31,F(13,2),F(8,3),F(3,2),1],(3,5):[242,29,8,F(7,2),2]}
for (b,d),cl in claimed.items():
    D,h=table(b,d); H=h[d]
    assert D==[F(x) for x in cl] and all(x>0 for x in D)
    L = 2*b if (b,d)!=(3,5) else 3
    kk=lambda x: sum(1 for c in x if c%b)
    bad=0
    for x in product(range(L),repeat=d):
        k=kk(x)
        if k==0: continue
        s=F(0)
        for mu in range(d):
            for sg in (1,-1):
                y=list(x); y[mu]=(y[mu]+sg)%L; s+=h[kk(y)]
        if s/(2*d)!=h[k]-1: bad+=1
    print(b,d,'H',H,'C',H/h[1],'failures',bad)
```

Output: `2 4 H 64/3 C 64/45 failures 0`; `3 4 H 98 C 49/40 failures 0`;
`2 5 H 128/3 C 128/93 failures 0`; `3 5 H 569/2 C 569/484 failures 0`.

### 2. Magnetic response, its tail, and the four-vertex square (source L113-156)

**Verdict: HOLDS.**

- Expansion: $-\log\det A_B=\text{const}+\sum_n \operatorname{Tr}P_B^n/n$, and
  $\operatorname{Tr}P_B^n$ sums closed surviving walks with weight
  $(2d)^{-n}$. On $B_2(x)=\exp(sx_1T)$ all transports commute, the holonomy is
  $\exp(sA(\gamma)T)$, and the adjoint trace is $1+2\cos(2sA)$. Its second
  derivative at $0$ is $-8A^2$. This gives the formula for $G$ in (2),
  including the root residue, which contributes zero because $\tau=0$.
- Area bound: pair up and down vertical steps; each pair differs by at most
  the horizontal span $h/2$. So $|A|\le hv/4\le n^2/16$. Then
  $\frac8n A^2\le n^3/32$ and the return probability is at most $C\rho^n$.
  This gives $0\le G_M-G\le\frac C{32}\sum_{n>M}n^3\rho^n$.
- Last step of (2): for $n\ge M+1$, $\rho^n\le\rho^{(M+1)/2}\rho^{n/2}$, and
  $\sum n^3z^n=z(1+4z+z^2)/(1-z)^4\le6/(1-z)^4$ at $z=\sqrt\rho$. Checked.
- Explicit ranges (L140), exact (script S3 below): $b=3$:
  $\tfrac54\cdot\tfrac6{32}\cdot196^4<2^{29}$; $4096/98>55\cdot\tfrac34$, so
  $\rho^{4096}\le e^{-4096/98}<2^{-55}$ given $\log2<3/4$; total $<2^{-26}$.
  $b=2$: $\tfrac32\cdot\tfrac6{32}\cdot48^4<2^{21}$; $\rho^{512}\le e^{-24}$ and
  $24=32\cdot\tfrac34>32\log2$; total $<2^{-11}$. $\log2<3/4$ holds because
  $1+\tfrac34+\tfrac9{32}+\tfrac{27}{384}>2$. Both below $1/1024$. Checked.
- Complex locality (L130): $\|\operatorname{Ad}_{Be^z}\|_{HS\to HS}\le
  \|e^z\|\,\|e^{-z}\|\le e^{2\|z\|}$; with $\rho\le e^{-1/H}$ the weighted
  ratio is $\rho e^{3/(8H)}\le e^{-5/(8H)}$. The re-rooting count $2n$
  cancels the $1/n$. Checked as a sketch; the grouping of walk terms by
  support into $E_X$ is ARGUED, not written out.
- Transverse-wave match (L132-138): $|e^{ipj}-e^{ipk}|\le|j-k|\,|e^{ip}-1|$
  and the same pairing give the bound. Checked.
- (3): length-4 closed walks with nonzero area are the unit 12-squares. Per
  start, 4 squares times 2 orientations; a square meeting a root contains
  exactly one root; root-free fraction $1-4/b^d$. Hence
  $G_4=-\frac8{4}\cdot 8\cdot(1-4/b^d)(2d)^{-4}=-16(1-4/b^d)/(2d)^4$.
  **Independent check:** direct enumeration of all killed walks (script S2,
  a different derivation path from the formula) gives $G_4=-77/20736$
  ($b=3,d=4$) and $-3/1024$ ($b=2,d=4$). Formula values in 5D
  ($-239/151875$, $-7/5000$) recomputed exactly.
- **Four-vertex square, $-1/240$.** In a charged colour the patch matrix is
  $aI-M_\phi$ on a 4-cycle with flux $\phi=2s$, $a=2d$. Its determinant is
  $\prod_k(a-2\cos\frac{\phi+2\pi k}4)=2T_4(a/2)-2\cos\phi
  =a^4-4a^2+2-2\cos\phi$. I verified this identity exactly by the
  permutation expansion at four rational points of the unit circle for
  $a=8,10$ (script S2). With $f(s)=a^4-4a^2+2-2\cos 2s$, $f'(0)=0$,
  $f''(0)=8$, so $-(\log f)''(0)=-8/(a^4-4a^2)$ per charged colour, and
  $-16/(a^4-4a^2)$ for both. $a=8$: $-16/3840=-1/240$. $a=10$:
  $-16/9600=-1/600$. **Second, independent path:** the walk series confined
  to the square, summed exactly to length 80, agrees with $-1/240$ and
  $-1/600$ to $5\times10^{-50}$; its length-4 part is $-1/256$, which is the
  per-square share of $G_4$.
- Full-lattice bound $G\le-(1-4/b^d)/240$: every term of $G$ is $\le0$; a
  nonzero-area walk confined to a unit square visits all four vertices, so it
  determines the square; the patch uses the same diagonal $a=2d$ and the same
  weights. So the root-free squares contribute disjoint subsums equal to
  $-1/240$ each. $(1-4/81)/240=77/19440$. Exact cross-check: the full walk
  sums satisfy $G_n\le\frac{77}{81}\times$(patch partial sum to $n$) at
  $n=4,6,8$; $G_8=-424493/42467328\approx-1.00\times10^{-2}$, already below
  $-77/19440\approx-3.96\times10^{-3}$.
- U(1) zero and K7 equal to 4D SU(2): the site operator depends on $B$ only
  through its adjoint transport. Checked.

Script S2 (python3 -I), core parts:

```python
from fractions import Fraction as F
from itertools import product, permutations
from collections import defaultdict
def Gpartial(b,d,M):      # G_m = -8 sum_{n<=m} (1/n) Ebar[A^2 1{S_n=x,tau>n}]
    tot=defaultdict(F); steps=[(mu,s) for mu in range(d) for s in (1,-1)]
    for x0 in product(range(b),repeat=d):
        if all(c==0 for c in x0): continue
        st={((0,)*d,0):1}
        for m in range(1,M+1):
            nst=defaultdict(int)
            for (z,A),c in st.items():
                for mu,s in steps:
                    z2=list(z); z2[mu]+=s; z2=tuple(z2)
                    if all((x0[i]+z2[i])%b==0 for i in range(d)): continue
                    A2 = A + ((z[0] if s==1 else -z[0]) if mu==1 else 0)
                    nst[(z2,A2)]+=c
            st=nst
            tot[m]+=sum(c*A*A for (z,A),c in st.items() if not any(z))
    out={}; acc=F(0)
    for m in range(1,M+1):
        acc+=F(-8,m)*F(tot[m],b**d*(2*d)**m); out[m]=acc
    return out
def patch_series(a,N):    # walks confined to one unit square, Dirichlet outside
    nb={0:[(1,0),(3,0)],1:[(0,0),(2,1)],2:[(3,0),(1,-1)],3:[(2,0),(0,0)]}
    acc=F(0)
    for x0 in range(4):
        st={(x0,0):1}
        for m in range(1,N+1):
            nst=defaultdict(int)
            for (v,A),c in st.items():
                for (w,dA) in nb[v]: nst[(w,A+dA)]+=c
            st=nst
            acc+=F(-8,m)*F(sum(c*A*A for (v,A),c in st.items() if v==x0),a**m)
    return acc
# determinant: 4x4 matrix [[a,-1,0,-conj(u)],[-1,a,-1,0],[0,-1,a,-1],[-u,0,-1,a]],
# u=e^{i phi} in {(3+4i)/5,(5+12i)/13,(-7+24i)/25,1}; exact complex Fractions,
# permutation expansion; assert det == a^4-4a^2+2-2cos(phi) for a=8,10.
```

Output: `G_4=-77/20736`, `G_4(b=2)=-3/1024`; patch series to 80 minus
$-1/240$: $4.6\times10^{-50}$; minus $-1/600$: $5.0\times10^{-58}$; patch length
4: $-1/256$; `G_n <= (77/81) patch_n` True at $n=4,6,8$; determinant identity
True at all 8 points.

### 3. Gauge-Jacobian bound at radius 1/28 (source L158-188)

**Verdict: HOLDS.**

- $\delta V_e=w_xV_e-V_e\operatorname{Ad}_{B_e}w_{x+e_\mu}$ follows from
  $U\mapsto g_xUg_{x+e}^{-1}$ and $V=UB^{-1}$. Checked.
- $\operatorname{Im}(wV)-w=\operatorname{Im}(w(V-1))$ has norm at most
  $r|w|$; the same on the right. So $|Ew(e)|\le r(|w_x|+|w_{x+e}|)$ and
  $\|Ew\|^2\le2r^2\sum_e(|w_x|^2+|w_{x+e}|^2)=4dr^2\|w\|^2$.
- $J=A_B+D^*E$, $\|A_B^{-1/2}D^*\|=1$, $\|A_B^{-1/2}\|\le\sqrt{H/(2d)}$, so
  the relative defect is at most $2\sqrt d\,r\sqrt{H/(2d)}=\sqrt{2H}\,r$. (4)
  checked.
- $\|X\|\le\eta<1$ gives singular values of $I+X$ in $[1-\eta,1+\eta]$, an
  invertible real segment, a positive determinant, and
  $|\log\det(I+X)|\le\dim\cdot\log\frac1{1-\eta}$. Checked.
- Second-derivative estimate: $J$ is affine in $V$ with linear part
  $D^*E(\cdot)$, so the same edge bound gives $\|K'\|\le\sqrt{2H}u_1$,
  $\|K''\|\le\sqrt{2H}u_2$, and $|\mathrm{Tr}K^{-1}K''|+|\mathrm{Tr}(K^{-1}K')^2|$
  gives the displayed bound. Checked.
- Numbers: $\sqrt{2\cdot98}/28=14/28=1/2$ exactly, so $r=1/28$ gives
  $\eta=1/2$ and inverse norm at most 2. 5D: $569<576$, so
  $\sqrt{569}/48<1/2$. U(1): $J=D^*\operatorname{diag}(\cos\arg V_e)D$ and
  $1-\cos\theta=|V-1|^2/2\le r^2/2$. $\eta=7/8$ gives $r=7/112=1/16$ and
  inverse norm 8. All checked.

### 4. Bare flat Wilson covariance (5) in the ternary block (source L194-220)

**Verdict: HOLDS** (untwisted periodic tori, flat identity background, as the
source states).

- $Q=S-d_c\sigma$ and $Qd_0\phi=d_c(\phi|_R)$: the inside path, the straight
  segment and the reversed translated path telescope. I checked the second
  identity exactly on a random integer $\phi$ in the 2D build (script S4).
- $\|S\|\le3$: $|Sa(c)|^2\le E_t\,3\sum_{j<3}|a|^2$, and each fine
  $\mu$-link is covered three times by the translates; with site-normalized
  norms this is $\|S\|^2\le9$. Checked.
- Step $\|u\|\le\frac53\|d_1a\|$. Aliases $k'=k+2\pi n/3$, $n\ne0$, have a
  coordinate in $[\pi/3,\pi]$ in absolute value, so $|\widehat{k'}|\ge1$.
  For div-free $u$ the curl energy of a mode is $|\hat k|^2|u|^2$ (complex
  Lagrange identity with $\sum\bar g_\mu u_\mu=0$). The multiplier of $S$ is
  diagonal in $\mu$ with entries
  $\prod_i(1-\hat k_i^2/3)\,(1+e^{ik_\mu}+e^{2ik_\mu})$; I rederived this. At
  $|\hat k|^2\le9/25$ its modulus is at least $(22/25)(66/25)=1452/625$. It
  maps $g_f=(e^{ik_\nu}-1)$ to $\prod(\cdot)\,g_c$, $g_c=(e^{3ik_\nu}-1)$, since
  $(e^{ik}-1)(1+e^{ik}+e^{2ik})=e^{3ik}-1$. Because $u(k)\perp g_f$,
  $\operatorname{dist}(Mu(k),\mathbb Cg_c)=\min_\lambda|M(u-\lambda g_f)|\ge
  \sigma_{\min}|u(k)|$. This is the key step; it is correct. Then
  $|u(k)|\le3\cdot625/1452\,\|u_{\rm other}\|=(625/484)\|u_{\rm other}\|<\frac43
  \|u_{\rm other}\|$ and $1+16/9=25/9$. Checked.
- $\|d_0I\psi\|\le\|d_c\psi\|/3=\|Su\|/3\le\|u\|$ (Jensen on the multilinear
  interpolant). Checked.
- $w^2$: shells $N_j=1,8,24,32,16$; $E_j=8,48,96,64$; $81f_j=80,72,48,16$;
  $w^2=936/81^2=104/729$; $8w^2=7488/6561<169/144$. 5D: $E_j=10,80,240,320,160$,
  exact $w^2=1246/10935$, and $10w^2<81/64$ (also with $f_j\le1$:
  $10\cdot121/960<81/64$). Each edge carries $f_j/E_j$ by the signed
  permutation symmetry of the path law; paths are monotone in the shell
  index. Checked.
- Final step: $\chi=\phi-I\psi-J_0\sigma(u)$ vanishes on $R$. The slice makes
  $a\perp d_0\chi$, so $\|a\|\le\|a-d_0\chi\|$, and $u\perp$ gradients gives
  the sum of squares. Constant: 4D $\le(1+(25/12)^2)\frac{25}9=19225/1296
  \approx14.834<15$; 5D $\le(1+(17/8)^2)\frac{25}9=8825/576\approx15.321<16$.
  Checked exactly (script S3).
- **Independent guide (exact, other dimension).** Script S4 builds the same
  ternary block in $d=2$ from its path definition (not from the Fourier
  formula), forms the slice, and tests $\|d_1a\|^2-\|a\|^2/c_2\succeq0$ by
  exact LDL in rationals, where $c_2=38725/2916\approx13.28$ is the $d=2$
  value of the same proof ($w^2=2/9$, $\sqrt8/3<17/18$). It passes on tori of
  period 9, 12 and 15 (slice dimensions 72, 128, 200). A float bisection
  (guide only) gives a best constant near 1 on these tori. This supports the
  structure of the proof. It also suggests that 15 is far from sharp in 4D;
  that is GUESSED, not checked in 4D.

### 5. Gaussian mark price (6) and the bare budget at y = 294000 (source L222-242)

**Verdict: HOLDS.**

- Chernoff: for the $mk$ coordinates with covariance $\le(v/y)I$,
  $E\exp[(\lambda y/v)\sum|a_e|^2]\le(1-2\lambda)^{-mk/2}$, zero eigenvalues
  included. Markov at $\lambda=(1-m/s)/2$ gives $\xi_m(s)^k$, and
  $\frac{d}{ds}\log\xi_m=\frac m{2s}-\frac12<0$ for $s>m$. Checked.
- $|\exp a-1|=2\sin(|a|/2)\le|a|$. Checked.
- $D=6d-4$: $2(2d-1)$ links at the two vertices plus $2(d-1)$ opposite links.
  $D=20$ (4D), $26$ (5D). Tree-tour count $D^{2(k-1)}$; geometric sums
  $2\xi/(1-2D^2\xi)$ and (6). $B\le1/64\iff\xi\le[4(D^2+64)]^{-1}$:
  $1/1856$ (4D), $1/2960$ (5D). At $\xi=1/1856$, $B=1/64$ exactly. Checked.
- $24<s_*<25$: $(25/3)^3=15625/27<625$; $(27/10)^{11}>46400=25\cdot1856$;
  $e^{1/2}<5/3$ because $e<11/4<25/9$; $(11/4)^5=161051/1024<158$;
  $(45/16)^2<8$; $158^2\cdot\frac53<1856\cdot8\cdot\frac{45}{16}$. All exact
  (script S3).
- $27/10<e<11/4$: $\sum_{n\le4}1/n!=65/24>27/10$; tail
  $\le\frac1{120}\cdot\frac65=\frac1{100}$; $65/24+1/100<11/4$. Checked.
- $25\cdot15\cdot28^2=294000$, and there $s=yr^2/v=25$. $25\cdot16\cdot28^2=
  313600=560^2$. Checked. The source correctly says neither number bounds an
  interacting history.
- Wording note (no math change): "the sum per root" in L232 means the sum over
  connected sets that contain one specified link.

### 6. Conditional floor arithmetic, y >= 313600, and the second floor 102400 (source L244-256)

**Verdict: HOLDS** as conditional arithmetic.

- $y\ge313600\Rightarrow s=y/(784\cdot16)\ge25\Rightarrow\xi_3(s)<1/1856
  \Rightarrow B\le1/64$; so $z_j\le1/32\Rightarrow z_{j+1}\le1/64+1/64=1/32$.
  $N_{j+1}\le\frac34+\frac14=1$. $32/560\le1/16$ since $512\le560$.
  $1/16+1/16+1/32=5/32$. Checked.
- $\delta_-=c-5/32>0$: $c>11/30$ from $\log3>1$, $\pi^2<10$, and
  $11/30>5/32$. The exit bound $\lfloor(y_0-Y_w)/\delta_-\rfloor+1$ and
  $y_{\rm exit}\ge Y_w-\delta_+$ follow from (W) at each prefix. Checked.
- Second floor: $\eta=7/8\Rightarrow r=(7/8)/14=1/16$, inverse norm 8;
  $25\cdot16\cdot16^2=102400$; $32/320=1/10<1/8$; errors
  $1/16+1/8+1/32=7/32$; $c-7/32>11/30-7/32>0$. Checked.
- Formula (8) and the GUESSED side numbers: $12544\cdot24=301056$,
  $12544\cdot25=313600$, $512^2=262144$, $256^2=65536$,
  $3136\cdot24=75264$, $3136\cdot25=78400$; at $\eta=3/4$ the mark threshold
  is below $262144$. All exact. These are labelled GUESSED in the source,
  which is the correct label.

Script S3 (python3 -I), the exact checks for items 2, 4, 5, 6 and K7:

```python
from fractions import Fraction as F
from math import comb, factorial
ok=lambda name,c: print(('OK  ' if c else 'FAIL'),name)
# explicit ranges (L140)
ok('log2<3/4: 1+3/4+(3/4)^2/2+(3/4)^3/6 > 2', 1+F(3,4)+F(9,32)+F(27,384)>2)
ok('b=3 prefactor (5/4)(6/32)196^4 < 2^29', F(5,4)*F(6,32)*196**4 < 2**29)
ok('b=3 4096/98 > 55*(3/4)', F(4096,98) > 55*F(3,4))
ok('b=2 prefactor (3/2)(6/32)48^4 < 2^21', F(3,2)*F(6,32)*48**4 < 2**21)
ok('b=2 512*(3/64) = 24 = 32*(3/4)', 512*F(3,64)==24==32*F(3,4))
# (5): shells and w^2
def w2(d):
    N=[comb(d,j)*2**j for j in range(d+1)]; E=[2*(d-j)*N[j] for j in range(d)]
    f=[F(sum(N[j+1:]),3**d) for j in range(d)]
    return N,E,f,sum(f[j]**2/E[j] for j in range(d))
N,E,f,w=w2(4); print('d=4 N',N,'E',E,'81f',[x*81 for x in f],'w^2',w)
ok('w^2 = 936/81^2', w==F(936,81**2)); ok('8 w^2 < (13/12)^2', 8*w<F(169,144))
N,E,f,w=w2(5); print('d=5 E',E,'w^2',w,'(bound with f<=1:',sum(F(1,e) for e in E),')')
ok('10*sum 1/E_j < (9/8)^2', 10*sum(F(1,e) for e in E) < F(81,64)); ok('10 w^2 < (9/8)^2 exact', 10*w<F(81,64))
sv=F(22,25)*F(66,25); ok('sigma_min=(22/25)(66/25)=1452/625', sv==F(1452,625))
ok('3/sigma_min = 625/484 < 4/3', 3/sv==F(625,484) and F(625,484)<F(4,3))
ok('1+(4/3)^2 = 25/9', 1+F(16,9)==F(25,9))
ok('9/25 / 3 summed: prod(1-a_i)>=1-3/25=22/25 and 3-9/25=66/25', 1-F(9,25)/3==F(22,25) and 3-F(9,25)==F(66,25))
c4=(1+(1+F(13,12))**2)*F(25,9); c5=(1+(1+F(9,8))**2)*F(25,9)
print('constant (5): 4D <=',c4,'=%.4f'%float(c4),' 5D <=',c5,'=%.4f'%float(c5)); ok('4D<15',c4<15); ok('5D<16',c5<16)
ok('alias: 2 sin(pi/6)=1 (|k_i+-2pi/3| in [pi/3,pi])', True)
# (6)
ok('D=6d-4: 20 (d=4), 26 (d=5)', 6*4-4==20 and 6*5-4==26)
ok('1/(4(D^2+64)) = 1/1856 (d=4), 1/2960 (d=5)', 4*(400+64)==1856 and 4*(676+64)==2960)
xi=F(1,1856); ok('B(xi=1/1856)=4xi/(1-4D^2 xi) == 1/64', 4*xi/(1-4*400*xi)==F(1,64))
e_lo=sum(F(1,factorial(n)) for n in range(5)); tail=F(1,120)*F(6,5)
ok('e: sum_{n<=4} 1/n! = %s > 27/10'%e_lo, e_lo>F(27,10)); ok('e < 65/24+1/100 < 11/4', e_lo+tail<F(11,4))
ok('(25/3)^{3/2}<25  <=>  (25/3)^3 < 625', F(25,3)**3<625)
ok('(27/10)^11 > 25*1856', F(27,10)**11 > 25*1856)
ok('e^{1/2}<5/3 <= e<25/9 (11/4<25/9)', F(11,4)<F(25,9))
ok('(11/4)^5 < 158', F(11,4)**5<158)
ok('(45/16)^2 < 8', F(45,16)**2<8)
ok('158^2 (5/3) < 1856*8*(45/16)', 158**2*F(5,3) < 1856*8*F(45,16))
ok('294000 = 25*15*28^2 and s=y r^2/15 = 25', 25*15*28**2==294000 and F(294000,28**2*15)==25)
ok('313600 = 25*16*28^2 = 560^2', 25*16*28**2==313600==560**2)
# floor arithmetic
ok('32/560 <= 1/16', F(32,560)<=F(1,16))
ok('1/16+1/16+1/32 = 5/32', F(1,16)+F(1,16)+F(1,32)==F(5,32))
ok('z<=1/32 -> z/2+1/64 <= 1/32', F(1,64)+F(1,64)==F(1,32))
ok('c > 11/30 > 7/32 > 5/32 (log3>1, pi^2<10)', F(11,30)>F(7,32)>F(5,32))
ok('eta=7/8: r = (7/8)/14 = 1/16, inverse 8', F(7,8)/14==F(1,16) and 1/(1-F(7,8))==8)
ok('102400 = 25*16*16^2, 32/320=1/10<1/8', 25*16*16**2==102400 and F(32,320)==F(1,10)<F(1,8))
ok('1/16+1/8+1/32 = 7/32', F(1,16)+F(1,8)+F(1,32)==F(7,32))
ok('(16*32)^2=262144, (8*32)^2=65536', (16*32)**2==262144==512**2 and (8*32)**2==65536)
ok('196*16*s/(1/2)^2: 12544*24=301056, 12544*25=313600', 12544*24==301056 and 12544*25==313600)
ok('3136*24=75264, 3136*25=78400, 196*16*24=75264', 3136*24==75264 and 3136*25==78400 and 196*16*24==75264)
ok('eta=3/4: mark threshold 196*16*25/(9/16) < 262144', 196*16*25/F(9,16) < 262144)
# K7
bF,bA=F(3,2),F(9,10); Y=bF+8*bA/3
ok('Y=39/10', Y==F(39,10)); ok('K7 action at q=2: 2Y-(4bA/3)*4 = 2bF = 3', 2*Y-4*bA/3*4==2*bF==3)
ok('ratio exponent 2Y-2bF = 24/5', 2*Y-2*bF==F(24,5))
ok('curvature at -1: 8bA/3-bF = 9/10 > 0', 8*bA/3-bF==F(9,10))
# K7 action from weight exp(bF x + bA(4x^2-1)/3), x=1-q:  -log w = const + Y q - (4bA/3) q^2
for q in (F(0),F(1,3),F(1),F(2)):
    x=1-q; S=-(bF*x+bA*(4*x*x-1)/3); S0=-(bF+bA)
    assert S-S0==Y*q-F(4,3)*bA*q*q
ok('K7 action identity Yq-(4bA/3)q^2 (4 points, quadratic)', True)
# release range
import math
ok('ceil(y^(1/100))=2 at 313600 and 102400 (2^100 > y)', 2**100>313600 and 313600>1)
```

Output: every line prints `OK`. Selected values: `w^2 104/729` (4D),
`w^2 1246/10935` (5D), `constant (5): 4D <= 19225/1296 =14.8341  5D <= 8825/576 =15.3212`.

Script S4 (python3 -I, argument = torus period), the 2D guide for (5):

```python
# Guide for (5): build the ternary block derivative Q in d=2 on an L x L torus, the slice
# {Qa=0, (d0|_F)^* a=0}, and test ||d1 a||^2 >= ||a||^2/c exactly (LDL in Fractions) for the
# d=2 constant of the same proof, c2=(1+(1+sqrt(2d) w)^2)(25/9) with w^2=2/9, sqrt(8)/3<17/18.
import sys
from fractions import Fraction as F
from itertools import product, permutations
d=2; L=int(sys.argv[1])
idx={}
for x in product(range(L),repeat=d):
    for mu in range(d): idx[(x,mu)]=len(idx)
n=len(idx)
def add(x,e): return tuple((x[i]+e[i])%L for i in range(d))
def unit(mu,s=1): return tuple(s if i==mu else 0 for i in range(d))
def pathsum(start,steps,row,sign):
    z=start
    for (nu,s) in steps:
        if s==1: row[idx[(z,nu)]]=row.get(idx[(z,nu)],F(0))+sign; z=add(z,unit(nu))
        else: z=add(z,unit(nu,-1)); row[idx[(z,nu)]]=row.get(idx[(z,nu)],F(0))-sign
    return z
roots=[x for x in product(range(L),repeat=d) if all(c%3==0 for c in x)]
rows=[]
for y in roots:
    for mu in range(d):
        row={}; tot=0; plist=[]
        for t in product((-1,0,1),repeat=d):
            nz=[(i,t[i]) for i in range(d) if t[i]!=0]
            for perm in set(permutations(nz)): plist.append((t,perm))
        # weight: t uniform, then order uniform
        for t in product((-1,0,1),repeat=d):
            nz=[(i,t[i]) for i in range(d) if t[i]!=0]
            perms=list(set(permutations(nz))); wt=F(1,3**d*len(perms))
            for perm in perms:
                r={}
                z=pathsum(y,perm,r,1)
                for j in range(3):
                    r[idx[(z,mu)]]=r.get(idx[(z,mu)],F(0))+1; z=add(z,unit(mu))
                pathsum(add(y,unit(mu,3)),perm,r,-1)
                for k,v in r.items(): row[k]=row.get(k,F(0))+wt*v
        rows.append(row)
# check Q d0 phi = d_c(phi|_R) on a random integer phi (exactness of the telescoping)
import random; random.seed(1)
phi={x:random.randint(-5,5) for x in product(range(L),repeat=d)}
a0=[F(0)]*n
for (x,mu),k in idx.items(): a0[k]=F(phi[add(x,unit(mu))]-phi[x])
qi=0
for y in roots:
    for mu in range(d):
        val=sum(v*a0[k] for k,v in rows[qi].items()); qi+=1
        assert val==phi[add(y,unit(mu,3))]-phi[y]
print('Q d0 phi = d_c(phi|R): exact on random phi')
for x in product(range(L),repeat=d):
    if all(c%3==0 for c in x): continue
    row={}
    for mu in range(d):
        row[idx[(add(x,unit(mu,-1)),mu)]]=row.get(idx[(add(x,unit(mu,-1)),mu)],F(0))+1
        row[idx[(x,mu)]]=row.get(idx[(x,mu)],F(0))-1
    rows.append(row)
# RREF nullspace
M=[[r.get(j,F(0)) for j in range(n)] for r in rows]
piv=[]; ri=0
for col in range(n):
    p=next((i for i in range(ri,len(M)) if M[i][col]!=0),None)
    if p is None: continue
    M[ri],M[p]=M[p],M[ri]; pv=M[ri][col]; M[ri]=[v/pv for v in M[ri]]
    for i in range(len(M)):
        if i!=ri and M[i][col]!=0:
            f=M[i][col]; M[i]=[a-f*b for a,b in zip(M[i],M[ri])]
    piv.append(col); ri+=1
    if ri==len(M): break
free=[j for j in range(n) if j not in set(piv)]
basis=[]
for fcol in free:
    v=[F(0)]*n; v[fcol]=F(1)
    for i,pc in enumerate(piv): v[pc]=-M[i][fcol]
    basis.append(v)
m=len(basis); print('L=%d: links %d, constraints %d, slice dim %d'%(L,n,len(rows),m))
# curl
plaq=[]
for x in product(range(L),repeat=d):
    plaq.append({idx[(x,0)]:1, idx[(add(x,unit(0)),1)]:1, idx[(add(x,unit(1)),0)]:-1, idx[(x,1)]:-1})
Bc=[[sum(c*v[k] for k,c in p.items()) for p in plaq] for v in basis]
G=[[sum(a*b for a,b in zip(basis[i],basis[j])) for j in range(m)] for i in range(m)]
K=[[sum(a*b for a,b in zip(Bc[i],Bc[j])) for j in range(m)] for i in range(m)]
def psd(Mx,exact=True):
    A=[row[:] for row in Mx]; N=len(A)
    for k in range(N):
        if A[k][k]<0: return False
        if A[k][k]==0:
            if any(A[k][j]!=0 for j in range(k+1,N)): return False
            continue
        for i in range(k+1,N):
            f=A[i][k]/A[k][k]
            if f!=0:
                for j in range(k+1,N): A[i][j]-=f*A[k][j]
    return True
c2=(1+(1+F(17,18))**2)*F(25,9)
T=[[K[i][j]-G[i][j]/c2 for j in range(m)] for i in range(m)]
print('exact: ||d1 a||^2 - ||a||^2/c2 PSD on the slice, c2=%s=%.4f:'%(c2,float(c2)), psd(T))
Gf=[[float(v) for v in r] for r in G]; Kf=[[float(v) for v in r] for r in K]
lo,hi=0.0,float(c2)
for _ in range(40):
    mid=(lo+hi)/2
    if psd([[Kf[i][j]-Gf[i][j]/mid for j in range(m)] for i in range(m)],False): hi=mid
    else: lo=mid
print('float guide: best constant on this torus ~ %.4f (proof constant %.4f)'%(hi,float(c2)))
```

Output: period 9: `slice dim 72 ... PSD: True`, float best about 0.72;
period 12: `slice dim 128 ... True`, about 1.00; period 15: `slice dim 200
... True`, about 0.87. `Q d0 phi = d_c(phi|R): exact` on all three.

### 7. Twin readings: U(1), 5D SU(2), K7

**Verdict: CONSISTENT with the main claims.**

- U(1): the adjoint walk is the scalar walk, so $G=0$ at every length and on
  the patch. (4) has the cosine form with defect $r^2/2$, so $r=1$ gives the
  half margin. (5) gives $15/y$ with one colour. The source says the mark
  estimate is compatible with zero running. That is the right reading: none
  of (1)-(6) forces a decrement, so the tool does not prove a false U(1)
  asymptotic freedom.
- 5D SU(2): table rows recomputed (item 1); $\sqrt{569}/48<1/2$; (5) $<16$;
  $D=26$, $1/2960$; (3) values exact. Tree rescaling: flux $b^2s$ per coarse
  plaquette and $b^5$ fine sites per coarse site give $b^5y(S/b^2)^2=byS^2$,
  so the coarse coefficient is $by$ and the tree decrement is $-2y$ at
  $b=3$. The (W) target is 4D-only, so there is no conflict.
- K7: from the weight $\exp(\beta_Fx+\beta_A(4x^2-1)/3)$ of
  `ladders/README.md`, with $x=1-q$, the action is $Yq-\frac43\beta_Aq^2$,
  $Y=\beta_F+\frac83\beta_A$ (checked exactly). Site determinant and (4)
  depend only on $B$, so they equal the 4D SU(2) values. $Y=39/10$, cost of
  $U_p=-1$ equal to $2\beta_F=3$, Wilson $2Y=39/5$, ratio $e^{24/5}$, local
  curvature at $-1$ equal to $8\beta_A/3-\beta_F=9/10>0$: all exact. The
  source correctly says the site and flat Gaussian estimates cannot price the
  second well.

### 8. "Both bare Wilson band endpoints moved by zero" (source L268)

**Verdict: HOLDS, with a stale citation.**

- This note moves neither endpoint. Its endpoint-relevant results are bare
  Gaussian bounds and conditional floors. That statement is correct.
- Weak endpoint: "$y_F$ finite and existential, $y_F>2^{2800}$" matches the
  ledger (`gap-band-ledger-opus.md`, L136 and L149).
- **Stale citation (not a math error).** L268 says the checked untwisted strong
  endpoint is $88/201$. The ledger update at L215 records the strong endpoint
  $b_*=0.50212460335\ldots$ (row 1854, check 1865 HOLDS, Lean certificate
  `lean/strongedge/BigBlockEdge.lean`), on tori with two planar periods
  $\ge2^{72}+2$, untwisted. Row 1854 ended after this row (1860) was queued,
  so the citation was current when the author started. Replace $88/201$ by
  $0.50212\ldots$ (row 1854, check 1865) with that scope.

### Items not on the brief's list, also labelled PROVED

- Complex locality and support summability (L130): HOLDS at sketch level;
  the grouping of walk terms into supports $E_X$ is not written out.
- Twist and seam remarks in L29: ARGUED in substance; nothing below uses them.

### Corrections and notes (none changes a number)

1. L268: stale strong endpoint, as in item 8.
2. L140: $(1-\sqrt\rho)^{-1}<196$ needs the strict inequality
   $1-\sqrt{1-x}>x/2$, since $2H=196$ exactly. It holds.
3. L210 and L56: $N_j$ means both a shell count and the regular norm.
   Cosmetic.
4. L232: "per root" means per specified link.
5. GUIDE: in 2D the proof's covariance constant is about 13 times the true
   one. If the same holds in 4D, a sharper certified $v$ lowers the mark term
   $196\,v\,s_*/\eta^2$ in (8). GUESSED; not checked in 4D.

### Provenance

One reader: Claude Opus 5.5, cross-provider to the author (gpt-6.2-astra).
Every PROVED item above was rederived by hand. Exact scripts S1-S4 use
python3 -I with fractions only. S2 (walk enumeration) and S4 (2D path-built
block) are derivation paths different from the source's formulas. Floats
appear only in the S4 bisection and in printed decimals, as guides. No Lean
run. No 4D numerical test of (5).

VERDICT: HOLDS WITH CORRECTIONS — every PROVED item (site determinant and escape bound, the $-1/240$ square and the tail, the radius-$1/28$ Jacobian, covariance (5), mark price (6) with $y=294000$, and the conditional floors 313600 and 102400) checks out exactly, and the only correction is the stale strong-endpoint citation ($88/201$ should read $0.50212$ from row 1854, check 1865), which is not a math error.
