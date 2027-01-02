t=open('../pass3/sec_W2.md').read()
def rep(a,b,cnt=1):
    global t
    assert t.count(a)==cnt,(t.count(a),a[:90])
    t=t.replace(a,b)
# --- head
i=t.index('STATUS: PROVED'); j=t.index('### 8.1 Statement')
head='''STATUS: PROVED (hand proof below, self-contained except for the standard Laplace expansion at a nondegenerate critical manifold and the theorems of
Mercer and Jentzsch). **Not new in substance**, see the credits. Checks: work/pass2/thinW_check.py (Hessian of the real SU(2) action), thinW_gauss.py (mode sums), work/pass3/lemmaZ_check.py, and the
referee's own scripts (work/ref2). This is the third form of the section; what each referee saw is recorded in section 12.

**What it is.** SU(2) Wilson theory on (Z/n)^2 x Z^2 with a 't Hooft twist in the thin plane has, for beta >= beta_0(n), a mass gap close to the
tree-level gluon mass (about pi/n), uniformly in the two long directions, an area law for loops in the long plane, and a unique infinite-volume limit of its tori. (Precisely: the gap is uniform within each of the two
sectors of electric flux along the long circle. On all gauge-invariant states it holds for long circles only, because the lowest state with flux lies close to the vacuum on short ones.)

**Who had it before.**
- *T. Misumi, arXiv:2612.00849v1 (1 December 2026)*, "Glueball bound state and mass gap at weak coupling in SU(2) lattice gauge theory on R^2 x T^2 with 't Hooft flux". Same action, same twist, a fixed
  number N >= 2 of sites in the thin directions, small bare coupling. Theorem 1 there: an infinite-volume vacuum, clustering at a rate that does not depend on the base volume, and
  |<W>| <= tanh(beta N^2)^A. Theorem 2: the gap tends to the tree value as the coupling goes to 0, and the gap of the electrically neutral states to twice that value. The method is a convergent
  expansion. (I read the abstract and the statements through a fetch tool, which returned only the first part of the paper. I did not check its proofs. The record lists the paper:
  library/prior/arxiv-scan-2026-12-02-luna.md.)
- *Row 2453, ym4d-fresh-attack-astra63/build.md sections 653-664* (labelled PROVED there; I found no check): the trace G_+ below for SU(n), the content of Lemma W3, and Theorem 1130, a gap for every long
  side with no upper limit, uniformly in the refinement. Its (2406) is the version **at one fixed small physical size** of the thin torus, built on the public constructions. In the direction that matters
  (test 2) this is more than Theorem W. Its thin side grows at least like a power of log beta, so fixed n with beta -> infinity is not literally a case of it. See section 11.
- *The plan of the proof:* row 737 (gap-means-max.md, Route 2 and Remark R8 (iii)) and row 1195: a symmetric trace over the twisted fibre gives a finite criterion in the two long directions, to be
  verified at one base size at weak coupling. Row 862 (check: row 880) proved the gap for even base sides up to a finite M_1(n, beta) by a different method, with an explicit beta_0(n), and left the
  larger sides open.
- *Lemmas:* W1 is Corollary S2 of row 697, W2 is Lemma E' of row 699. Row 1004, Lemma TW (c): this doubling runs in the two directions outside the twist. The bound (a) is in Misumi's Theorem 1 and, as
  an unchecked remark, in row 676, T3(b).

**What remains as mine:** a short self-contained proof without an expansion in defects, for every finite base side M >= 3 with one transfer operator (referee 2 calls this a fair claim); and, newer than that
review, the same in both flux sectors, the linear flux energy (c), the limit (d) along arbitrary tori and the SU(N) version.

**What it is not.** It is not a gap on R^4, and it is not at a fixed physical size: n is fixed in lattice units while beta grows, so the thin side shrinks to zero in physical
units (8.8). An expert would expect the result, because every mode is massive at tree level. The area law in the long plane is a soft two-dimensional fact (Lemma Z holds at every beta, also for U(1));
it says nothing special about SU(2).

'''
t=t[:i]+head+t[j:]
# --- remark after Lemma Z
i=t.index('(On file: remark T3(b)'); j=t.index('### 8.4 Lemma W1')
t=t[:i]+'''(For large beta, log(1/t) is about 2 e^{-2 beta n^2}, far below the true tension, whose exponent should be beta times the least action of one vortex. Referee 2 found the same bound for mu_- by averaging
over sign fields on one time slice; it holds for all M >= 1, n >= 1. Prior occurrences: see the credits above.)

'''+t[j:]
# --- tests
i=t.index('- **New input or restatement (test 3).**'); j=t.index("- **Why row 862's window theorem")
t=t[:i]+'''- **New input or restatement (test 3).** It is a proved gap in infinite volume at weak coupling, not an equivalence, but it was known in substance. Measured against row 862 alone it settles (A1-all), (B-all)
  and the lower bound on the tension (7.3 and 7.4 of gap-pe-max.md), for M >= 3 even or odd, with the rate (1-eps) omega_n in place of 1/(12.4 n) (half of it if distance is measured in
  the l^1 sense). It treats the Wilson action only, not the perturbed actions of node T2 / theorem S1 (rows 669, 842). Row 862's beta_0(n) is explicit (order n^54 log n); mine is not.
'''+t[j:]
rep("C multiplies the direction-4 links at x_4 = 0 by e^{2 pi i/N}; Z^j(x,y)","C multiplies the direction-4 links at x_4 = 0 by e^{2 pi i/N}; in (F4) take for P_0 the trace in a representation with central character chi; Z^j(x,y)")
rep("*Opening the trace.* <F>_{x,M} = Tr(F^ T^{x-a})/Tr T^x, where F^ is the operator whose kernel is the integral of F against the kernels of the a time steps it covers (multiplication by F if a = 0).",
    "*Opening the trace.* <F>_{x,M} = Tr(F^ T^{x-a})/Tr T^x, where F^ is the operator whose kernel is the integral of F against the kernels of the a time steps it covers. (Take a >= 1.)")
# --- W4 end
i=t.index('In the Gaussian limit s_oo(3n;6n) <= 0.0098')
t=t[:i]+'''In the Gaussian limit s_oo(3n;6n) is .0098 for n = 2 and decreases to .00168 for large n (mode sums, GUIDE), so K = 3 leaves a factor 2.5 to 14.9. The missing input is a
statement about **one small box, without zero modes, at the small coupling g(s)**. Row 669's plan asked in addition for a gap theorem for all
effective actions with uniform control of an infinite base. That part is not needed: the hypothesis is a combination of partition functions, which block-spin steps preserve, while the doubling runs on the
original lattice, where the transfer operators are exact.
I have not derived the one-box input. Row 2453 claims it, from the public constructions: (2396), and (2406) at fixed small physical size. I checked only the step from (2396) to the gap (section 11).
Even with it the result is R^2 x T^2 with a small torus. W4 says nothing uniform about the tension, and letting s grow through the scale where g(s) is of order one is again the crux ((AC') of row 669).

### 8.9 Unequal thin sides: where SU(2) itself loses this gap (ARGUED: one loop and Monte Carlo)

Let the fibre have sides n_1 >= n_2. The proof of Theorem W works for every pair: in each colour p_1 is an odd multiple of pi/n_1 or p_2 one of pi/n_2, so all modes are massive, with
omega = 2 arcsinh(sin(pi/(2n_1))) at the bottom. So the gap holds for beta >= beta_0(n_1,n_2,eps). But beta_0 must grow with the ratio n_1/n_2.

*One loop.* Let the holonomy around direction 2 be exp(i theta sigma_3) up to conjugation, 0 <= theta <= pi. A slowly varying theta costs (beta/(2 n_2)) (d theta)^2 per site (x_1,x_3,x_4). The two charged gluons
have momentum (2 pi k + 2 theta)/n_2 in direction 2 and produce, per site (x_1,x_3,x_4), the potential
  V(theta) = 2 sum_{k < n_2} int d^3p/(2 pi)^3 log( 4 sin^2(p_1/2) + 4 sin^2(p_3/2) + 4 sin^2(p_4/2) + 4 sin^2((pi k + theta)/n_2) ),
lowest at theta = 0 and pi (the two deconfined phases of the short direction) and highest at theta = pi/2. The twist demands theta(x_1 + n_1) = pi - theta(x_1). The vacuum of Theorem W is theta = pi/2, and
theta - pi/2 is antiperiodic in x_1, so its lowest mass is given by
  m^2 = 4 sin^2(pi/(2 n_1)) - |V''(pi/2)| n_2/beta.
This is negative for n_1 > pi (beta/(n_2 |V''|))^{1/2}, which is 2.40 beta^{1/2} for n_2 = 1 and 3.64 beta^{1/2} for n_2 = 2 (work/pass3/wide_oneloop.py); for large n_2, where V'' = -(4/3)/n_2^3, it reads
  n_1/n_2 > (3 pi^2 beta/4)^{1/2} = 2.72 beta^{1/2}.
Beyond that point the field sits near theta = 0 and theta = pi, and the twist forces a domain wall across direction 1. The position of the wall is a field on the infinite (3,4)-plane. Either it is massless, or the
wall locks to the lattice and translations in direction 1 are broken. In both cases there is no unique vacuum with a gap.

*Monte Carlo* (work/pass3/wide_mc.c; one code, no independent check; base 24 x 12). Q is half the trace of the loop around direction 2, m_2 = <|average of e^{i pi x_1/n_1} Q|^2>, which vanishes in a large base for the vacuum of
Theorem W and stays positive with a wall; "mass" is the effective mass of the lowest mode of Q at distance 1.

| beta, n_2 | n_1 = 3 | 4 | 5 | 6 | 7 | 8 | 10 | one loop: unstable from |
|---|---|---|---|---|---|---|---|---|
| 8, 1: mass (one loop) | .851(12) (.86) | .592(11) (.60) | .378(11) (.41) | .192(10) (.23) | .0151(1) | .0097(1) | .0066(1) | n_1 = 7 |
| 8, 1: m_2 | .0002 | .0003 | .0006 | .0019 | .159 | .249 | .303 | |
| 4, 1: mass (one loop) | .704(14) (.74) | .287(9) (.39) | .0171(2) | .0130(2) | - | .0097(1) | .0076(1) | n_1 = 5 |
| 4, 1: m_2 | .0005 | .0026 | .230 | .270 | - | .298 | .312 | |
| 4, 2: mass (one loop) | - | .584(12) (.62) | - | .198(10) (.28) | .045(1) (.11) | .0256(4) | .0165(2) | n_1 = 8 |
| 4, 2: m_2 | - | .0011 | - | .0066 | .079 | .150 | .202 | |

The small masses on the right are finite-size values: at beta = 4, n_1 = 6, n_2 = 1 the mass is .0130, .0065, .0046 for a base of length 48 and width 6, 24, 48 (one further run, width 12, was stuck in a state where the
wall winds around the base, and is not used), while at n_1 = 4 it stays at .28 to .29 for all four widths.

*Consequences.*
1. beta_0(n_1,n_2) grows at least like (n_1/n_2)^2/7.4 (large n_2). Square fibres are stable at one loop: the condition is beta > .37 for n = 2 and beta > .14 for large n.
2. No lemma of the form "if the twisted thin torus (n_1,n_2) has a gap, or passes a one-box test, then so does (2n_1,n_2)" can hold at weak coupling with constants that ignore n_1/n_2. Iterated, it would reach the
   region without a gap.
3. For arguments that grow the thin torus this is a sharper test than U(1): group, action and twist are the same, only the shape differs. The region with a gap in the plane of the two thin sides is bounded
   by curves of slope about 1/g(n_2), and a proof has to stay between them.

*Square fibres (GUIDE, same code, base 24 x 12, work/pass4/square4.txt, square_strong.txt).* The mass m of the lowest state seen by the loop around a thin direction, times n:

| n = 4 | tree | beta = 8 | 4 | 3 | 2.7 | 2.5 | 2.4 | 2.3 | 2.2 |
|---|---|---|---|---|---|---|---|---|---|
| n m | 2.99 | 2.94(3) | 2.88(5) | 2.87(6) | 2.82(7) | 2.50(6) | 2.47(4) | 2.99(6) | 3.89(8) |

For n = 3: 2.89 (tree), 2.47(4), 2.33(3), 2.35(4), 2.71(5) at beta = 2.5, 2.4, 2.3, 2.2. So along square fibres there is no sign that the gap closes on the way to a thick torus, but **the gap in units of the thin side is not monotone**: it first
falls by about a fifth and only then rises. An inequality that carries a lower bound on n m(n) from small to large n without loss is therefore false for SU(2) itself.

*Who had it before.* The physics is known in general terms: a short direction deconfines (Borgs and Seiler, CMP 91 (1983) 329), and Hayashi and Tanizaki (arXiv:2405.12402) add a centre-stabilising term when one circle is much longer than the
other. Two papers on this geometry (that one and Guvendik, Schaefer, Unsal, arXiv:2405.13696, the second read only in part, both through a fetch agent) have no statement about unequal circles without such a term, and I found none in the record.
For square tori, Monte Carlo results on the string tension and the gap against the torus size are in Bergner, Gonzalez-Arroyo, Soler, arXiv:2505.10396 (abstract only). *Row 2453* allows only a fixed finite set of side ratios, with beta large
depending on the set, so it does not conflict.
'''
# --- corrections after referee 3
rep("multiplied by zeta, G_chi = int w prod_b w^_b(chi), w^_b the Fourier coefficients on Z_N, and |w^_b(chi)| <= w^_b(1) - min w_b <= (1 - e^{-2 beta n^2}) w^_b(1) for chi != 1. *Lemma W3:*",
    "multiplied by zeta, G_chi = int w prod_b w^_b(chi), w^_b the Fourier coefficients on Z_N, and |w^_b(chi)| <= w^_b(1) - min w_b <= (1 - e^{-2 beta n^2}) w^_b(1) for chi != 1. For the loop the exterior may carry any of the N\ncharacters, so on a torus |<W>_{x,y}| <= t^A + t^{xy-A} + (N-2) t^{xy}; the limit bound t^A is unchanged. Parts (b) and (c) hold for each chi != 1 with its own tension sigma_chi, and in 8.7 the bound becomes\nrho_k = 4.2 s_k + 1.2 (N-1) t^{2 D_k^2}. (These three remarks are corrections by referee 3.) *Lemma W3:*")
rep("theta - pi/2 is antiperiodic in x_1, so its lowest mass is given by\n  m^2 = 4 sin^2(pi/(2 n_1)) - |V''(pi/2)| n_2/beta.\n",
    "theta - pi/2 is antiperiodic in x_1, so its lowest mass m is given by\n  4 sinh^2(m/2) = 4 sin^2(pi/(2 n_1)) - |V''(pi/2)| n_2/beta.\n")
rep("wall locks to the lattice and translations in direction 1 are broken. In both cases there is no unique vacuum with a gap.",
    "wall locks to the lattice and translations in direction 1 are broken. In both cases there is no unique vacuum with a gap. (Next to the line there is a narrow strip in which the position of the wall is still disordered and\na small gap survives; the transition is of Kosterlitz-Thouless type. Added by referee 3.)")
rep("*Monte Carlo* (work/pass3/wide_mc.c; one code, no independent check; base 24 x 12).",
    "*Monte Carlo* (work/pass3/wide_mc.c; base 24 x 12; referee 3 checked beta = 4, n_2 = 1, n_1 = 4 and 6, and the square fibre n = 4 at beta = 2.2 to 2.7 with an independent code, work/ref3/r3_mc.c).")
rep("Theorem W and stays positive with a wall;","Theorem W and stays positive when the wall is locked (for a massless wall it falls like a very small power of the base size);")
rep("wall winds around the base, and is not used), while at n_1 = 4 it stays at .28 to .29 for all four widths.",
    "wall winds around the base, and is not used), while at n_1 = 4 it stays at .28 to .29 for all four widths. The three small values agree within about 10 percent, without a free parameter, with (K T W)^{-1/2}, the value for a free\nmassless wall on a base T x W, K = sigma_w n_1^2/pi^2 with sigma_w = 6.57 the one-loop wall tension (referee 3, work/ref3/r3_wall.py).")
rep("1. beta_0(n_1,n_2) grows at least like (n_1/n_2)^2/7.4 (large n_2). Square fibres are stable at one loop: the condition is beta > .37 for n = 2 and beta > .14 for large n.",
    "1. (ARGUED) beta_0(n_1,n_2) grows at least like (n_1/n_2)^2/7.4 (large n_2). The same formula would make square fibres unstable only for beta < .37 (n = 2) or beta < .14 (large n); it is derived for n_1 much larger than n_2, so\n   for square fibres this is an estimate, and the Monte Carlo below shows no instability.")
rep("2. No lemma of the form","2. (ARGUED) No lemma of the form")
rep("by curves of slope about 1/g(n_2), and a proof has to stay between them.","by curves of slope about 5.4/g(n_2) (beta = 4/g^2), and a proof has to stay between them.")
rep("""For n = 3: 2.89 (tree), 2.47(4), 2.33(3), 2.35(4), 2.71(5) at beta = 2.5, 2.4, 2.3, 2.2. So along square fibres there is no sign that the gap closes on the way to a thick torus, but **the gap in units of the thin side is not monotone**: it first
falls by about a fifth and only then rises. An inequality that carries a lower bound on n m(n) from small to large n without loss is therefore false for SU(2) itself.
""","""For n = 3: 2.89 (tree), 2.47(4), 2.33(3), 2.35(4), 2.71(5) at beta = 2.5, 2.4, 2.3, 2.2. So along square fibres there is no sign that the gap closes on the way to a thick torus, but **the gap in units of the thin side is not monotone**: at
fixed n it first falls by about a fifth as beta decreases, and only then rises. At fixed beta = 2.7, on bases 4n x 2n, referee 3 finds n m = 2.66(2), 2.63(2), 2.50(2) for n = 4, 6, 8, while the tree values rise (2.99, 3.07, 3.10). So these
numbers contradict any inequality that carries a lower bound on n m(n) from n to 2n without loss (GUIDE, for the state seen by the loop, at one beta).
""")
rep("""*Who had it before.* The physics is known in general terms: a short direction deconfines (Borgs and Seiler, CMP 91 (1983) 329), and Hayashi""",
"""*Who had it before.* The mechanism is known. A short direction deconfines (Borgs and Seiler, CMP 91 (1983) 329). The loss of the twisted vacuum when the one-loop self-energy of the lowest mode exceeds its tree mass is its "tachyonic
instability" (Guralnik, Helling, Landsteiner, Lopez, hep-th/0204037); on R^2 x T^2 with equal sides and a small flux it sets in at N of order 1/g, with N in the role of n_1/n_2 (Hayashi, Tanizaki, Unsal, arXiv:2505.07467, section 3.1;
Guvendik, arXiv:2411.12838; these references are from referee 3, I did not read them). Hayashi""")
rep("For square tori, Monte Carlo results on the string tension and the gap against the torus size are in","For square tori, Monte Carlo results on the string tension against the torus size are in")
rep('This is the third form of the section; what each referee saw is recorded in section 12.','This is the third form of the section; what each referee saw is recorded in section 12.')
rep('what each referee saw is recorded in section 12.','what each referee saw is recorded in section 13.')
rep('(labelled PROVED there; I found no check): the trace G_+ below','(labelled PROVED there; sections 653-659 read by me and by referee 5, no failing step found, see section 11): the trace G_+ below')
rep('I checked only the step from (2396) to the gap (section 11).\nEven with it the result is R^2 x T^2 with a small torus. W4 says nothing uniform about the tension, and letting','Referee 5 and I read its proof and found no failing step (section 11).\nEven with it the result is R^2 x T^2 with a small torus. W4 says nothing uniform about the tension; section 12 does, given that input and a vortex weight. Letting')
rep('is of order one is again the crux ((AC\') of row 669).','is of order one is again the crux ((AC\') of row 669).')
open('s08.md','w').write(t.rstrip('\n')+'\n\n')
print(len(t.split('\n')))
