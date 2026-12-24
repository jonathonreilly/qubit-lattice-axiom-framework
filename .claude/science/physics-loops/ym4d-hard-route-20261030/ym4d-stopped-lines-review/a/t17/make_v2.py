p='work/t17/curl-floor.md'; s=open('work/t17/curl-floor-v1.md',encoding='utf-8').read()
def rep(x,y,n=1):
    global s
    c=s.count(x); assert c==n,(c,x[:100]); s=s.replace(x,y)

rep("""# A gapless phase keeps a definite curl signal at every late separation (November family)

Hand proof, written on 23 December during the review. The idea is taken from row 2456, `record/ym4d-method-transfer-astra63/transfer.md` lines 31115-31295, (1796)-(1806), which is for the October family.
The inputs I1 to I4 are statements about the November family that other rows have checked. Nothing here says that a phase has a gap.
""","""# A gapless phase keeps a definite curl signal at every separation (November family)

Hand proof, written on 23 December during the review. The idea is taken from row 2456, `record/ym4d-method-transfer-astra63/transfer.md` lines 31115-31295, (1796)-(1806), which is for the October family.
The inputs I1 to I5 are statements about the November family that other rows have checked. Nothing here says that a phase has a gap.
Version 2. A fresh checker re-derived version 1 (`curl-floor-v1.md`) and found no error (`work/attack2/h6/report.md`). His four small additions are included. Step 6 is new: his better power (2 instead of 5) and his form without an unknown onset.
""")
rep("""    L(t)   = 1 + log( 1 + log t )
""","""    log K(t) = sup over 0 < s <= t of (s/t)^(1/2) log^+ y(s)         (log^+ = max(log,0); so 1 <= K(t) <= the largest value of max(1,y(s)) for s <= t)
""")
a=s.index("**Corollary.**"); b=s.index("## Inputs")
s=s[:a]+"""**Corollary.** There is a universal c > 0 such that m_phys = 0 implies

    y(t) >= c ( 1 + log( 1 + log K(t) ) )^(-2)        for every t > 0.

So one reading at one t gives m_phys > 0 if it lies below this number. The price is a double logarithm of the largest earlier reading. If y is bounded, the threshold is a constant.
For t >= t_0 one knows y(t) <= C t (I4). So y(t) >= c' (1 + log(1 + log t))^(-2) for every t >= t_*, where c' is universal and only t_* depends on the phase.
The best checked result so far is y(t) >= c' exp(-C' sqrt(1+log(t/t_*))) (`plan-2569-P-astra63.md` line 408).

"""+s[b:]
rep("""checks `next-plan-2569-astra63-check.md` line 57 and""","""checks `next-plan-2569-astra63-check.md` line 55 and""")
rep("""with eps = +1 or -1, as long as |t - t'| < R for t in the support of h.
""","""with eps = +1 or -1, as long as |t - t'| < R for t in the support of h.
  The cited identity is for stress words of compact frequency. It passes to D by continuity in the norms |(1+H)^k x| and by density (`plan-2569-P-astra63.md` line 198).
""")
rep("""And y(t) <= C t for t >= t_0 (`plan-2569-P-astra63.md` line 168 (4.2)).
""","""And y(t) <= C t for t >= t_0 (`plan-2569-P-astra63.md` line 168 (4.2)).
- **I5. Spectral form.** `plan-2569-E-astra63.md` lines 26-31 (1); check `plan-2569-E-astra63-check.md` lines 50 and 75. There is a positive measure rho on s > 0 with
  3 int f(E) dmu(E) = int drho(s) int s |k|^4 f(E_k) d^3k/(2 E_k),  E_k = (s + |k|^2)^(1/2). Used in Step 6 only.
""")
rep("""So A'' is as required in I2, with radius C r.
""","""So A'' is as required in I2, with radius C r.
   (A'' commutes with stress words only weakly, between vectors of D. That is enough for the limit in I2: for xi in D and a word W, <xi, A_l W Omega> = <W^* xi, A_l Omega> + o(1) -> <Omega, A Omega> <xi, W Omega>; then use density and |A_l| <= 1.)
""")
rep("""So log(1/a) <= log 2 + log lambda <= C(K_0) K_p^(3/2). QED
""","""So log(1/a) <= log 2 + log lambda <= C(K_0) K_p^(3/2). QED

*Second support.* `record/ym4d-fresh-attack-astra63/build.md` lines 46309-46342, Theorem 1410, claims more: |P_E B P_E| <= C e^(CrE) a^alpha, by a different proof that needs time translations only. The checker re-derived it. It can replace Steps 0 and 1.
`record/ym4d-link-cov-astra63/solution.md` lines 6919-6926, (439'), has the statement of Step 1 with the same power 2/3. Both texts are unreviewed.
""")
rep("""Let p be a weight as in I1 on |t| <= 1/(8v), F_-""","""Let p be a weight as in I1 on |t| <= 1/(8v) with integral 1, F_-""")
a=s.index("## Step 6. One separation"); b=s.index("## What it does not give")
s=s[:a]+"""## Step 6. One separation

Let N(v) = int_{s <= v^2} s drho(s). By I5, E_k <= v forces s <= v^2 and |k| <= v, so w(v)^2 <= (pi/9) v^6 N(v). For v t <= 1 keep only 1/t <= |k| <= 2/t and s <= v^2, where t E_k <= sqrt 5: y(t)^2 >= c t^4 N(v).
For v t >= 1 use e^(-2tv) w(v)^2 <= t^(-10) y(t)^2. Together, with a numerical constant C,

    w(v)^2 / v^10 <= C y(t)^2 (vt)^(-4) e^(2vt)        for all v, t > 0.                                              (6.1)

Fix t. Let J be the smallest integer >= 2 log_2(1 + log K(t)), a = J + 1, u = 1/(ta), v_j = 2^j u.
- For j <= J use (6.1) at t. As v_j t = 2^j/a, this gives log( w(v_j)^2/v_j^10 ) <= C + log( y(t)^2 a^4 ) + 2^(j+1)/a. With the weights 2^(-j-1) the last term adds up to (J+1)/a = 1.
- For j > J one has v_j t = 2^j/a >= 1, so s_j = 1/v_j <= t. Use (6.1) at s_j: log( w(v_j)^2/v_j^10 ) <= C + 2 log^+ y(s_j) <= C + 2 (2^j/a)^(1/2) log K(t). With the weights this part adds up to at most C + C 2^(-J/2) log K(t) <= C.
The theorem says that the whole sum, which is -2 Z(u), is at least -2A. The weights up to J add up to a number between 1/2 and 1. So log( y(t)^2 a^4 ) >= -4A - C, and a <= C (1 + log(1 + log K(t))). QED

K(t) is finite: w is polynomially bounded, so log^+ y(s) <= C (1 + log(1/s)) for s <= 1, and (s/t)^(1/2) log(1/s) is bounded.

"""+s[b:]
a=s.index("## What it does not give")
s=s[:a]+"""## What it does not give

It does not find a low value. For free photons y is constant. If y is not known to be bounded, liminf y = 0 is not enough: the dip has to go below the double logarithm.

## Related claims in the record

- October: `record/ym4d-method-transfer-astra63/transfer.md` (1803), lines 31262-31292, is the same corollary for other readings. (2411), lines 42929-42936, claims a constant threshold. That rests on a long chain about null planes.
- November: `record/ym4d-fresh-attack-b-astra63/build.md` (AW.4), (AW.5), lines 4376-4388, claims a floor of this kind at almost all scales. The theorem here gives all scales. All of these are unreviewed.
"""
open(p,'w',encoding='utf-8').write(s)
