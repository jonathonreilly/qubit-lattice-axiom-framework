import sys, io
base = sys.argv[1]
def sub(path, pairs):
    s = io.open(path, encoding='utf-8').read()
    for old, new in pairs:
        n = s.count(old)
        if n != 1:
            print("NOT UNIQUE (%d): %r" % (n, old[:90])); sys.exit(1)
        s = s.replace(old, new)
    io.open(path, 'w', encoding='utf-8').write(s)
    print("ok", path, len(pairs))

sub(base + "/sec6.md", [
# issue 4: (b) uniformly in the pins, N_0 integer
("(b) Let f be a bounded function of the fields at |u|_inf <= N_0, N_0 >= 2, with int f(g.sigma) dg = 0, and let h be a bounded function of the fields at |u|_inf >= 2^L N_0, on a longitudinal torus with sides > 2^{L+1} N_0. Then\n\n  |E[f h]| <= ||f|| ||h|| prod_{j=0}^{L-1} min(1, C/log(2^j N_0)).\n",
 "(b) Let f be a bounded function of the fields at |u|_inf <= N_0, N_0 >= 2 an integer, with int f(g.sigma) dg = 0. On a longitudinal torus with sides > 2^{L+1} N_0, for every choice eta of the fields at |u|_inf >= 2^L N_0,\n\n  |E[f | sigma = eta at |u|_inf >= 2^L N_0]| <= ||f|| prod_{j=0}^{L-1} min(1, C/log(2^j N_0)).\n\nSo |E[f h]| <= ||f|| ||h|| times the same product, for every bounded function h of those outer fields.\n"),
("and trivially |F_{j+1}| <= sup|F_j|. Finally E[f h] = E[F_L(sigma_L) h]. []",
 "and trivially |F_{j+1}| <= sup|F_j|. The bonds are nearest-neighbour in u, so the conditional expectation in (b) is F_L(eta on the layer L), and sup|F_L| is at most ||f|| times the product. []"),
# issue 5: remark 2
("At beta_t two Gibbs states coexist, although by Section 6.3 every spin correlation decays exponentially with a rate that does not depend on the state. These models are nearest-neighbour, reflection positive and SO(3) symmetric. So no argument that uses only these properties leads from (c) to a gap.",
 "At beta_t two Gibbs states coexist, although by Section 6.3 every charged correlation, for instance E[s_x.s_y], decays exponentially with a rate that does not depend on the state. (The bond energies are neutral. In a mixture of the two states they do not cluster.) The same authors have the RP^{N-1} models in the same way (arXiv:cond-mat/0306362, Theorem 1). These models are nearest-neighbour, reflection positive and SO(3) symmetric. So no argument that uses only these properties leads from (c) to a gap."),
# issue 3: inner product
("Let G be a compact connected semisimple Lie group, with an Ad-invariant norm on its Lie algebra.",
 "Let G be a compact connected semisimple Lie group, with an Ad-invariant inner product on its Lie algebra."),
# issue 7: measurability
("Let G act on probability spaces (S_x, mu_x) and preserve mu_x.",
 "Let G act measurably on probability spaces (S_x, mu_x) and preserve mu_x."),
("satisfy the condition of Theorem 6' with the constant B for all s, s', and rho_0 >= 0 is any function of the orbits G sigma_x (it need not be local) for which the total weight is finite and not zero.",
 "satisfy the condition of Theorem 6' with the constant B for all s, s', and rho_0 >= 0 is any function of the orbits G sigma_x (it need not be local) for which the total weight is finite and not zero (w_e and rho_0 are measurable)."),
("So the bound holds given all s_x and the g_x with |x - z|_inf >= R; these determine the fields on which the corollary conditions. []",
 "So the bound holds given almost all s_x with rho_0(s) > 0 and all g_x with |x - z|_inf >= R; these determine the fields on which the corollary conditions. []"),
])
