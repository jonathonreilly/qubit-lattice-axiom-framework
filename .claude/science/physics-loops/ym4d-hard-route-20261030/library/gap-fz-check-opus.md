# gap-fz-astra62 check (Claude Opus 5.5, cross-provider)

Sources read in full: library/gap-fz-astra62.md (218 lines), library/gap-walks-push-astra62.md (153 lines), library/gap-sfsheet-repair-astra62.md lines 60-208, FINISH rows 2116-2119 (first 1500 chars each), YM4_sketch_500.tex lines 1140-1380.

## Q1 (complex coefficients through modulus bounds) -- in progress notes
- SA 1160-1163: "Give each X a complex activity z_X"; theorem at 1310-1347 proves Z=e^L != 0 under the criterion sum_{Y not~ X}|z_Y|e^{a_Y} <= a_X with a_X >= 0 real. Complex activities explicitly allowed.
- Row 2116 (sfsheet-repair 88-100): the conditional bound is on the modulus of the fixed-colouring integral I(k) (traces of modulus <= 2, Cauchy-Schwarz), then Haar over unselected links preserves it. No z appears.
- Row 2118 (walks-push 73): centre-parity: g_e -> -g_e gives I(k)=0 unless the mark of k is zero. The mark is a function of k only, so this is a statement about I(k), z-independent.
- Row 2118 line 143: "The comparison bounds absolute values at each fixed colouring." Coupling enters only through y=beta/4 and the per-face discount in the final comparison (lines 131-137).
- Further z-dependence audit of row 2118 lines 105-137: x=9/50, S, Z_s, Z_u, H, D, s, u_*, a, b and the planted mass 73/10000 are all coupling-free. The only coupling-dependent inputs are y<=x and the per-distinct-face factor in the final comparison (lines 131-137). Plaquette signs enter as sign^{k_p} (line 143), i.e. modulus-only. The injection/exploration uses the positive majorant weights w(l)=4x^{|l|}, never the activity.
- Polymer identity: e^{zu}=A_1(z)(1+sum_k b_k(z) chi_k) holds for complex z (c_k(z)=int e^{zu}chi_k entire, b_k=c_k/c_0 where A_1!=0). Product over plaquettes, Haar integral factorises over link-connected components, so Z=A_1^P Xi with Xi a finite polymer system (link-disjoint compatibility), complex activities phi(Gamma)=sum_k I(k) prod b_{k_p}, |phi|<=sum_k |I(k)| prod |b_{k_p}|. KP criterion: sum over Y sharing a link with X <= |E(X)|*73/10000 < a|E(X)|.
- Q1: HOLDS.

## Q2
- d_k=b_k k!/2^k with b_k=(k+1)I_{k+1}/I_1, I_n(z)=(z/2)^n A_n(z)/n!: b_k=(z/2)^k A_{k+1}/(k! A_1), so d_k=(z/4)^k A_{k+1}/A_1. Correct identity of meromorphic functions.
- |A_{k+1}(z)|<=A_{k+1}(|z|) (coefficients positive in z^2/4); coefficient n!/(j!(n+j)!)=1/(j!(n+1)...(n+j)) decreases in n, so A_{k+1}(u0)<=A_2(u0) for k>=1. Bound HOLDS.
- Bookkeeping: prod over F distinct faces of |d_{k_p}| <= y^K rho^F, rho=A_2(u0)/|A_1(z)|; charges e^{(c+s)E_s+(c+u_*)E_u}<=e^{LF} using E_s,E_u<=F (z-free Haar fact); L=2c+s+u_*=77/2000 (exact). Then y^{K-F}(y rho e^L)^F<=x^K needs only K>=F, y<=x, y rho e^L<=x. rho>1 is harmless. HOLDS.

## Q3 (exact rationals: ym4d-fz-check/chk2.py; Bessel cross-check by Haar quadrature (2/pi)int e^{z cos th}sin^2 th, a different data path from the series)
- Normalisations: [z^2]A_1=1/8 (=M_2/2, M_2=1/4); quadrature A_1(0.7)=1.0625133650771 equals series; quadrature int e^{zu}2u dg = z A_2/2 equals series (so b_1=(z/2)A_2/A_1).
- Disc: t<1/10; A_2<=1+(t/3)/(1-t/8)=245/237 at t=1/10 (later term ratios t/15,... <= t/8); |A_1(z)|>=2-A_1(u0)>=1-(t/2)/(1-t/6)=56/59. Price (63/400)(245/237)(59/56)=8673/50560=0.1715388<172/1000<17307/100000. HOLDS.
- Slab: U^2/4<1/8, A_2<=197/189 exact. Re A_1(z)=int e^{xu}cos(vu)>= (1-h^2/2)A_1(x) (|u|<=1, Haar positive). x^2>=w=u0^2-h^2, A_1 even and increasing in x^2, [x^4]A_1=1/192. u0 f'(u0) at U = 0.1298 < 1 <= f, so u0/f increasing. w(U)=124509/250000>249/500, w^2>6/25, f(U)>2127/2000, (4999/5000)(2127/2000)>1063/1000. Price 69541/401814 = 0.17306764 < 0.17307; cross-product difference 94898 (exact). HOLDS (tight: relative margin ~1.4e-5).
- e^{-L}>=1-L so beating x(1-L)=17307/100000 suffices. y<=353/2000<9/50.
- Float diagnostics (not proof): max price on |z|=63/100 is 0.171125; on the slab arc |z|=353/500, |Im z|<=1/50 is 0.172962; target x e^{-L}=0.173202. Real ceiling of this comparison (solve (b/4)A_2/A_1 = x e^{-L}) ~ 0.707092; exact real price at 7/10 = 0.171533 (matches row 2119's r_1).
- Q3: HOLDS.

## Q4
- Real beta in [-353/500,353/500] lies in the slab; sign flips are modulus-only. So full KP with a=3/400, b=1/1000, edge-rooted sum <73/10000, holds at every real |beta|<=353/500, every sign assignment, same family. HOLDS.
- What is new beyond 2116-2119: NOT the slack 73/10000<3/400 (unused; the rooted mass is unchanged). The new content is only the final scalar comparison at fixed x=9/50: row 2118 used A_1>=1+t/2 (giving 69/400 at 7/10, line 137); the new note uses three series terms and the cos(vu) bound, giving price <17307/100000 up to |z|=353/500 in the slab. The walk/Haar majorant is reused verbatim. The note's phrase "positive headroom in the checked walk estimate" (line 212) should read "headroom in the final scalar comparison r_1 e^L <= x".
- Consumers of row 2119 item (6) (clustering, Theorem S seed, cubic defect) were not rechecked here; they transfer only insofar as they use KP with these constants.

## Q5 Lemma A (gap-fz lines 20-60), with panel-fable-2142.md lines 28-55, CubicSeed.lean 143-167, Wilson.lean 120-161
- Step 1: k-th derivative = sum of joint cumulants over ordered tuples; disjoint-link groups are Haar-independent so the cumulant vanishes; spanning-tree lift gives coordinate span <= #distinct faces <= k; k<=N-1 gives injective projection on lifted vertices, hence identical link/face identifications and identical Haar joint laws; rooted count 6N^4 vs 6(qN)^4. Phi=q^4 g_N - g_{qN}=O(z^N). HOLDS (the proof then uses only order N-1, which is weaker and valid).
- Lean: action = (sum over oriented faces of (1-faceTrace))/2 = sum over unoriented faces; partition = e^{-beta P}Z, P=6 vol; the beta P terms cancel in q^4 log Z_N - log Z_{qN}. HOLDS.
- Step 2: |Z(z)|<=Z(Re z)<=e^{P|Re z|}<=e^{6N^4 B}. HOLDS.
- Step 3: Re h<=A iff |h|<=|2A-h|; Schwarz gives |h|<=2A r/(1-r); defect <= q^4*12N^4Br/(1-r)+12(qN)^4Br/(1-r)=24(qN)^4 B r/(1-r). HOLDS.
- Step 4: max principle on Phi/w^{N-1}, r=(1+rho)/2 gives 24(qN)^4 B (1+rho)/(1-rho) (2rho/(1+rho))^{N-1}. HOLDS.
- (1): lower bound by subordination to the strip (tanh(cz), c=pi/(4delta)). Upper bound: |tanh(a+ib)|<tanh(cl) iff cos2b>cosh2a/cosh2cl (re-derived); cosh u/cosh v>=e^{u-v} for u<=v gives >= e^{-(pi/2)(1-s)} for every t (min(t,beta0-t)<=t); >=s^2 via -log s>=1-s; cos((pi/2)sqrt(1-s^2))<=s^2 via concavity of sin on [0,pi/4] (equality at the endpoint, re-derived). Schwarz-Pick gives |psi'|/(1-|psi|^2)<=c coth(cl); integral = 2 log(sinh(c(delta+beta0/2))/sinh(c delta)); exponentiating gives (1). HOLDS.
- Threshold: H<=(13/10)^4(11/4)^8(7/8)=8174.16<8192 (exact); e<=87/32<11/4; e^{3/2}>13/3, e^{-1/7}<7/8; N=786432<2^20, 24*6/5<2^5, (N-1)/8192>95, (8/3)^5>2^7. Bound <2^{-3}<255/81. Monotone beyond since N>4H. HOLDS (true H~6543; float log2 of bound at N is about -45.5).
- Application at beta0=141/200, delta=1/1000: valid qualitatively ("sufficiently large even N"), but H~e^{pi*141/200/(2/1000)}~e^{1107}, so N_1 is astronomically large; with the 3/500 stadium about [0,7/10] H~e^{183}. Not a defect of the lemma; note the scale.
- Q5: HOLDS.

VERDICT: 1 HOLDS (walk/Haar majorant is z-free and modulus-only; SA theorem allows complex activities); 2 HOLDS; 3 HOLDS (both certificates exact, slab margin 94898/(401814*10^5)); 4 HOLDS: full KP (a=3/400, b=1/1000, rooted sum <73/10000) at every real |beta|<=353/500, all signs, all-even periods >=6; new content is only the sharper scalar comparison (A_1 lower bound), not the 73/10000<3/400 slack; consumers not rechecked; 5 HOLDS. Certified real strong endpoint: 353/500 on that family.
