# H10. Is inequality (2) of outside97c.md really false?

**Answer.** As a route to the mass gap (m of order 1/a, h = g a) it is right to drop it. For every fixed window the refutation is correct, and I can complete it to a proof, also with the constraints (11).
For windows of physical size there is no proof, but the argument is stronger than the notes say. What stays alive is a weaker statement at one fixed beta, and a changed dynamics (section 5).

Names: 97c = `_astra-thread/research/mass-gap/ym4d-20261215/followup/outside97c.md`, T21 = `work/t21/notes.md`, T14 = `work/t14/topology-count.md`. My programs and logs are in `work/attack2/h10/`.
"Proved" = I have the proof by hand. "Argument" = perturbative or semiclassical. Numbers in brackets are statistical errors of the last digits.

## 1. What (2) asks (written before I opened the claims; 97c lines 9-32, 154-171, 183)

- 4d Wilson SU(2), V = -beta sum_p Re U_p (half trace), unit S^3 metric on each link. Core C = all four links at each base point in {0..m-1}^4; region D = the same with b more sites on each side.
  All links outside D are frozen at ANY values ("pin"). The measure is the Wilson probability of the D-links given the pin.
- Test field a = (a_e), e in C, each a_e a smooth function of ALL links of D. So (2) says: a Schroedinger-type operator on SU(2)^D (rough Laplacian + 2 + matrix potential Mtilde) has lowest eigenvalue >= k > 0.
- M = Hess V + q B^*B, with B a = covariant divergence at the vertices. Mtilde = M with every off-diagonal block multiplied by cosh(h d_ef)/c_ef >= 1.
  1/c_ef = cos(pi/(m+1))^(-|base e - base f|) gives back what the sine window loses. The cosh is the price for the weight e^(h|t|) (d = 1 for a unit step in time, 1/2 for a time link against a space link).
- Free for each beta: m, b, q >= 0, h > 0, k. It must hold for every pin and every fold pattern (with integer windows there is only one translation type). Useful only if h >= g a with g fixed.
- Weaker version (11): only a = w e^chi Y, Y divergence free at vertices whose star is in C, with symmetric derivative. On SU(2) this means Y = grad u with u gauge invariant (S^3 is simply connected).

## 2. Claim A (SU(2), fixed window): correct

**By hand.** With a_e = X_e U_e, a face U_p = u0 + u gives beta [ u0 |sum Z_i|^2 + 2 sum_{i<j} (Z_i x Z_j).u ], Z_i = the four transported, signed X. At the flat field with q = beta, h = 0 the zero modes of Mtilde are exactly (window) x (constant).
In the field exp(i s3 f) each of the four perpendicular pairs of a 1-2 face shifts this by 2 beta f n.(X1 x X2), the other pairs by nothing at first order. The sum is 8 beta f n.(X1 x X2), minimum -4 f beta. A tilt adds -2 beta (cosh h - 1).
**Own program** (`hh.c`, written before I opened `pin.c`; second differences 787.2330 against 787.2324): all four rows of the table in T21 lines 18-23 come out to all digits. The slope is -4.004 f at f = 0.0025.

The points to attack:
- *Minimum and concentration.* Proved for small f. At f = 0 the minima are one free gauge orbit, nondegenerate across it. So for small f the constant field is the only minimum up to interior gauge, and the measure concentrates there.
  At the table values f (m+2b)^2 = 5 all hot starts end there for (3,1) and (4,2). For (6,3), (8,2), (8,4) some end in a second local minimum, 16.3 to 16.6 higher (a metastable instanton); no harm. At 7.5 the constant field is no longer the global minimum.
- *Extension of the witness, constraints (11).* The recipe in T21 line 28 (carry a constant vector along fixed paths) is enough for (2) but **not** for (11), because that field is no gradient. The gap can be filled: interior gauge maps act freely,
  so by the slice theorem a covector A at U_f with B A = 0 at the interior vertices extends to du, u smooth and gauge invariant, and a = w e^chi grad u satisfies (11) exactly. The negative direction has such an A (column "with the conditions (11)" of T21, reproduced).
- *Terms of order 1.* a is one fixed smooth field on a compact space. So |grad a|^2 and 2|a|^2 are bounded uniformly in beta, and E|a|^2 tends to |a(U_f)|^2 > 0.
- *Other q, windows, collar.* Proved that none helps. Let A be the unstable mode of a weak constant field in a large volume (Hess V A = -beta lam A, lam about 2f, B A = 0). For any window family with sum_z w_z(e) w_z(f) = c_ef and any q,
  sum_z <w_z A, Mtilde w_z A> = -beta [lam + 2(cosh h - 1)] sum_z |w_z A|^2. So some window is negative, for f as small as the collar needs. Also q = beta is the best price: at the TRIVIAL pin (m = 4) q/beta = 0, 0.5, 1.5, 2, 10 give -1.58, -0.10, -0.02, -0.08, -3.45 times beta; only q = beta gives 0.

**At finite beta with all terms** (Monte Carlo with Langevin paths, upper bounds on k, h = 0 if not stated; "beta: bound"; `fk.c`, `fk2.c`, `con.c`, `coni.c`):

| pin | (m,b) | without (11) | with (11) |
|---|---|---|---|
| constant field, f = 0.2 | (3,1) | 20: -17.9(1), 10: -9.4(1), 4: -4.4(1) | 40: -31.4(3), 20: -15.3(2), 10: -7.8(3), 4: -2.7(2), 3: -1.8(2) |
| constant field, f (m+2b)^2 = 5 | (4,1) / (4,2) | | 10: -5.0(2), 4: -1.6(1), 2.5: -0.6(1) / 10: -3.0(2), 4: -0.5(1) |
| the same | (6,1) | | 10: -2.7(1), 4: -0.7(1), 2.5: nothing negative seen |
| trivial | m = 3 | 10: -1.61(2), 2.5: -2.4(1) | 40: +0.5(3), 10: 0.0(2), 4: -0.4(2), 2.5: -0.2(3) |
| trivial | m = 4, 6, 8 | 10: -1.00(2), -0.60(2), -0.42(1) | not done |
| one planted instanton, size 3 | (8,1) | 6: -2.51(5); with h = 0.4: -3.42(7) | 6: -1.8(1), 3.5: -1.0(3), 2.5: no information |

New: without (11) no adverse pin is needed; the trivial pin already fails (m = 3 to 8). Reason: 1/c gives back the bare hopping beta, but in the interacting measure the hopping is smaller. (11) removes this failure (m = 3), but not the failure from a constant field or an instanton.

## 3. Claim B (U(1)): correct for (2), but it says nothing about (11) on SU(2)

- Count: diagonal 6 beta p + 2q; four opposite links across spatial faces, two across time faces, two collinear. The window sums give exactly c, so 1/c cancels. `u1.py`: for ANY configuration the sum over window positions is -2 beta (cosh h - 1) sum cos theta_p over time faces (-21.7256987851 on both sides).
- The witness satisfies (11) literally, but Y = e^(-ht) dtheta is closed and not the gradient of a single-valued function. On SU(2) that cannot happen. For true gradients on U(1), sum_f |grad_f Y_e|^2 >= |Y_e|^2 at beta = 0, so there the inequality can hold at small beta.
- T21 line 38 ("holds only because of the curvature term") is wrong as it stands: on SU(2) the rough Laplacian on one-forms alone has lowest eigenvalue 1.

## 4. Windows of physical size, m = K/a, beta -> infinity

**Needed rate.** Let u be an eigenfunction of the link dynamics L with eigenvalue lam on a large torus.
- (2) without (11): put A_e = phi_e grad_e u in (4), phi = 1 on space links, e^(h/2) on time links. All half-step pairs drop out and lam >= k + (cosh h - 1) tau(u) (proved), tau = minus the mean Hessian coupling of unit time neighbours.
  tau is about 2 beta for smooth modes; the measured price of a tilt at beta = 2.5 and 6 is 0.9 to 1.2 times 2 beta (cosh h - 1). So T14 line 3, "at least about beta h^2", is right here.
- With (11) this A is not allowed. The condition is weaker: charge rate Gamma >= D h^2, D = diffusion constant of the slow object. For one instanton D = 1/(2 pi^2) = 0.051 (measured 0.047(6), `diff.log`). No factor beta, but the same power a^2.

**Exponent.** exp(-2 pi^2 beta) = (a Lambda)^(22/3), and 22/3 - 4 = 10/3 is right for SU(2) up to powers of beta; the narrowest point is at size about 1.8 sqrt(beta) a, as T14 lines 7-8 say. Own SU(2) runs, box of fixed physical size, beta = 2.3, 2.4, 2.5, 2.6:
the charge needs 3.5(1), 10.2(5), 36(3), 113(26) sweeps, so a^(-3.5(3)); a^(-2) would give a factor 7, not 32. In units of (2) Gamma is about 2, 0.7, 0.2, 0.07.

**Three arguments, and how far each one reaches**
1. Perturbation theory (T21 line 30). Sound for windows up to about the correlation length; the table supports it. With (11) it needs an adverse pin such as the constant field.
2. One small instanton inside the window (new). For every b and q, with or without (11), and already at the trivial pin, the value is about -30 beta/(m+1)^2 + C/r^2, r = its size, C below 1 (estimate). Classical check, m = 8, trivial pin, r = 2 to 3: -0.43 to -0.51 beta, with (11) -0.42 to -0.50 beta (`sing.log`).
   At fixed K and fixed physical size of the instanton this is negative as beta -> infinity. It reaches windows up to K of order sqrt(beta) times that size. So T21 line 31, "there the only argument is the slow topological charge", is too pessimistic. Without (11) the tilt costs a further -beta h^2, so this alone kills (2) for ALL m at fixed g.
3. Slow charge (T14). Needed only for (11) with still longer windows. (2) + (11) for any m, b, q implies (4) for A = e^chi grad u on every large torus, so m, b, q drop out: Gamma of order a^(10/3) against D g^2 a^2. Sound as an argument.

**Do (11), m or b change it?** (11) lowers the needed rate by the factor 2 pi^2 beta, not the power. By my data the charge would block (11) with g = m(0++) only above beta of about 3 (extrapolated). The choice of m and b does not help.

**Status.** *Proved:* failure for every fixed window, every q/beta >= 0, every h >= 0, also with (11), for beta > beta_0(m,b); so also if m grows slowly enough with beta; the rate condition for (2). *Argument:* items 1 to 3.
*Open:* a proof for m = K/a; a proof that Gamma is smaller than a^2; whether (2) + (11) is true at moderate beta in windows larger than those in the table.

## 5. Verdict

Drop (2), with and without (11), as a route to the mass gap. T21 and T14 are right in substance; their wrong or incomplete steps (section 6) do not change the conclusion. Two things are not refuted:
- **S1, fixed beta.** (2) + (11), integer windows, q = beta, at ONE beta above the known range (beta < 0.22, 97c line 98), with h <= min(a m(0++), sqrt(Gamma/D)) and m >= about 5.5 sqrt(beta/Gamma) (about 6 at beta = 2.3, 19 at 2.5). It would give a volume-independent gap of the lattice theory at that beta.
  It cannot give the continuum gap: h must fall like a^(5/3). First test: beta = 2.3, m = 6 to 8, trial fields as in `con.c`, pins = constant field, instanton tail, thermal. One negative value kills the window.
- **S2, other dynamics.** Replace L by L_G = grad^* G grad, G = 1 + kappa (-D_U^2), D_U = covariant lattice derivative, kappa about 1/a^2. Wanted on large tori for all gauge-invariant u: E sum_e e^(2 chi_e) g_e(u, L_G u) >= k E sum_e e^(2 chi_e) g_e(u,u), g_e = local density of <G grad u, grad v>.
  This still gives (3) by the steps of 97c lines 60-68. On paper small instantons no longer block the charge (the integral of r^(5-22/3) r^2 dr converges at r = 0). The cut into windows has to be derived anew.
  First test: does the charge in this dynamics slow down like a^(-2) for SU(2) at beta = 2.3 to 2.6, or still like a^(-10/3)? One web search found no measurement of this.

## 6. Errors, checks, sources

- Errors I found: T21 line 28 (witness not enough for (11), repaired above); T21 line 31 (too pessimistic); T21 line 38 (role of curvature; the U(1) example does not touch (11)); T14 line 3 (beta h^2 is the rate for (2); with (11) it is D h^2); `pin.c` lines 58-60 leave out e^(-chi) at h > 0 (no visible effect).
- Could not follow: nothing. I followed (2) => (3) in 97c section 2 and found no error. "Nobody has tried it" (97c line 183) agrees with my search of the record; `gap--slow-sectors.md` lines 781 and 933 ask for an adverse pin and say that typical pins are not enough.
- Limits: windows m <= 8 only; the instanton rows use a planted instanton, not equilibrium; step errors up to about 5 % (`fkval.log`). A first version of `con.c` had a bug (components not cleared). The numbers above are from the corrected program; its value at t = 0 agrees with a direct evaluation (16.7(4) and 16.8(2)).
- Only read, not checked: Langevin times scale like 1/a^2 up to a renormalisation factor, and the weight between charge sectors falls with a high power of a ([1105.4749](https://arxiv.org/abs/1105.4749), eq. 3.6, sec. 1); slow charge in SU(3) ([1009.5228](https://arxiv.org/abs/1009.5228)), its diffusion and tunnelling ([1406.4551](https://arxiv.org/abs/1406.4551));
  lattice action of an instanton ([hep-lat/9309009](https://arxiv.org/abs/hep-lat/9309009), eq. 19); a sqrt(sigma) for SU(2) ([hep-th/9812187](https://arxiv.org/abs/hep-th/9812187)); a covariant kernel in HMC, charge not measured ([2112.04556](https://arxiv.org/abs/2112.04556)).
