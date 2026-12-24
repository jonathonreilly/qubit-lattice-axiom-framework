# Plan: Appendix B = cube data for d > 1 from the release's representation (SU(2), one cube) -- Theorem 8
(started round 9, while the referee M reads the one-cube proof of Theorem 7)

Input = `History.Selected` (RG/History.lean) for a calendar chosen by the calendar lemma. Only ONE period s (power of two), all N.
Steps (all worked out in my head, to be written as work/new/appB.md, add to build.py):
B.1 statement of the representation in plain words. chord(u)=|1-u| for unit quaternions. D_m = exp(v|T|-F_m) g_m.
B.2 calendar: all stage constants <= kappa_m <= loglog b_m (delays), stage j_0 up to d_m >= B^200.
B.3 crude: F >= alpha b sum min(chi^2, tau chi) - CV; |g| <= exp(V e^{-H^{1/5}}); Z >= exp(-CV log b); Lipschitz |dlog D| <= Cb per link (noise), |dlog g| <= b^2 per link.
B.4 (P): P(k plaquettes > t=b^{-1/2}H^{1/8}) <= exp(-k H^{1/6}); chessboard at the finest level, boxes a | s d_m/2, 100kappa<=a<=100kappa^2; forward cone radius <= 4 kappa.
B.5 tree gauge in blocks (gauge trafo = 1 at centres; kernel and tag masses invariant), good block: links within rho=b^{-1/2}H^{1/3} of W (1 or V_ebar), coarse plaquettes <= rho. P(k bad blocks) <= exp(-kH^{1/8}).
B.6 good region: smooth branch, tags uniform; Hessian >= b kappa^{-C} (curl + predictor coercivity), row sums <= b kappa^C, range r_1.
B.7 influence lemma by synchronous coupling of reflected Langevin diffusions on product of balls (weights e^{alpha dist}, alpha = c lambda/(Lambda r)); only Hess V_1 >= lambda is needed, no interpolation.
B.8 late levels: bad points at eta=b^{-1/2}H^{1/2}, clusters with steps D=b^40, <= k_*=b^4 points; filling lemma SU(2) (gauge on boundary skeleton: maps from dim<=2 miss a ball of S^3, contract; Whitney forms pulled back by pi, cutoff); g = prod a_C (1+tiny), a_C >= exp(-b^26). early levels: k_* = 0.
B.9 decoupling (Dec) with arbitrary pins: two replicas given Y, condition on marks, C = component of defective cells from outside, L = cells at distance exactly 2 from C, all non-defective; reveal L cell by cell (|L| eps''), then inside identical; swap argument. No exploration with coins needed.
 early: r_1=L^7, R=L^14, w=L^15, error e^{-L^4}; late: r_1=b^50, R=b^60, w=b^90, error e^{-b^2}.
B.10 reverse rule: cells sides 3w..6w, 16 colours; three passes (fields, frame tags, bond tags [exact]); densities relative to Haar x tag masses are positive everywhere -> log likelihood finite and additive.
B.11 (C): TV(P,P') <= e^{-L^3}; P(|log dP/dP'|>h) <= 4 TV/h; level zero explicit on no-flag set, error B^{-1/2+o(1)}s^4.
B.12 (G1),(G2): f = direct + truncated rows, channel average; W(0) scalar automatically (hyperoctahedral group on Lambda^2 R^4: single-axis flips kill off-diagonal entries).
B.13 equivariance for central sign changes; seeds.
