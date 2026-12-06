# Check of library/gap-weak-e2-astra62.md (line by line)

Checker: Claude Opus 5.5 subagent (laptop).
Source checked: library/gap-weak-e2-astra62.md (author gpt-6.2-astra).

## Plan
1. Read the file in full. List every PROVED item and every claimed failure.
2. Read background in library/gap-weak-fable*.md as needed (row 1859).
3. For each item: redo the step. Redo finite computations with exact rationals.
4. Check the U(1), 5D SU(2) and K7 readings against the main claims.
5. Note stale citations (strong endpoint 0.50212, row 1854).
6. Verdict per item and a final VERDICT line.

## Findings

### F0. Setting of the check
- The clone is on branch `lead-wmix` (not `claude/ym4d-hard-route`). The file is the same object: `git log` shows it was added in f710f87f8, which is on `origin/claude/ym4d-hard-route`. Checked at clone HEAD 71de46837.
- The background file named in the brief (`library/gap-weak-fable.md`) does not exist. Row 1859 is `library/gap-weak-step2-fable.md`. I read its §3 (block map, Lemma A), Lemma T and Lemma N. I rely on them as CITED (checked by row 1866: A, T, N HOLD).

### F1. Polar curvature, (1)-(2). HOLDS
- (1): I redid the proof. With one common offset t, the corner connectors cancel. So the product of the four contours is conjugate to the holonomy of the L x L square at y+t. Lemma N (lasso) gives E_t|1 - prod s_i(t)| <= (Df)(P), with D the Lemma T weights (row sum L^2, column sum L^(2-d)). The polar error is |prod m_i - prod V_i| <= sum(1-|m_i|) <= sum v_i (zero mean: fallback, cost 1 = v). The correlation term: subtract the all-mean prefix (mean-zero), telescope the rest, Cauchy-Schwarz gives sum over pairs of sqrt(v_k v_i) <= (3/2) sum v_i. Total 5/2. Inverses on backward links act by conjugation. No gap.
- (2): v <= E|s(t)-s(0)|^2 (variance about any point). The ribbon of A_mu(t) = L sum_(rho != mu) t_rho faces is right: a mu step of the connector sweeps no face. For fixed t a fine mu-nu face lies in at most one mu-ribbon. The coefficient E[A_mu 1(t_nu>0)] = (1/2)(L-1)[L+(d-2)(L-1)] is exact. C_{4,2} = 60, C_{5,2} = 100.
- Exact check (script S1): the coefficient formula for (d,L) = (4,2), (4,3), (5,2), (3,3) by enumeration; by brute force on a coarse 3^d torus, each face is in at most one mu-ribbon per t, and the total ribbon coefficient per face equals (L-1)[L+(d-2)(L-1)] at most (4 for (4,2), 10 for (3,3)).
- Float guide only (script S2, not a proof step): (1) and (2) hold with no violation on random, gauge-rotated near-flat and constant-curvature SU(2) fields on a 6^4 torus.

### F2. Hard-map bootstrap (3)-(4). HOLDS
- Restricted D: 2->2 norm <= sqrt(row x column) = L^((4-d)/2) <= 1; 1->1 norm <= b^k for length k, and 1->2 <= 1->1, so the text's "1->2 norm at most b^k" is true. ||r||_2 <= ||r||_1 <= C u^2. Hence u_i <= u_0 + C sum b^(i-1-l) u_l^2, and u_0 <= a = (1-b)/(4C) gives u_i <= 2u_0.
- A bad top face has f > sqrt2 eps, so u_0^2 > min(eps^2/2, a^2) = 2h, and sum_N(P) q = u_0^2/2 > h. The level-i regions nest correctly: each output face uses only inputs in its four corner blocks.
- Cone count m_d = 4 C(d,2): corner label (4) times orientation of P. Correct, since N(P) holds faces of every orientation.
- Exact: a_4 = 1/320, h_4 = 1/204800; h_5 = 49/20480000 (S1).
- Twins: U(1) and 5D use only norms and incidence; K7 bound s(q) >= beta_F q is right (adjoint cost is (4 beta_A/3) q(2-q) >= 0; flat stiffness beta_F + 8 beta_A/3). HOLDS.

### F3. Soft kernel (5) and the drift remark. HOLDS
- The noises H are i.i.d. and independent of the bare field (Haar change of variables at each level). The triangle inequality adds sum_(c in dP)|1-H_c|; its l2 norm is <= sqrt(8(d-1)) ||1-H||_2. The weighted Cauchy-Schwarz with weights beta, lambda_i gives sqrt(2 t_j A_P) exactly. Bootstrap with this U_0 gives A_P > h/t_j and (5).
- Drift remark: sum 1/lambda_i <= (1/250) integral (y_j + delta s)^(-2) ds = 1/(250 delta y_j). Correct, and correctly labelled conditional.

### F4. (6)-(8). HOLDS (constants PROVED; the transfer-matrix comparison is CITED)
- z(u/2)/z(u) <= 2^(3/2) for SU(2): after q = 2s the integrand is 4 sqrt(s(1-s)) <= 2 sqrt2 sqrt(s(2-s)) since (1-s)/(2-s) <= 1/2. U(1): sin^2(theta/2) >= 1 - cos(theta/2). Both correct.
- The Bessel ratio claim is correct: I_(n+1)/I_n = mean of x under e^(ux)(1-x^2)^(n-1/2), increasing since its derivative is a variance. The half-coupling operator order and the layer Holder are CITED (row 1149, checked by row 1150; many-face bound (9)). Directional Holder: each face has two directions, giving (2/d) log R_G per face. Layer-cake plus log convexity gives fractional weights.
- (7): weights, n_0 <= m_d L^(dj), n_i <= 4d L^(d(j-i)), noise moment z(lambda(1-w/d))/z(lambda) <= R_G^(2w/d) <= R_G^w. Correct.
- (8): k_j e^(w lambda q/d) <= 1/z(lambda_j) since w/d <= 1; |E| <= 4|S|. Correct; the supremum is inside the integral over the earlier variables.

### F5. Explicit second step, 4D (main claims 2 and 3). HOLDS
All arithmetic redone exactly (S1):
- h_2 = 1/41472: u_1 <= 1/144 + 60/144^2 = 17/1728 < 1/100; u_2 <= 1/144 + 15/144^2 + 60(17/1728)^2 < 0.01375 and 0.01375^2 < 2/10^4. The bootstrap with noise uses b C = 15 for r_1 and C = 60 for r_2. Correct.
- n_0 = 4048 (box 8x8x4x4) and 148 (box 4x4x2x2): exact face counts.
- Hard, beta >= 2^29: gain 2^29/3981312 > 128 (3981312 = 41472 x 96); bare cost (3/4) log2 (4048/24) < 89. Margin about 44 per face before COUNT. HOLDS.
- Soft, beta >= 2^31: t_2 <= 6/(5 beta); earlier noise < 12; z(u)^(-1) <= (3 pi^3 e^(1/2)/8)(1+u)^(3/2) < 19.2 (1+u)^(3/2), so 24 is safe; 4 log24 + 6 log(256 beta^2) < 308; (5/6) 512 > 415. Slope check holds. HOLDS.
- log 2 < 7/10 from four terms of e^(7/10): exact (2.00216... > 2).
- Rooted sum: e^4 > 20 gives e^(-5) < 1/(20e) <= 19^19/20^20. At x = 19^19/20^20 the 20-ary tree series G = x(1+G)^20 has G = 1/19 (exact). COUNT itself is CITED (row 1801, checked by row 1806). Face-graph degree 20 (4D), 28 (5D): correct.
- Twins: U(1) passes with R_G = 2 and z^(-1) <= pi e^(1/2)(1+u)^(1/2) (both smaller costs). K7 mixed weight: J = exp(beta_A(chi_Ad/3 - 1)) is of positive type (Schur product of a Gram kernel), so J (R W_u - W_(u/2)) is of positive type. HOLDS. At K7 the bound is not small, as the file says.

### F6. Neutral ensemble (main claim 4). HOLDS
- I reconstructed the directional step. For transfer direction mu, the signs on planes through mu sit on the closing seam and act as one unitary centre flip; the other signs are mu-independent and enter a positive magnetic multiplier. Positive layers, eigenvalue order (0 <= A <= cB gives ||A||_N <= c||B||_N) and trace Holder with the unitary give the factor R_G per marked face times a trace that is an electric-twisted partition function in direction 0, bounded by Z_+. The neutral sum costs one factor 2^(d-1) = 8 (4D), 16 (5D); 3 log 2 per marked face. Correct.
- All 4D numerical tests survive this cost and the tube cost (S1): soft margin with the file's rounded bounds is (5/6)512 - 420 = 6.67 >= 6.
- Single U(1) sector example: nine angles summing to an odd multiple of pi force |theta| >= pi/9 and q > 10^(-4) (exact). SU(2): i j i^(-1) j^(-1) = -1 (quaternions), so all signed plaquettes can be flat. Correct.
- Periods check (terminal period 1 or 2 by lifts): the multiplicity argument per labelled corner and orientation is sound. HOLDS (compressed, but no gap found).

### F7. Exponential rates at step two. HOLDS
Exact (S1): 2^22 > 3981312; 3 x 2^29/2^24 = 96 > 89 + 3 log2; 2^31/3981312 > 536; 5 x 536/6 - 420 > 16 = 2^31/2^27; slopes hold.

### F8. Fixed positive shares fail, (9)-(10). HOLDS (claimed failure confirmed)
- The coherent field: I checked every 01 plaquette, including both seams, has phase phi; the closing needs n^2 phi = 2 pi, true for n = 16R, phi = pi/(128 R^2). Contours differ from straight links by e^(i phi_i A(t)); range L(L-1) phi_i < pi, so the mean is nonzero and the polar link is straight times a direction-only phase. Hence q(V_j,P) = 1 - cos alpha > 2/128^2 > 10^(-4), while every earlier face has q <= (pi/512)^2/2 < 10^(-4) (exact enclosures with 333/106 < pi < 355/113).
- c_(d,s): Delta x = -s x on S^s and integration by parts give s E x = k E(1-x^2) <= 2k(1 - E x). Values 1/5, 1/13, 3/19 exact. Jensen gives (10).
- Consistency check (different route): (10) defeats fixed shares only for beta < 2 c R^4/alpha^2 < 664 R^4, and (12) succeeds for beta >= 2^25 R^4. The two results do not conflict.
- K7 twin: conditional density >= e^(-D), E s(q) >= beta_F e^(-D) (Haar mean of q is 1), s(q) <= (beta_F + 8 beta_A/3) q. Correct.

### F9. Worst-exterior conditional bound fails. HOLDS (claimed failure confirmed)
- Full support: the lift (internal links one, crossings v_c) makes every contour v_c; the derivative L^(1-d) x isometry is right (L of L^d offsets use one straight crossing).
- 1x2 rectangle: |1+AB| < eta gives |B + A^(-1)| < eta and q(A) + q(B) > 2 - eta, so one face is bad in every filling. Conditional probability >= 1/2 for one face. Correct.
- Flat exterior: the -1 sheet of direction-1 links at x_1 = 0 makes only the two end 01 sheets negative; 12, 13 faces see two flipped links and stay flat. The omitted common link gives perimeter -1. Correct.

### F10. Raw hard constraint (fixed pivot) diverges. HOLDS
- H = (m-1)h, |Im H| = 7 sin gamma = 1: the real ray is tangent to the unit sphere about H; the contact point is g = -i; the neighbour face has q = 1 + 1/7. Radial projection density r^s/|v.g| with v.g = +-sqrt(D) diverges at D = 0. Perturbation keeps a fold. Correct. 5D m = 16, U(1) s = 1: correct.

### F11. Five-crossing chart and the hard density test at 2^35 (main claim 6). HOLDS, scope: on the chart D only
- T_a = (O_0+O_1)/2; parallelogram law gives |T_a x|^2 = 1 - |O_0x - O_1x|^2/4. The two paths differ by strips of at most d-1 internal faces at each end, so ||O_0 - O_1|| <= 2(d-1) max f. Least singular value < 1/2 forces q > 3/(8(d-1)^2) = 1/24 (4D), 3/128 (5D). Main claim 7 HOLDS.
- Sufficient chart condition: at most 2d+1 internal factors per contour (d + 1 + d). Correct.
- Density K = 20 m^4: |FT of S^3 Haar| <= 4/(pi|xi|) <= 2/|xi| (one integration by parts of (2/pi)sqrt(1-x^2)); with sigma_min >= 1/2 the bound is min(1, 4/|xi|)^5; the integral is 2 pi^2 x 320, giving 40/pi^2; radial integration to radius m gives 20 m^4. Exact (S1).
- Two-level bookkeeping: selected level-1 crossings are internal to no level-2 block, so all T matrices and the chart event depend only on stored data; disjoint crossing sets give independence under product Haar; J = 24[1+2(d-1)beta]^(3/2) is the tilted one-link density bound. Total factor (K^6 J^25)^|E|, so 24 log K + 100 log J per face. Correct.
- Exact (S1): at 2^35, gain 8630.2 > 8192, cost < 4612.4 < 4800, slope 150/beta below the gain slope. 5D at 2^40: gain > 13153, cost < 5421 (with the exact 5D count n_0 = 26176). HOLDS.
- Scope note (not a math error in the file): the 2^35 bound covers B_S intersected with the chart D. The complement of the matrix tests is open, as the file says. The row-1863 RESULT line in FINISH ("the hard density test holds at beta >= 2^35") omits this scope; it should say "on the five-crossing chart".
- U(1) stronger twin: the common rotation of a macroface's crossings moves exactly one terminal bond; only 2(d-1)R^(d-2) rim plaquettes feel it. Exact (S1): bare < 58.46 < 60, 4 log J_1 < 55.98 < 58; true margin about 18. HOLDS with arbitrary internal links.

### F12. Raw soft kernel (11) and the tube. HOLDS
- I rederived the tube bound independently: for A in SU(2) and a Hermitian unit displacement of length r, Re (1/2)tr(e^(-iY)A) = cosh r Re(1/2 tr A), so |kernel| = e^(lambda(cosh r - 1)) e^(-lambda q cosh r)/z <= e^(lambda(cosh r -1)) k. (11) is the case q = 0. Monotone covariance for the noise ball is right. With lambda = 250 beta^2 the raw supremum diverges. Correct.
- Tube cost 4 lambda(cosh r - 1) <= 1000 beta/2^38 < 8 at 2^31 (exact). Main claim 3 includes the tube: HOLDS.

### F13. Runs of logarithmic length (12)-(13) (main claim 5). HOLDS
Exact (S1): 204800 x 96 = 19660800; 2^25/19660800 > 17/10; (3/4) log 2 < 21/40; j = 1 margin > 6. Soft: t_j <= 6/(5 beta) since j <= beta; noise sum <= (16/15)16^j; bare plus noise coefficient < 3/5; half gain at 2^26 16^j exceeds (3/5)16^j; at 2^35 the second half is 728.18 > 720 and the costs are < 470.22 < 480; slope check holds. 5D: hard run, noise sum (20/31)32^j, coefficient < 1/2, other half 685.07 > 680 > costs 362.6 at 2^37. Rates e^(-beta|S|/2^26) (hard) and e^(-beta|S|/2^28) (soft): HOLD. The 5D soft run is claimed only for the real bound (8); correct, since the 4D tube radius would cost 500 per face at 2^37 in 5D.

### F14. Link-sign bound (14). HOLDS
Every contour holds exactly one crossing, so flipping a macroface's crossings flips exactly one terminal bond (also the fallback). Rim count 2(d-1)R^(d-2), change <= 2 beta_F each, adjoint unchanged. The involution gives P(q >= 1) >= 1/(1 + e^X). K7: X = 18 R^2 (4D), 16 beta_F R^3 (5D). Exact.

### F15. One-step class (15)-(16). HOLDS
h_1 = 1/25088 (exact, 1/112 + 60/112^2 < 7/500); y >= 100352(148K + 144) exact; K = (3/4) log 2. (16): q(V) <= 4 t A/a^2 in both cases; interpolation phi(L^(-dj) u) <= L^(-dj) phi(u) by convexity with phi(0) = 0. Correct. (17) is ARGUED and the grouped return is GUESSED; both are labelled correctly and I did not check them as proofs.

### F16. Ladder readings
U(1), 5D SU(2) and K7 rows of the ladder table agree with the body (F2, F5, F11, F13, F14). The U(1) row correctly claims a chart-free density bound; the 5D row claims no tube; the K7 row claims no smallness.

### F17. Stale citation and provenance
- Stale citation (not a math error): line 309 cites the strong endpoint 88/201. The checked strong endpoint is now 0.50212 (row 1854, check row 1865).
- Line 309 says no numerical discharge is claimed. The finite arithmetic of the file is now discharged exactly by script S1 below (104 checks, all PASS). The hand proofs have no Lean certificate.

### Scripts
S1 (exact; run as `python3 -I exact.py`; output ends `ALL PASS 104`):

<details><summary>exact.py</summary>

```python
from fractions import Fraction as F
from itertools import product
from math import comb
ok=[]
def chk(name,cond):
    ok.append((name,bool(cond))); print(("PASS " if cond else "FAIL ")+name)
def fact(n):
    r=1
    for k in range(2,n+1): r*=k
    return r
def explow(x,N=40):   # lower bound of e^x, x>=0 rational
    return sum(x**k/fact(k) for k in range(N+1))
# rigorous constants
E_UP=sum(F(1,fact(k)) for k in range(11))+F(1,fact(10)*10)
chk("e < 2.7183", E_UP < F(27183,10000))
LN2=F(6932,10000); chk("log2 < 0.6932", explow(LN2) > 2)
chk("log2 < 7/10", explow(F(7,10),3) > 2)   # first four terms
LN3=F(11,10); chk("log3<1.1", explow(LN3)>3)
LN5=F(161,100); chk("log5<1.61", explow(LN5)>5)
LN7=F(195,100); chk("log7<1.95", explow(LN7)>7)
PI_UP=F(355,113); PI_LO=F(333,106)  # standard rational bounds of pi
SQE_UP=F(16488,10000); chk("e^(1/2)<1.6488", SQE_UP**2 > E_UP)
LNPI=F(1145,1000); chk("log pi<1.145", explow(LNPI) > PI_UP)
LN24=3*LN2+LN3
# --- (2): C_{d,L}, ribbon coefficient by enumeration
def C(d,L): return 5*(d-1)*(L-1)*(L+(d-2)*(L-1))
chk("C_{4,2}=60", C(4,2)==60); chk("C_{5,2}=100", C(5,2)==100)
for d,L in [(4,2),(4,3),(5,2),(3,3)]:
    mu,nu=0,1
    for (mu,nu) in [(0,1),(1,0),(2,1),(0,3 if d>3 else 2)]:
        s=F(0)
        for t in product(range(L),repeat=d):
            A=L*sum(t[r] for r in range(d) if r!=mu)
            s+=A*(1 if t[nu]>0 else 0)
        s/=L**d
        chk(f"E[A_mu 1(t_nu>0)] formula d={d} L={L} mu={mu} nu={nu}", s==F((L-1)*(L+(d-2)*(L-1)),2))
# ribbon multiplicity: brute force on a coarse torus of side 3
def ribbon_faces(y,t,mu,d,L,n):
    x=list(y); faces=[]
    for rho in range(d):
        for k in range(t[rho]):
            if rho!=mu:
                for s in range(L):
                    base=list(x); base[mu]=(base[mu]+s)%n
                    faces.append((tuple(base),tuple(sorted((mu,rho)))))
            x[rho]=(x[rho]+1)%n
    return faces
for d,L in [(4,2),(3,3)]:
    n=3*L; worst=0; coef={}
    for t in product(range(L),repeat=d):
        for mu in range(d):
            A=L*sum(t[r] for r in range(d) if r!=mu)
            cnt={}
            for y in product(range(0,n,L),repeat=d):
                fs=ribbon_faces(y,t,mu,d,L,n)
                assert len(fs)==A
                for f in fs: cnt[f]=cnt.get(f,0)+1
            worst=max(worst,max(cnt.values()) if cnt else 0)
            for f,c in cnt.items():
                coef[f]=coef.get(f,0)+F(c*A,L**d)
    bound=(L-1)*(L+(d-2)*(L-1))  # two link directions x (1/2)(...)
    chk(f"ribbon: each face in <=1 mu-ribbon per t (d={d},L={L})", worst==1)
    chk(f"ribbon coefficient sum_c v_c <= {bound} sum f^2 (d={d},L={L}), max={max(coef.values())}", max(coef.values())<=bound)
# --- (3),(4) constants
def hconst(d,L,eps2):
    b=F(1,L**(d-2)); a=(1-b)/(4*C(d,L)); return a, min(eps2/2,a*a)/2
eps2=F(1,10000)
a4,h4=hconst(4,2,eps2); a5,h5=hconst(5,2,eps2)
chk("a_4=1/320,h_4=1/204800",a4==F(1,320) and h4==F(1,204800))
chk("h_5=49/20480000",h5==F(49,20480000))
# h_2 bootstrap
U0=F(1,144); u1=U0+60*U0**2
chk("u1=17/1728<1/100", u1==F(17,1728) and u1<F(1,100))
u2=U0+15*U0**2+60*u1**2
chk("u2<7/1000+3/4000+6/1000", u2 < F(7,1000)+F(3,4000)+F(6,1000))
chk("u2^2 < 2/10^4 (u2<sqrt2/100)", u2**2 < F(2,10000)); chk("u1^2<2/10^4",u1**2<F(2,10000))
chk("2*144^2=41472", 2*144**2==41472)
u1b=F(1,112)+F(60,112**2); chk("h_1: 1/112+60/112^2<7/500 and (7/500)^2<2e-4", u1b<F(7,500) and F(7,500)**2<F(2,10000))
chk("2*112^2=25088 and 4*25088=100352", 2*112**2==25088 and 4*25088==100352)
# --- face counts in boxes
def faces_in_box(sides):
    d=len(sides); tot=0
    for a in range(d):
        for b in range(a+1,d):
            p=1
            for c in range(d): p*= (sides[c]-1) if c in (a,b) else sides[c]
            tot+=p
    return tot
chk("n0 depth2 4D=4048", faces_in_box([8,8,4,4])==4048)
chk("n0 depth1 4D=148", faces_in_box([4,4,2,2])==148)
n0_5=faces_in_box([8,8,4,4,4]); print("n0 depth2 5D =",n0_5)
md4=24; md5=40
# --- two hard steps, 4D, beta=2^29
den=41472*4*24; chk("41472*96=3981312", den==3981312)
chk("2^29/3981312>128", F(2**29,den)>128)
bare4=F(3,2)*LN2*F(2,4)*F(4048,24)
chk("bare cost 4D depth2 < 89 (with log2<7/10 too)", F(3,4)*F(7,10)*F(4048,24)<89 and bare4<89)
chk("hard: -gain+bare+3log2 <= -6 at 2^29", -F(2**29,den)+bare4+3*LN2 <= -6)
# --- two soft steps
t2fac=lambda beta: 1+F(48,250*beta)
chk("t2<=6/(5beta) for beta>=1", t2fac(1)<=F(6,5))
noise1=F(3,2)*LN2*F(256,24); chk("earlier noise cost<12", F(3,2)*F(7,10)*F(256,24)<12)
zc=3*PI_UP**3*SQE_UP/8; chk("3 pi^3 e^(1/2)/8 < 24 (value<%s)"%float(zc), zc<24)
beta=2**31
term=4*LN24+6*(8+62)*LN2   # 4log24+6log(256 beta^2)
chk("terminal cost<308 at 2^31", term<308 and 4*(3*F(7,10)+LN3)+6*70*F(7,10)<308)
chk("2^31/3981312>512", F(beta,den)>512)
gain_soft=F(5,6)*F(beta,den)
chk("soft: (5/6)512 > 89+12+308+6", F(5,6)*512>89+12+308+6)
tube=F(1000*beta,2**38); chk("tube cost<8 at 2^31", tube<8)
chk("soft+tube+neutral: (5/6)512 > 89+12+308+8+3+6? (claimed 'by six')", F(5,6)*512-(89+12+308+8+3) > 6)
chk("soft slope: 5/(6*3981312)-1000/2^38 > 12/2^31", F(5,6*den)-F(1000,2**38) > F(12,beta))
# rooted sum
e5_low=explow(F(5)); chk("e^-5<(20e)^-1 i.e. e^4>20", explow(F(4))>20)
x=F(19**19,20**20); chk("(20e)^-1 <= 19^19/20^20", 1/(20*E_UP) <= x)
# generating fn value at x: G=x(1+G)^19 with G=1/19 ; F=x(1+G)^20
G=F(1,19); chk("COUNT: G=x(1+G)^20 has G=1/19 at x=19^19/20^20 (20-ary tree count)", x*(1+G)**20==G)
# --- exponential rates at step two
chk("hard rate: 2^22>3981312 and 3*2^29/2^24>=96>89+3log2", 2**22>den and 3*2**29//2**24>=96 and 96>89+3*LN2)
chk("soft rate: 2^31/3981312>536 and 5*536/6-420 > 2^31/2^27", F(beta,den)>536 and F(5*536,6)-420>F(beta,2**27))
chk("soft rate slope", F(5,6*den) > F(12,beta)+F(1000,2**38)+F(1,2**27))
# --- coherent field
al_lo=PI_LO/128; al_up=PI_UP/128
chk("1-cos(alpha) >= alpha^2/2-alpha^4/24 > 2/128^2 > 1e-4", al_lo**2/2-al_lo**4/24 > F(2,128**2) and F(2,128**2)>F(1,10000))
chk("earlier faces (pi/512)^2/2<1e-4", (PI_UP/512)**2/2 < F(1,10000))
chk("n^2 phi=2pi: (16R)^2*(pi/128)/R^2=2pi", F(256,128)==2)
chk("L(L-1)|phi_i|<pi for i<=j-1 (phi_{j-1}=alpha/4)", 2*al_up/4 < PI_LO)
# c_{d,s}
for (d,s,val) in [(4,3,F(1,5)),(4,1,F(1,13)),(5,3,F(3,19))]:
    chk(f"c_(d={d},s={s})={val}", F(s,s+4*(d-1))==val)
# consistency of (10) failure range with (12) success range: 2c/alpha^2 < 2^25
chk("(10) failure only below beta=2c R^4/alpha^2 < 2^25 R^4 (consistent with (12))", 2*F(1,5)/al_lo**2 < 2**25)
# U(1) pi/9
x9=PI_LO/9; chk("1-cos(pi/9)>1e-4", x9**2/2-x9**4/24>F(1,10000))
# --- chart: 3/(8(d-1)^2)
chk("3/72=1/24, 3/128", F(3,8*9)==F(1,24) and F(3,8*16)==F(3,128))
# Fourier constant
chk("(2pi)^-4 * 2pi^2 * 4^4*(1/4+1) = 40/pi^2 (pi-free part: 2*256*5/4/16=40)", F(2*256,16)*F(5,4)==40)
chk("int_0^4 r^3 + int_4^inf 4^5 r^-2 = 64+256 = 4^4(1/4+1)", 64+256==256*F(5,4))
chk("K = 2pi^2*(40/pi^2)*m^4/4 = 20 m^4", 2*40*F(1,4)==20)
# --- hard density 4D at 2^35
b35=2**35
chk("gain>8192 at 2^35", F(b35,den)>8192)
LNK=LN5+14*LN2   # log(20*8^4)=log(5*2^14)
LNJ=LN24+F(3,2)*(LN7+35*LN2)  # log(24(1+6b)^{3/2}) <= log24+1.5 log(7b)
cost35=89+24*LNK+100*LNJ+3*LN2
print("4D density cost at 2^35 <", float(cost35), " gain >", float(F(b35,den)))
chk("4D density cost<4800", cost35<4800)
chk("4D density: gain-cost>=6", F(b35,den)-cost35>=6)
chk("slope 150/2^35 < 1/3981312", F(150,b35)<F(1,den))
# 5D at 2^40
b40=2**40
gain5=h5*b40/(5*40)   # hard: t=1/beta
LNK5=LN5+18*LN2   # 20*16^4=5*2^18
LNJ5=LN24+F(3,2)*(LN3+LN3+40*LN2)  # 1+8b <= 9b
bare5=F(2,5)*F(3,2)*LN2*F(n0_5,40)
cost5=bare5+24*LNK5+100*LNJ5+4*LN2
print("5D density: gain >",float(gain5)," cost <",float(cost5))
chk("5D gain>12000", gain5>12000); chk("5D cost<6000", cost5<6000)
# U(1) stronger twin at 2^29, R=4
lnJ1=LNPI+F(1,2)+F(1,2)*(LN2+2*LN7+29*LN2)  # log(1+96b) <= log(98b), b=2^29
uc=LN2*F(4048,48)
print("U(1): 4logJ1<",float(4*lnJ1)," bare<",float(uc))
chk("U(1) bare cost <60", uc<60); chk("U(1) 4log J1<58", 4*lnJ1<58)
chk("U(1): 128-60-58-3 >= 6 and true gain - costs >= 6", 128-60-58-3>=6 and F(2**29,den)-uc-4*lnJ1-3*LN2>=6)
# --- (12)
chk("2^25/19660800 > 17/10", F(2**25,19660800)>F(17,10))
chk("204800*96=19660800", 204800*96==19660800)
chk("(3/4)log2 < 21/40", F(3,4)*LN2<F(21,40))
chk("(12) j=1: (17/10-21/40)*16 - 3log2 >= 6", (F(17,10)-F(21,40))*16-3*LN2>=6)
# --- (13)
chk("t_j: 24/250<1/5", F(24,250)<F(1,5))
chk("noise sum 16*sum_{k<j}16^k <= (16/15)16^j (j=1..8)", all(16*sum(16**k for k in range(1,j))<=F(16,15)*16**j for j in range(1,9)))
cb=F(1,2)*F(3,2)*LN2 + F(3,2)*LN2*F(16,15)/24
chk("bare+noise coefficient < 3/5", cb<F(3,5))
half=lambda beta: F(5*beta,12*19660800)
chk("(13): half gain at 2^26*16^j >= (3/5)16^j", half(2**26)>F(3,5))
costh=4*LN24+6*(8+70)*LN2+F(1000*2**35,2**38)+3*LN2+6
print("(13) second half at 2^35:",float(half(b35))," costs <",float(costh))
chk("(13): half gain at 2^35 > 720 > 480 > costs", half(b35)>720 and costh<480)
chk("(13) slope", F(12,b35)+F(1000,2**38) < F(5,12*19660800))
# 5D (12),(13)
g5=lambda beta: h5*beta/(5*40)
chk("5D hard run: gain at 2^29 32^j >= cost+6 for j>=1", all(g5(2**29*32**j) - F(2,5)*F(3,2)*LN2*32**j - 4*LN2 >= 6 for j in range(1,6)))
chk("5D noise sum 20*sum_{k<j}32^k <= (20/31)32^j", all(20*sum(32**k for k in range(1,j))<=F(20,31)*32**j for j in range(1,9)))
cb5=F(2,5)*F(3,2)*LN2 + F(3,2)*LN2*F(20,31)/40
chk("5D bare+noise coefficient < 1/2", cb5<F(1,2))
half5=lambda beta: F(5,12*200)*h5*beta
chk("5D half gain at 2^29*32^j >= (1/2)32^j", half5(2**29)>=F(1,2))
c5t=4*LN24+6*(8+74)*LN2+4*LN2+6
print("5D soft other half at 2^37:",float(half5(2**37))," costs<",float(c5t))
chk("5D other half >680 > costs", half5(2**37)>680 and c5t<680)
# rates for runs
chk("hard run rate: 1/19660800-1/2^26 > 1/2^25", F(1,19660800)-F(1,2**26)>F(1,2**25))
chk("hard run rate: 16^j(1-21/40) >= 3log2", 16*(1-F(21,40))>=3*LN2)
chk("soft run rate: half-costs>240>128", half(b35)-costh>240)
chk("soft run slope", F(12,b35)+F(1000,2**38)+F(1,2**28) < F(5,12*19660800))
# (14) K7 exponent
chk("K7 4D exponent 4*3*(3/2)=18", 4*3*F(3,2)==18); chk("5D exponent 4*4=16",4*4==16)
# (15): K=3log2/4
chk("(6) at d=4: (2/4)(3/2)=3/4", F(2,4)*F(3,2)==F(3,4))
# tangent example q = 1 + sin(gamma), sin gamma=1/(m-1)
print("tangent: q(face)=1+1/(m-1); m=8 ->", 1+F(1,7))
print("ALL PASS" if all(c for _,c in ok) else "SOME FAIL", len(ok))
```

</details>

S2 (float guide only, not a proof step): quaternion arithmetic on a 6^4 torus, L = 2. It builds the polar block map, then computes max over coarse faces of f_MU - (Df) - r and the ratio sum r/(60 sum f^2). Results: max <= 0 in every run (random sigma 0.01 to 2; gauge-rotated near-flat sigma 0.001 to 0.3; constant curvature 2 pi k/36); ratio <= 0.012. No violation.

## Verdict table

| Item | Verdict |
|---|---|
| (1)-(2) polar curvature | HOLDS |
| (3)-(4) hard bootstrap, every depth | HOLDS |
| (5) soft kernel payment | HOLDS |
| (6) constants R_G; (7)-(8) | HOLDS (half-coupling comparison CITED) |
| Two hard steps, rooted bound, beta >= 2^29 | HOLDS |
| Two soft steps, (8) with tube, beta >= 2^31 | HOLDS |
| Neutral sum | HOLDS |
| Exponential rates at step two | HOLDS |
| (9)-(10) fixed shares fail | HOLDS |
| Worst-exterior conditional bound fails | HOLDS |
| Fixed-pivot hard constraint diverges | HOLDS |
| Hard density test, beta >= 2^35 (5D 2^40) | HOLDS on the five-crossing chart only (as the file says; FINISH row 1863 omits the scope) |
| Failed matrix test forces q > 1/24 | HOLDS |
| U(1) chart-free density twin | HOLDS |
| (11) raw soft kernel; tube bound | HOLDS |
| (12)-(13) logarithmic runs, 4D and 5D | HOLDS |
| (14) link-sign bound | HOLDS |
| (15)-(16) one-step class | HOLDS |
| (17), GUESSED grouped return | not checked as proofs (ARGUED/GUESSED, correctly labelled) |
| U(1), 5D, K7 readings | agree with the main claims |
| Band citation 88/201 | stale citation: now 0.50212 (row 1854) |

Status: DONE. Checker: Claude Opus 5.5 (cross-provider to the gpt-6.2-astra author). Hand re-derivation of every PROVED step and both claimed failures, plus exact rational recomputation of all finite constants.

VERDICT: HOLDS - every PROVED item and both claimed failures re-derive by hand and all 104 exact rational checks pass; the only notes are the chart scope of the 2^35 density test (stated in the file, missing from the FINISH summary) and the stale strong-endpoint citation 88/201 (now 0.50212).
