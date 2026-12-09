Provenance (lead): grok-4.7 --reasoning-effort xhigh, laptop grok CLI, 2026-12-09, FINISH row 2406; copied unchanged from ~/ym4d-lead/grok-check-r3/check.md (home and tmp paths masked); not an audit.

# Check r2406 — redo-2022-3.md (row 2391) against rule 14 (d) item (3) of row 2388

Grok 4.7, effort xhigh as named in FINISH row 2406, commit 613208b1cd81a1f62edd14c599443a25742b4e0d (lead-wmix, 2026-12-09), not an audit.

Primary text: `library/redo-2022-3.md` (row 2391), FINISH rule 14 at lines 71, item (3) at `test-registry-2022-check.md:82`, merged line at `:102`. No earlier check of this redo was read. Chart geometry was read from `gap-weak-curv-fable.md:33–41,69,116` and the measure identity from `gap-weak-exterior-astra62.md:34–52,132–135,180–186`. Finite checks ran on Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, flags `-j1 -M 4000`, in the replay folder `r2406`. Free memory was 71 percent before the job. SHA-256 of the author's `W6.lean` is `efceaa5d69f40ad2d8c0475e3f90901614999a2d92b057c541196fc728a51dde`, matching the note.

## Verdict

The obstruction at the admitted radius \(s=2^{-100}\) holds. At \(y=2^{240}\) the named linear row exits while every physical plaquette chord stays below \(4s/5\), with probability greater than \(1-2^{-16}\). The relative moving-frame loss at this radius is \(2^{-50}\). Equation (4) as displayed for every \(\rho\le 1/228\) is not established: the first line that drops the square term is `redo-2022-3.md:73`. The same estimates close (4) for \(\rho\le 2^{-13}\), and every radius the rest of the note uses lies in that range. The negatives in lines 111–121 stay inside the statement they test. Step (7) is a side step of one repair, not the weak-floor crux. Item (3)'s obstruction branch was done. The bearing, an explicit weak floor, was not.

## Claims

**Field, curl, and \(f_0\). HOLDS.** Kernel `W6.field`: the doubled coarse curl of \(\alpha\) equals \(2g\), \(|g|=1\), \(g(0,0)=1\), \(\sum g=0\), and \(|a_c|\le 6\), so \(|\alpha_c|\le 3\). Roots are \(R=3\mathbb Z^d\) with offsets in \(\{-1,0,1\}\) (`gap-weak-curv-fable.md:33–41`). The unique inter-cell link leaves at the root's \(+1\) offset. At zero chart coordinate that link equals the coarse link and every internal link is the identity (`gap-weak-exterior-astra62.md:180`). The doubled 12-curl on the \(12\times 12\) slice is then \(2g(m,n)\) on the plaquette based at \((3m+1,3n+1)\) and \(0\) on the other 128 sites. Kernel `W6curl.curlLocation`, including the value \(2\) at \((1,1)\). Directions \(3\) and \(4\) carry angle \(0\), and \(\alpha_1,\alpha_2\) are constant in those directions, so every orientation other than \(12\) has curl \(0\), on every transverse site. Thus \(f_0(p_*)=1\) at \(p_*=(1,1,0,0;12)\), and \(\|f_0\|_2^2=4^2\cdot 12^2=48^2\). Kernel `W6curl.tentOnCurl`: \((A\otimes A)\) applied to this doubled curl equals \(18g\), so \(T=(A\otimes A)/9\) sends \(f_0\) to \(g\). Every nonzero coarse plaquette has angle \(\pm s\), hence chord \(2|\sin(s/2)|\le s\).

**Gram, inverse, and the value \(-4647/43681\). HOLDS.** Kernel `W6.tent`, `W6.inverse`, `W6.response`. The cyclic row of \(K=AA^t\) is \((19,4,0,4)\). The cyclic row of \(K^{-1}\) is \((329,-76,32,-76)/5643\). Each absolute row sum of \(K^{-1}\) is \(1/11\). The central numerator satisfies \(\mathrm{num}\cdot 43681=-4647\cdot 5643^2\) and \(10\cdot\mathrm{num}<-5643^2\), so
\[
f(p_*)=81[(K^{-1}\otimes K^{-1})g]_{00}=-\frac{4647}{43681}<-\frac1{10}.
\]
Weight \(3\) of row \(0\) of \(A\) at site \(1\) is the same kernel fact, so the factor \(81\) is the square of \(9\) coming from \(T^t(TT^t)^{-1}=(A^t K^{-1}\otimes A^t K^{-1})\) times the two weights of \(3\). Columns of \(A\) sum to \(3\) and \(|g|\le 1\), so \(\|f\|_\infty\le 9\cdot(3/11)^2=81/121\). Orthogonality and \(B_V\succeq I\) give \(|x_{*,i}|\le\|f_0\|_2=48\).

**Colour reduction, line 59. HOLDS.** On this \(V\) every coarse angle is parallel to one imaginary unit. For commuting increments the body velocity cancels the background phase, so the \(i\)-component of \(W_V\) equals the flat operator \(W\). Any feasible curvature has \(i\)-component of orientation \(12\) satisfying \(Tf=g\). Its squared norm is at least the minimum just computed, and the Abelian field attains that minimum. The one-site gap is \(f(p_*)-f_0(p_*)<-1-1/10\).

**Derivative bounds (3). HOLDS.** For an imaginary-quaternion path of speed at most \(H\), the exponential formula gives \(|d^j\exp/dt^j|\le H^j\): the order-\(j\) derivative inserts \(j\) copies of the velocity into unit exponentials and integrates over a simplex of volume \(1/j!\). The inverse is the exponential of the negated path, with the same speed. A product's first derivative is at most the sum of the first bounds. Its second derivative is at most the sum of the second bounds plus the square of the sum of the first bounds. The path caps are cited from `gap-weak-curv-fable.md:116`: two prefixes \(24\), two straights \(6\), two transports \(18\), one relative crossing \(3\), total \(51\le 57\); a reconstructed crossing has \(9+9+3=21\) factors beside its collective rotation; a double cut has \(4\cdot 21=84\) increment factors and four rotations. Kernel `W6.stencilBounds` turns those caps into \(|F'|\le 2^{11}H\) and \(|F''|\le 2^{23}H^2\), and into \(|z'|\le 2^8 H\), \(|z''|\le 2^{17}H^2\), \(|w''|\le 2^{19}H^2\). The selected plaquette of each coordinate is conjugate to that coordinate at the identity, so \(B_V\succeq I\).

**Hessian (4). HOLDS WITH NARROWER SCOPE.** The first line that does not cover the displayed range is `redo-2022-3.md:73`. The Hessian of \(1-\mathrm{Re}\,F\) is \(|DFv|^2+\langle F-1,D^2F[v,v]\rangle\). Expanding \(|DF(X)v|^2-|DF(0)v|^2\) produces the cross term they keep and the square \(|DF(X)v-DF(0)v|^2\le 2^{48}\rho^2 H_p^2\), which line 73 omits. The kept linear coefficient is \(3\cdot 2^{35}\rho\). After an overlap of at most \(16\cdot 486<2^{13}\), the square fits under the slack in \(2^{50}\rho\) whenever \(\rho\le 2^{-13}\). Kernel `W6curl.absorbAtRadius`, `W6curl.absorbOverlap` at \(\rho=2^{-100}\), and `W6curl.boxInside`: the box \(|X_i|\le 256s\) and \(s_0=2^{-51}\) both lie under \(\rho=2^{-13}\). On that smaller range,
\[
(1-2^{50}\rho)B_V\preceq D^2S\preceq(1+2^{50}\rho)B_V.
\]
At \(s=2^{-100}\) the relative moving-frame loss is \(2^{50}s=2^{-50}\). The sentence as written for all \(\rho\le 1/228\) remains unproved. No later step uses a radius outside \(\rho\le 2^{-13}\).

**Jacobian, Haar term, and \(s_0\). HOLDS on the same range.** \(|d^2\log|z||\le|z''|+3|z'|^2\le 2^{17}+3\cdot 2^{16}\le 2^{19}\) once \(|z|\ge 1\). The log-determinant bound \(4(2\cdot 57^2+(2\cdot 57)^2)\le 2^{17}\) is kernel `W6.stencilBounds`. Eight faces give \(8(4\cdot 2^{19}+2^{17})\le 2^{26}\), kernel `W6.windowBounds`. The radial second derivative of \(-2\log(\sin r/r)\) is \(2(\csc^2 r-1/r^2)\ge 0\) because \(|\sin r|\le|r|\), and the tangential Hessian coefficient is nonnegative because \(\sin r/r\) decreases on \((0,\pi)\). Dropping that nonnegative term, \(k=y(1-2^{50}s)-2^{26}\) and \(s_0=2^{-51}\) are admissible inside the narrowed range. Kernel: \(2^{206}\ge 2(2^{26}+25\cdot 2^{200})\), so \(ks^2\ge 25\) at \(s=2^{-100}\) and \(y\ge 2^{206}\).

**Centred window budget. HOLDS GIVEN the cited lemma.** The comparison \([(25/3)^{3/2}e^{-11}]<1/1856\) is kernel plus the series: \((25/3)^{3/2}<25\) because \(25<27\), and \(25\cdot 1856\cdot 24^{11}<65^{11}\) (`W6.windowBounds`) together with \(e>65/24\). The partial sum through \(1/8!\) is \(\mathrm{seriesNum}(8)/8!\), and kernel `W6curl.eSeries` is \(24\cdot\mathrm{seriesNum}(8)>65\cdot 8!\). Since \(65/24>2\), the same series gives \(e^{-a}<2^{-a}\). The passage from the window Hessian to Gaussian moments with variance proxy \(1/k\) is cited from `ag1.md:734–777` and `gap-weak-curv-fable-check-astra62.md:47–49`, and was not re-proved here. The degree count \(4(20^2+64)=1856\) is kernel. The exit argument below does not use this budget.

**Action gap (5). HOLDS.** Along \((tx,\exp(it\alpha))\) with \(\max|x_i|\le 256\) and \(|\alpha|\le 3\), (3) applies with \(H=256\). Kernel `W6.fixedRadius`: \(\sqrt{6\cdot 12^4}\le 2^9\), \(\|\phi\|_2\le 2^{28}\), \(\|u-\phi\|_2\le 2^{47}s<1/1000\), and \(|2S/s^2-\|\phi\|_2^2|<1/1000\), all at \(s=2^{-100}\).

**Exit probability (6). HOLDS.** Inside the box, \(\langle i,(WX)_{p_*}\rangle\ge -s\) forces \(\|W(x-x_*)\|_2>1/10\), because \(f-f_0<-11/10\) and the window edge \(-1\) cancels \(f_0(p_*)=1\). A chord \(\ge 4s/5\) forces the same gap, because kernel `W6.response` has \(81\cdot 1000+101\cdot 121<800\cdot 121\), that is \(81/121+1/10+1/1000<4/5\). Orthogonality and (5) give \(2S/s^2\ge E_*+9/1000\) on both pieces. Outside the box one selected plaquette has angle \(>256s\). From \(\sin\theta\ge 2\theta/\pi\) on \([0,\pi/2]\) and \(\pi<4\), \(1-\cos r>r^2/8\), so \(2S/s^2>256^2/4\). Kernel: \(4(1000\cdot 48^2+9)<1000\cdot 256^2\), and \(E_*\le 48^2\). On the product of balls of radius \(r=s\cdot 2^{-60}\), \(\|W(x-x_*)\|_2\le 2^{-40}\) and \(2S/s^2<E_*+2/1000\). The gap in \(S\) is at least \(7s^2/2000\).

The identity \(d\nu_V=\prod_c J_c\,db\) is cited from `gap-weak-exterior-astra62.md:45–52`. On top of it: \(D=9\cdot 27=243\), \(243^4<2^{32}\), \(7<192\), so \(K_0\le 7D^4/192<2^{32}\) and \(\nu(\mathrm{all})\le 2^{32 n_f}\) with \(n_f=1024\). On \(U\), \(|z|\le 2\) and \(|\det D|\le 1\) give \(J\ge 2^{-4}\). For \(r\le 1\), \((\sin r/r)^2\ge 1/4\), so the Haar density is at least \(1/(8\pi^2)\) and a Euclidean \(3\)-ball has mass at least \(r^3/(6\pi)\). From \(\pi<16/3\), this is at least \(r^3/32=2^{-485}\). Kernel `W6.massBounds`: \(36\cdot 1024+485\cdot 61440<2^{25}\), so the prefactor is at most \(2^{2^{25}}\), and \(2000(2^{25}+16)<7\cdot 2^{40}\). With \(ys^2=2^{40}\) and \(e>2\), the product is below \(2^{-16}\). At \(y=2^{240}\) the event in (1) has probability greater than \(1-2^{-16}\), and the same bound holds for every larger \(y\).

**Mean clearance, lines 108. HOLDS on this fibre.** \(P_V(s)\) sits inside the exit set, because \(\max_p|(WX)_p|\le s\) prevents the mark at \(p_*\) from lying below \(-s\). Equation (4) at \(\rho\le 256s=2^{-92}\) makes \(S\) strictly convex on that box. The point \(sx_*\) lies in the box and outside \(P_V(s)\), and its action is strictly smaller than the action on \(P_V(s)\). An interior minimizer would be the unique critical point, which cannot be. The minimizer \(X_P\) is therefore on the boundary, where some row has absolute value \(s\). The conditional law is a Gibbs measure for a continuous action with a unique minimum and a reference measure that charges every relative ball, by the same Jacobian bounds as (6). It concentrates at \(X_P\), so \(\max_p|\mathbb E[(WX)_p\mid P_V(s)]|\to s\).

## What the negatives reject

Lines 111–121 do not reject more than the statement they test. The tested statement, item (3), is one fixed admitted radius: bound the moving-frame loss and the repeat costs, or give an obstruction at that radius. The slope-at-zero price does not decide it.

The note fixes the coarse radius and the linear-window radius equal to this \(s\), on one prescribed \(V\), on one \(12^4\) torus, for the zero-centred chart. For that window it shows that \(\Pr(|(WX)_p|>s)\le 1/1856\) fails at \(y=2^{240}\), that the exit probability tends to \(1\), and that the conditional mean has no fixed positive clearance. Lines 115–121 leave a recentered chart, a gap between the coarse radius and the fine radius, an average over coarse fields, the physical-mark bound (7), both band endpoints, and \(E(r)\)/SeedSA, the October entrance, and \(N(r)\) at their previous standing. The existential floor \(y_F>2^{2800}\) is retained. The slope-at-zero comparison \(326700>313600\) is cited as background and is not the test used to stop the radius.

## First unproved step

Step (7) is stated correctly as a sufficient bare-mark budget for the direct physical-mark repair, and line 119 says that (1) does not decide it. It is a side step. It is not the weak-floor crux, and it is not an equivalent restatement of that crux. The crux named by the bearing is an explicit repeat floor. The note names further inputs after (7): the signed regular error, magnetic derivatives, and the depth-dependent decrement and return. Calling (7) the first unproved step is accurate for that one route.

## Did item (3) get done?

Yes, on the obstruction branch of the exact sentence. At the admitted radius \(s=2^{-100}\le s_0=2^{-51}\), the moving-frame loss is at most \(2^{-50}\), and the zero-centred equal-radius window on this fibre is obstructed. The repeat costs were not bounded. The bearing, an explicit weak floor against \(y_F>2^{2800}\), was not produced, and lines 121 and the RESULT say so. No band endpoint moves.

## Kernel receipts

Author file, replayed here, axiom output verbatim:

```text
'W6.field' does not depend on any axioms
'W6.tent' does not depend on any axioms
'W6.inverse' does not depend on any axioms
'W6.response' does not depend on any axioms
'W6.stencilBounds' does not depend on any axioms
'W6.windowBounds' does not depend on any axioms
'W6.fixedRadius' does not depend on any axioms
'W6.massBounds' does not depend on any axioms
```

Checker file `W6curl.lean` in the same folder (curl location, tent on that curl, series, and the square-term absorption). Same flags, same free-memory reading. Axiom output verbatim:

```text
'W6curl.curlLocation' does not depend on any axioms
'W6curl.tentOnCurl' does not depend on any axioms
'W6curl.eSeries' does not depend on any axioms
'W6curl.absorbAtRadius' does not depend on any axioms
'W6curl.absorbOverlap' does not depend on any axioms
'W6curl.boxInside' does not depend on any axioms
```

`W6extra.lean` repeats the series and the absorption and is likewise axiom-free. No `sorry`, no `native_decide`. The derivative bounds, the Haar convexity, the sine inequalities, and the cited window lemma are written arguments. No floating-point value was used as a proof step.

RESULT: At \(s=2^{-100}\) the obstruction holds: \(f_0(p_*)=1\), \(f(p_*)=-4647/43681\), the relative moving-frame loss is \(2^{-50}\), and at \(y=2^{240}\) the exit probability is greater than \(1-2^{-16}\). Equation (4) holds for \(\rho\le 2^{-13}\) and fails to be established on the displayed range \(\rho\le 1/228\); the first such line is `redo-2022-3.md:73`. The negatives in lines 111–121 do not reject more than this zero-centred equal-radius window on this one fibre. Step (7) is a side step of the direct physical-mark repair, not the weak-floor crux. Item (3)'s obstruction branch was done; the explicit weak floor was not, and no band endpoint moves.
