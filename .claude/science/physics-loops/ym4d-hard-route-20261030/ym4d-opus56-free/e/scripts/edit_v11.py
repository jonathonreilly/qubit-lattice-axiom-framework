"""attack.md, version 11 = version 10 (work/attack-v10.md) + the corrections after Report L.  Every replacement must match exactly once."""
import io
s = io.open('work/attack-v10.md', encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100])
    s = s.replace(a, b)

# ---------------- Section 0
rep("In the theory constructed in October, a gap follows as soon as the shear part of the two-point function of the stress tensor lies below a fixed constant at **one** distance, or the pressure at **one** temperature (section 3.7, rows 10 and 20). This is a result of run 2456 that FINISH.md does not mention.",
    "In the theory constructed in October, there is a gap if the shear part of the two-point function of the stress tensor lies below a fixed constant at **one** distance; for SU(2) the pressure at **one** temperature will do as well (section 3.7, rows 10 and 20). Both statements are conditional: they need the inputs (H1) to (H6) listed in 3.7. They are results of run 2456 that FINISH.md does not mention.")
rep("all but a small fraction of the partition function is carried by m levels, for any fixed m (Theorem FL, section 4.3;",
    "all but a small fraction of the partition function is carried by m levels, for any fixed m and one n above a bound N_m (Theorem FL, section 4.3; the bound and the fraction are not computed;")
rep("Run 2456 has a proof of the gap for all 0 <= beta <= 17/20 that nobody had reviewed. One of its inequalities is false as printed. A referee found the correct version, and with it the proof stands (section 4.5).",
    "Run 2456 has a proof of the gap for all 0 <= beta <= 17/20 that nobody had reviewed. It is about 1,400 lines long, and I cite it here. One of its inequalities is false as printed. A referee found the correct version, and with it the proof stands (section 4.5); a second referee has gone through all of it again.")
rep("There is a gap if and only if t^8 S(t) -> 0, and a small value at one distance is enough.",
    "There is a gap if and only if t^8 S(t) -> 0. One distance is enough if S(t) is small there by a power more than t^{-8}.")
rep("| 4.4 | Proposition G, the smaller lattice target, with a table for six kinds of box; also a sharper test with two partition functions | PROVED; the numbers of Proposition G in exact arithmetic | The method is run 2456's, and so is the sharper test, which I re-derived and recomputed. Mine: the thresholds for the other shapes, the version without the top eigenvalue, the comparison with Phi. Reports G and K on Proposition G: no failing step, all numbers confirmed |",
    "| 4.4 | Proposition G, the smaller lattice target, with a table for six kinds of box; also a sharper test with two partition functions | PROVED; both have a finite part done by computer, checked by two programs each | The method is run 2456's, and so is the sharper test; its last step has a new proof, by Referee L. Mine: the thresholds for the other shapes, the version without the top eigenvalue, the comparison with Phi. Reports G, K and L: no failing step, all numbers confirmed |")
rep("| 4.5 | The gap for 0 <= beta <= 17/20 | PROVED in run 2456, one repair | Report G; the repair was checked by me and by Report K |",
    "| 4.5 | The gap for 0 <= beta <= 17/20 | CITED from run 2456, where it is proved by hand, with one repair that is proved here | Reports G and L went through the whole proof, each with its own programs; the repair was also checked by me and by Report K |")

# ---------------- 3.5
rep("The third referee counted: for L = 5 this is less than exp(-2*10^27). So if the gap is m, the inequality starts to hold only at a distance of about 10^28/m, and the interval that the theorem then gives\nis much smaller than m.",
    "The third referee counted: for L = 5 this is less than exp(-2*10^27). That count uses only the two lowest energy bands in K; with all bands Referee L finds exp(-4*10^56). So if the gap is m, the inequality starts to hold only at a distance of at least 10^56/m, and the interval that the theorem then gives\nis much smaller than m.")

# ---------------- 4.2, 4.3
rep("| 1/18; 0.064 for T >= 12 (run 2456; re-derived in 4.4) |", "| 1/18 for T >= 3; 0.064 for T >= 7 (4.4) |")
rep("The thresholds in 4.4 are within a factor of 3 to 4 of the bold values.", "The thresholds in 4.4 are within a factor of 2.6 to 4 of the ceilings (6 for the box d, 4d).")
rep("| explicit | me: re-derived in 4.4; its two finite certificates replaced by a direct computation |", "| explicit | me and Referee L: complete proof in 4.4, now for n >= 7 |")
rep("holds at the coupling beta(a,P) for some n >= N_m with na <= rho. Then every vacuum sector of this limit has a gap, with a common lower bound.",
    "holds at the coupling beta(a,P) for some n >= N_m with na <= rho. (For the test of Corollary N read n >= N' and m = k|H|.) Then every vacuum sector of this limit has a gap, with a common lower bound.")

# ---------------- 4.4
rep("It covers all of them with the constants on file, except that (E3) comes out with 1/18.7 (even T) or 1/21.3 (odd T) in place of 1/18 from the table below, and with 1/18 only if T is divisible by 3 or 4. (For T >= 12 the sharper step at the end gives 0.064.) Nobody had reviewed it.",
    "It covers all of them with the constants on file; for (E3) it gives 1/18 for every T >= 3, and the sharper test at the end gives 0.064 for every T >= 7. (A fold of 1/18 means S(T;(2T)^3) <= 0.02859. For T = 3, 4, 5 there are routes from this value, work/scripts/referee_L_routes.py; T = 6 is twice 3.) Nobody had reviewed it.")
i = s.index("*A sharper step that keeps two partition functions (run 2456")
j = s.index("(i) *Comparison with two levels (PROVED).*")
s = s[:i] + """*A sharper test that keeps two partition functions (PROVED; run 2456, Experiments CCCI and CCCII, lines 35835-36110, with a new proof of the last step by Referee L).*

**If n >= 7 and 2 log Z(n,2n,2n,2n) - log Z(2n,2n,2n,2n) <= 0.064, then on every box with sides >= 2n the top eigenvalue is simple and every other one is at most e^{-1/(200N)} times it, N = max(96,2n).**

For a < b put D_b(a;B) = log Z(a;B) - (a/b) log Z(b;B), and f_r(x) = log(1+x) - (1/r) log(1+x^r). This is the value of D_b for two levels with ratio x at time a, if r = b/a. It increases in x on [0,1].

""" + s[j:]
i = s.index("(iii) *The flow.* Go from b to b+1 with three turns")
j = s.index("*It is weaker than the brief's inequality at the same largest box")
s = s[:i] + """(iii) *One step b -> b+1 (PROVED).* Let a = a(b) = floor((8b+11)/14), r = b/a and eps = 1/b. Let D_b(a;B) <= f_r(x) hold for the box B with sides b (or shorter, if a side has reached its final length). Write x = e^u and z = -ru. The step consists of three turns at the time a, which lead to a cap e^{u_3}, and of the passage to the time a(b+1) by (i), which is allowed because a(b) <= a(b+1) <= b.
The new cap at the time a(b+1), for the later period b+1, belongs to z' = -r(1+eps) u_3; the new time drops out. *Claim:* if b >= 96 and z >= 6.815, then z' >= 6.81 + (1+eps)(z - 6.81).

Notation: L(w) = log(1+e^w), phi(u) = f_r(e^u) = L(u) - L(ru)/r, X = x/(1+x), q = x^r, Q = q/(1+q), k = phi'(u) = X - Q, M = log(1+x) + |u|Q, G_r(u) = M/k. All arguments below are <= -3, and 1.7 <= r <= 1.76.

- *One turn.* By (ii) it gives u_1 with phi(u_1) = (1+eps)L(u) - L(ru(1+eps))/r. L is convex, so phi(u_1) - phi(u) <= eps(L(u) + |u|L'(ru)) = eps M. Here phi is convex: k' = X(1-X) - rQ(1-Q), and the second term is at most r x^{r-1}(1+x)^2 < 1/4 of the first. So phi(u + eps G_r(u)) >= phi(u) + eps M >= phi(u_1), that is u_1 <= u + eps G_r(u).
- *G_r increases with u.* With l = log(1+x) one finds M'k - Mk' = X(x-l)/(1+x) + Q^2 - 2XQ + l r Q(1-Q) + |u|QX(r-1-rQ+X). As x >= l >= X and |u| >= 3, this is at least XQ(4r - 5 - 4rQ) > 0.
- *Three turns.* So if G_r(u + 2.7 eps) <= 1.35, then u_3 <= u + 3 eps G_r(u + 2.7 eps), and the claim follows from T := 3r(1+eps) G_r(-z/r + 2.7 eps) <= 6.81. T decreases with z and increases with eps.
- *b >= 2000.* Then 14/(8+11 eps) <= r <= 14/(8-2 eps) lies in [1.7487, 1.7503], and at eps = 1/2000, z = 6.815 one has T <= 6.8046 on this interval. (At r = 7/4: x = 0.020385, q = 0.0010998, M = 0.024457, k = 0.018880, G = 1.2954, T = 6.8044.) This settles all b >= 2000 and all z >= 6.815.
- *96 <= b < 2000 (finite computation).* The exact z' does not decrease when z grows. So if the claim holds at z with the margin m, it holds up to z + m/(1+eps). March in this way from z = 6.815 until T <= 6.81 takes over; this happens at z <= 6.98. All these b together need about 370,000 steps. No step fails, m stays above 3*10^{-6} in both programs named below, and the smallest value of b m is 0.0075, at b = 102, z = 6.815. (Double precision; my program fold_threshold_proof.py and the referee's refL_fold_proof.c agree.)

(iv) *Entry and end.* The hypothesis says D_{2n}(n;(2n)^3) <= 0.032 < f_2(0.0331), so the cap at the time n is 0.0331, and z = -2 log 0.0331 = 6.8164 at b = 2n; the passage to the time a(2n) does not change z. If 2n < 96, go up to b = 96 step by step: the exact values of z at b = 96 are at least 6.8164 for every n >= 7 (same programs; for n = 6 this fails). So z >= 6.815 at b = N.
By the claim (z - 6.81)/b does not decrease from there on, so z >= 6.81 + b/(200N) for all b >= N, and the cap at the time a(b) is at most e^{-a(b)/(200N)}. Take b at least as large as the longest side of the given box. Then S(a(b);B) <= e^{-a(b)/(200N)} < 1, which is the statement. (A side that has reached its final length is left alone. Then the cap does not grow in that turn, because f_r(x) increases with r.) QED

*Where the method ends (GUIDE).* For very large boxes the step is a flow, dz/dlog b = z - 3r G_r(-z/r). Its smallest fixed point is z = 6.8047, at b/a = 1.761. So the fold in the statement cannot be pushed beyond 0.0644 in this way (refL_limit3.c). For the other shapes the ends are (b/a) log Z(a;b^3) - log Z(b;b^3) = 0.0061, 0.0146, 0.0267, 0.294, 0.669 at b/a = 4/3, 3/2, 5/3, 3, 4. In terms of S alone that is 0.0046, 0.0098, 0.0161, 0.103, 0.182, and 0.0327 at b/a = 2. The gain over (G1) is at most about 12 percent in S, which is one or two percent in size.

""" + s[j:]
rep("Let Phi(D) <= 1/100, D divisible by 3. Put F = log Z - fV with f = inf log Z/V. Then F(D^4) = sum_{k>=0} Phi(2^k D)/16^{k+1} <= 0.0006533, because Phi(2x) <= 70 Phi(x)^2. As log Z/V does not increase when a side grows, F(4D/3;(2D)^3) <= (32/3) F(D^4) <= 0.00697,\nso S(4D/3;(2D)^3) <= 0.0070. This is the first condition of the table at d = 2D/3 with room to spare. (The version without the top eigenvalue follows too, because (3/2) 0.00697 < 1/84.) Conversely, at fixed D the number S(4D/3;(2D)^3) is continuous in beta,",
    "Let Phi(D) <= 1/100, D >= 2. Put F = log Z - fV with f = inf log Z/V. Then F(D^4) = sum_{k>=0} Phi(2^k D)/16^{k+1} <= 0.0006533, because Phi(2x) <= 70 Phi(x)^2. Let d be the integer part of 2D/3. Then 3d <= 2D and 2d >= D. As log Z/V does not increase when a side grows, F(2d;(3d)^3) <= (54 d^4/D^4) F(D^4) <= (32/3) F(D^4) <= 0.00697,\nso S(2d;(3d)^3) <= 0.0070. This is the first condition of the table with room to spare, on a box whose sides are at most 2D. (The version without the top eigenvalue follows too, because (3/2) 0.00697 < 1/84.) Conversely, at fixed D the number S(2d;(3d)^3) is continuous in beta,")
rep("Referee K re-derived Proposition G and the parts around it, except the line 3d, 4d and the sharper step, which are later; it found no failing step. The routes for 0.0086, 0.024, 0.0275, 0.092 and 0.165 are this referee's, shorter than mine.",
    "Referee K re-derived Proposition G and the parts around it, except the line 3d, 4d and the sharper test, which are later; it found no failing step. The routes for 0.0086, 0.024, 0.0275, 0.092 and 0.165 are this referee's, shorter than mine. Referee L re-derived all of 4.4 with programs of its own, including the line 3d, 4d. In the sharper test my step (iii) had rested on certificates of run 2456 that I had not read; the complete proof above, and the range n >= 7, are Referee L's.")

# ---------------- 4.5
rep("I checked that repair by hand, and so did a second referee (Report K); for the rest I rely on Report G.",
    "I checked that repair by hand, and so did a second referee (Report K). A third one (Report L) derived the whole proof again and recomputed every count and every estimate with its own programs. I have not done that myself: for everything except the repair I rely on Reports G and L.")
rep("**Theorem (run 2456, (2008), (2013), (2016); PROVED there by hand, with finite counts checked by the Lean kernel; refereed here, one repair).**",
    "**Theorem (CITED: run 2456, (2008), (2013), (2016); proved there by hand, with finite counts checked by the Lean kernel; refereed here, one repair).**")
rep("Also 2 log Z(16;32^3) - log Z(32;32^3) <= 1/100.",
    "Also 2 log Z(16;32^3) - log Z(32;32^3) <= 1/100. (This last statement follows from the first by the rules of 4.4 with the pairs (2,3), (2,4), (3,5), (4,6), (5,8), (6,10), (8,12), (10,16), (13,20), (16,25), (16,32): they give S(16;32^3) <= 0.00481, and the fold is at most 2 log(1+S) <= 0.0096.)")
rep("All c with at most ten links are counted one by one (149,742 classes),", "All c with at most ten links are counted one by one (149,742 of them),")
rep("The proof ends at S(2;3^3) < 0.008121 at beta = 0.85, and the routes to a gap need a value below about 0.00814 with the rate 1/6 (0.0086 with a smaller rate, 4.4). So the printed constants are tight.",
    "The proof ends at S(2;3^3) < 0.008122 at beta = 0.85. The printed routes of run 2456 need a value below about 0.00814 for the rate 1/6; other routes still reach this rate from 0.0082 (31 pairs, refL_seed0082.py), and 4.4 gives a smaller rate from 0.0086. So the room is between one and six percent.")

# ---------------- 11, 12
rep("*Second passes, by me.*", """**Report L (refL.md), on the whole file (version 10), by a referee who was asked to break it.** No failing step in any proof marked PROVED. The first statement that was false as written was a side remark in 4.4 (that the constant 1/18 in (E3) needs T divisible by 3 or 4); it holds for every T >= 3. The one real gap was in the sharper test of 4.4: I had marked it PROVED, but its last step rested on certificates that I had not read.
The referee gave a complete proof, now in 4.4, and extended the range from n >= 12 to n >= 7. I checked that proof line by line and repeated its finite part with my own program (work/scripts/fold_threshold_proof.py). The other points were overclaims in Section 0 (conditions left out in items 2 and 3 and in the row of Theorem VT), the mark of 4.5 (the proof is in another file, so CITED), a missing route in 4.5, and a few numbers. All are corrected.
The referee also derived the whole proof of 4.5 a second time, with its own counts. Its three weakest places: rows 10, 11 and 20 of 3.7 (null energy); the step from the abstract theorems to Yang-Mills, which was read and not compiled; the long numerical chains with small margins.

*Second passes, by me.*""")
rep("No referee has seen that paragraph, nor the last line of the table there. Then I read the whole file again, from the first line to the last.",
    "Then I read the whole file again, from the first line to the last. (viii) After Report L I checked its corrections one by one, with my own programs where they are numbers (work/scripts/referee_L_routes.py), and made them.")
rep("2. The thresholds in section 3 are absurdly small: eps_5 is below exp(-2*10^27).", "2. The thresholds in section 3 are absurdly small: eps_5 is below exp(-2*10^27), and Referee L's fuller count gives exp(-4*10^56).")
rep("5. In 4.5 I rely on Report G for everything except the repair. The printed constants there are tight (0.008121 against 0.00813), and the hand steps with the most weight have no machine check.",
    "5. In 4.5 I rely on Reports G and L for everything except the repair. The printed constants there are tight (0.0081212 against 0.00813), and the hand steps with the most weight have no machine check.")
rep("It cannot become better than exponential in K, because of coherent states, but even exp(C K) would bring the threshold from exp(-10^27) to something that can be written down.",
    "It cannot become better than exponential in K, because of coherent states. For a threshold that can be written down one needs exp(C K) there and a much smaller K in Lemma 6 as well (Report L).")

io.open('work/attack-v11.md', 'w', encoding='utf-8').write(s)
io.open('attack.md', 'w', encoding='utf-8').write(s)
print('written', len(s))
