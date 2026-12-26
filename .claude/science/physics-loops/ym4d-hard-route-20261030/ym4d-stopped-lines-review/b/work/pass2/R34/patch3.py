import io
p='R34.md'
t=io.open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]); t=t.replace(a,b)
r('''and the prefactor grows like exp(beta l^3) for a gauge field, so it is not usable at beta_K -> infinity.''',
  '''and for a gauge field in d = 4 the prefactor would grow like exp(c beta l^3) (my estimate), so it asks for more than the decay it gives.''')
r('''gives rate zero in physical units after restriction to a slice), `library/gap-crux-fp.md:233` ("it would not tell U(1) from SU(2)").''',
  '''gives rate zero in physical units after restriction to a slice), `library/gap-crux-fp.md:233` ("it would not tell U(1) from SU(2)"),
  `library/gap-crux-exercise3-max.md:511` ("did not close; averaged forms reduce to pointwise or to Poincare itself"),
  `library/cmte-posscreen-opus.md:163` ("is open, and it is the crux in other variables").''')
r('''but it replaces Z by a model whose free energy per site differs from the true one
  by a constant, so it cannot control 16 log Z(D) - log Z(2D). No use.''','''but it replaces Z by a model whose free energy per site differs from the true one
  by a constant (my reading), so it cannot control 16 log Z(D) - log Z(2D). No use.''')
t=t.rstrip('\n')+'\n\n'+r'''
## Search words used (fixed strings, all `.md`, `.txt`, `.tex` files under `record/`; `s.py` in `work/pass2/R34/`)
"gap-shen-aniso", "2611.39042", "row 2106", "replica switching", "1554", "2107", "row 2108", "gap-seed1-astra62", "gap-typical-lit", "row 2113",
"polchinski", "bauerschmidt", "multiscale bakry", "gap-decim-carbon", "row 2121", "rows 2120/2121", "decim_check", "J_4(", "beta_sph",
"spherical spin-wave", "girth 8", "two wilson laws", "between the two volumes", "coupling of the two tori", "coupled tori", "two tori",
"spatial averaging", "averaged over translates", "exact node weight", "node weights", "repeated visits", "revisit",
"correlations between neighbouring sites", "eight-spoke", "gap-seed1d", "row 2122", "even-site", "scalar queue", "site tensor", "0.8165",
"odd period", "odd winding", "odd side", "odd torus", "pressure monotonicity", "gap-branch-repair", "row 2126", "two-sided selection",
"selection exists", "odd cover", "non-lifting", "full signed character sum", "final signed log density", "mixed coupling", "mixed plaquettes",
"paired coupling", "paired planes", "semi-strong", "independent planes", "anisotropic interpolation", "isotropic interpolation",
"anisotropic path", "row 2080 (9)".

## Candidates
None.

Every estimate in the batch is a convergent expansion or a contraction over finitely many lattice steps at one bare coupling, and each one
ends at a number of order one: 14/25 claimed and refuted (2107, 2115), 11/20 (2116/2117), 7/10 with ceiling 4/5 (2118/2119), 0.773 (2108),
0.8446 (2112), 0.8222 (2120, 2121), 0.9986 (2122), 13/20 (2126), about 1e-4 (2106). 2113 is a literature note without a theorem of its own.
I looked for statements that hold at every coupling and tried to use them at beta_K -> infinity. There are five, and all fail; they are listed next.

## Near misses
1. **Direct comparison of one plaquette mean on two tori** (2108:49-53 and 350-351; 2120:77 "cancellations performed directly between the two
   volumes"). Exact at every beta, and it can be read at fixed physical size.
   Fails: "precise enough to start today" (no method is named), "not tried" (M3-C1 SIGN at `library/gap-crux-skeleton-combined.md:777`;
   `library/cmtey-crux-fable.md:473-491`, stopped after one round) and "not the seed under another name" (it is the coupling derivative of the
   defect; the integrated form needs accuracy D^(-4)).
2. **Multiscale curvature (Polchinski flow) criterion** (2113:52-60). A real multiscale method, not tied to a small beta.
   Fails: "not tried" (rows 689, 968 and the references in the 2113 entry). As a condition on all fields it also does not separate SU(2) from U(1).
3. **Switching with two exact planes** (2106:26 and 30). Uniform in the couplings of two disjoint planes, so those two may go to infinity.
   Fails: weak coupling. The other four couplings must be tiny, and beta_13 beta_24 = beta_14 beta_23 = (4/g^2)^2. The step from there to equal couplings is
   row 2080's open (9), and it needs the two-volume comparison of item 1 again.
4. **Exact forms valid at every beta**: two link colours integrated out (2116:80-86; 2121:40-42) and the site inequality (2122:43-51).
   Fails: the physical scale. The first leaves a long-range action on the other links at weak coupling (argued, 2121 entry); the second loses a constant per
   site in log Z. Both work the same way for U(1), so neither can see a gap.
5. **Finite-box test with a uniform boundary supremum** (2113:36-38, Martinelli-Olivieri). Fails: it needs the decay as input in a box larger
   than beta l^3 allows.

Stops with a reason that is not mathematical, or too wide. None matters for beta_K -> infinity, because all are at fixed coupling:
- 2121: stopped by a usage limit before any test was run; the closing by F2a is right at beta = 1, the lesson drawn was too strong
  (`library/gap-exercise-fable-2128.md:57`).
- 2122: closed on a necessary test missed by 0.4 percent; the repair the log calls eligible was never run as such.
- 2126: the recount that would pass the same necessary test (173-175) was left out as "outside the briefed repair"; row 1892's line then closed
  under rule 13 (g).
- 2113: the verdict "every rigorous criterion found is worst-case" was too wide (`library/gap-exercise-fable-2128.md:58`).
- 2117/2119/2126 treat odd periods as an open restriction. For the seed it is not one (monotonicity in the side,
  `library/cmtei-signedseams-astra62.md:148-154`).
'''.lstrip('\n')
io.open(p,'w',encoding='utf-8').write(t)
print(len(t))
