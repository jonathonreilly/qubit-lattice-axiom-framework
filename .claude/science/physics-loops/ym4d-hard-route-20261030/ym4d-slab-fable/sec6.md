
## 6. Comparison with the record

Record files are in the lane folder `library/` of `~/ym4d-lead/clone` (read only). Line numbers are those of the files as read on 2026-12-05.

### 6.1 Row 2060, the two Gaussian designs (`library/gap-engine-screen-astra62.md`)

Quoted: fractions $2/11$ (design I, upper face, reference Coulomb frame) and $8/11$ (design II, opposite faces, moving Coulomb frame) (CITED lines 19, 155–156, 204), from $V_0/N=\frac{c_H}{12\pi^2}\log n+O(1)$ (CITED line 130, eq. (5)).

Recovered on its own geometry:

- The mixed vertex of §1.3 at $r=0$ is row 2060's equation (1) (PROVED by hand here, §1.3).
- NUMERIC (`enginecheck.py`): the lattice sum (3) of that row gives $V_0/N=0.07360,\ 0.11121,\ 0.15337,\ 0.19785$ at $n=8,16,32,64$. The slopes per unit $\log n$ are $0.05427,\ 0.06082,\ 0.06417$. They rise toward the claimed $c_H/(12\pi^2)=0.067547$ ($c_H=8$) and are five percent below it at the last step. This is consistent with (5); it does not confirm the coefficient to better than five percent.
- $2/11$ is then exact arithmetic: $\frac{c_H}{12\pi^2}\big/\frac{11c_H}{24\pi^2}$. $8/11$ is four times that. The factor four (the frame term $r=1$ doubles the mixed bracket) was **not** re-derived here; it is CITED (line 202).

Domain and nature. The geometry is an $n^m\times n$ slab of aspect ratio one with a test on the middle half, and the coefficient is per unit $\log n$. The numbers are projected-variance lower bounds for one chosen current. They contain no direct term and are not net signed responses: with a window of time fraction $w$ the same formula gives $4w(1+r)^2/11$, which is $12/11>1$ at $w=3/4$, $r=1$ (CITED line 188). So $8/11>2/3$ on that geometry does not bear on the two-height question $d\to bd$ at fixed $n\ge4bd$. This note does not use $2/11$ or $8/11$.

### 6.2 Row 2064, the net determinant (`library/gap-net-screen-astra62.md`)

Quoted: the dressed slab class keeps the full one-loop rate, net fraction exactly 1, gain $g_1\log L$ per step (CITED lines 22, 138 eq. (6), 319); with ordinary finite outer walls the net fraction exceeds $35/44$ (CITED lines 173–182, 319).

Recovered on its own geometry (continuum transverse density, charged slab determinant):

- Closed forms for the time-Dirichlet integrals that enter that row's equation (1) were rederived with a computer algebra system (`contsym.py`); for example the spin part is $(K\coth K-1)/(4K^4)$.
- NUMERIC (`contcheck.py`): with $f(x)=x^2g_1^{\rm slab}(x)/(2\pi)$, $f(\infty)=g_1$ to the digits computed, so the Frullani difference with a common cutoff gives $g_1\log L$ in the zero-loss limit. The fraction 1 is recovered.
- The finite-wall loss coefficient is $\lim x\,(g_1-f(x))/g_1=0.80325$, below the bound $9\pi/22=1.285$ used in that row. So its inequality holds with room. With a common sharp cutoff $X=2\pi$ the retained fraction is $0.9078\ (L=2)$, $0.9224\ (L=3)$, $0.9308\ (L=4)$. Row 2064's "$>35/44=0.795$" and row 2082's "$>4199/4928=0.852$" for $L=2$ (CITED `library/gap-p4-band-carbon-check-astra62.md:50`) are valid lower bounds; the value is $0.908$.
- Lattice against continuum: the lattice density $D^{-2}g_D^{\rm lat}(p)$ from (1.2) matches $g_1^{\rm slab}(D|p|)$ within one to nine percent, improving with $D$ (ratios $0.981,1.008,1.024,1.002,1.013$ at $D=16$, $n=128$).

Correction of scope, not of the numbers. The fraction below one at finite cutoff is a property of the sharp transverse cutoff. On the Wilson lattice at $n=\infty$ the same ratio is **above** one at every finite $d$ computed (§5.1: $1.53$ at $d=1$ to $1.10$ at $d=8$). Only the limit 1 is common to both regulators. At finite aspect ratio the lattice ratio drops by an amount that row 2064's continuum density cannot see ($-0.137$ at $n=4bd$, $b=2$; §5.2). Also, the net determinant is an exact Gaussian evaluation; it corresponds to the exact nonlocal field $M=\tfrac12GA_1$. It gives no information on a field of finite range. The finite-range loss $bd\,L_n(R)$ of this note is additional.

### 6.3 Row 2082 §§1–3, wall and regulator conventions (`library/gap-p4-band-carbon-check-astra62.md`)

| convention | row 2082 | this note |
|---|---|---|
| measure | normalized Haar on every free link (CITED line 12) | same (§1.1) |
| frames | a constant frame change at either wall; after temporal gauge removal one Haar relative frame; positive normal Hessian (CITED lines 12, 14) | same: $\bar W$ removed exactly, §1.4 items 1–2 |
| bare start | at $N_t=1$ only temporal squares are differentiated, $H(1)\le\beta$ (CITED line 16) | $H(1)=\beta+H_1(1,n)+O(1/\beta)$, $H_1(1,n)<0$ for every $n\ge2$ computed |
| normalization | field-to-angle factor $D/(nA)$ (CITED line 26) | $D/n^3$ |
| constant sector | common transverse constant sector removed in the finite regulator (CITED line 35) | kept; its size is in §5.2 |
| regulator and limits | continuum spatial density, sharp cutoffs; at fixed $h$ the two limits of the **difference** commute; with both cutoffs fixed and $h\to\infty$ the difference tends to zero (CITED line 48) | lattice at both heights; $\beta\to\infty$ at fixed $(n,d,b)$, then $n$, then $d$ |

The last line of row 2082's column has a lattice counterpart: at fixed $n$ the decrement falls when $bd$ approaches $n$ (§5.2), so the aspect ratio must be stated with every fraction.

### 6.4 Row 1831 against row 2090: three different domains

1. **Fixed-box weak-coupling coefficient** (row 1831, `library/gap-step1-check-opus.md`). The checked statement is $K_{Ln}-K_n\to\frac{11}{8\pi^2}\log L$, "HOLDS as a coefficient statement. Order: g → 0 at fixed n, then n → infinity", and it "does not bound the full step at fixed g" (CITED line 68). Its domain is periodic and twisted tori with their zero-mode valleys, in that row's units; I did not re-derive the unit conversion to $g_1$. The present $H_1(D,n)$ is the same kind of object for the walled slab: $\beta\to\infty$ first at fixed $(n,D)$. §5.1 finds the same number 11 through $g_1=11/(3\pi^2)$.
2. **One-site counterexample** (row 2090, `library/gap-h1w-var-astra62.md`). Domain: $n=1$ only, every $\beta>0$, with the exact identity (1) of that row; $D\to-13/4$ as $\beta\to\infty$; at $\beta=2$ an enclosure $-1/40<D<-1/50$ that is ARGUED there, awaiting a kernel replay (CITED lines 45, 47). The row states that "the one-site torus lies outside the claim" (CITED line 30). This note reproduces $-13/4$ from the Hessian (§4) and adds (NUMERIC) that the Gaussian decrement is still negative at $n=2$ ($-0.2176$) and positive from $n=3$ ($+0.2093$; $+0.3073$ at $n=4$). So the sign failure at weak coupling is a property of boxes with $n\le2$.
3. **Missed trial bound at $n=4$** (row 2090, same file). Domain: $\beta=2$, $n=4$, heights $1\to2$, the two-parameter family "constant ramp plus commutator on the middle links" (range zero), a Monte Carlo guide: least trial upper bound $1.620910$, above $H(a)$ by $0.238687$ with standard error $0.008724$, "even though the measured decrement is positive"; "these estimates apply to this field family on this box" (CITED line 84). The row's RESULT says the inequality on $n\ge4$ "is neither proved nor refuted" (CITED line 169).

   Gaussian counterpart at the same box (NUMERIC; `row2090.py`, `optimum.py`). My reading of the row's commutator fields $C$ and $T$ as linear fields in the lower-wall-frame slice is ARGUED, not checked against that row's code. At $n=4$, heights $1\to2$, the true Gaussian decrement is $+0.30725$. The family $\{C,T\}$ loses $2.525$ and certifies nothing. The least loss over all fields of range 0 is $0.657$ (numerical optimum of a 32-parameter least-squares problem), more than the decrement. The best field of range 1 loses $0.00425$ and certifies $98.6$ percent of the decrement. So the miss at $n=4$ belongs to fields of range zero and to that small family. It is not evidence against range-one fields, and it says nothing about $\beta\to\infty$.
