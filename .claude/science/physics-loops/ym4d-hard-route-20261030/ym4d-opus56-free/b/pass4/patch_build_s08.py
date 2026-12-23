t=open('before_ref3/build_s08.py').read()
marker="rep('This is the third form of the section; what each referee saw is recorded in section 12.','This is the third form of the section; what each referee saw is recorded in section 12.')\n"
assert t.count(marker)==1
new = r'''# --- corrections after referee 3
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
'''
t=t.replace(marker,new+marker)
open('build_s08.py','w').write(t)
