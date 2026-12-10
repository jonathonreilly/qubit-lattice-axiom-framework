Provenance (lead): grok-4.7 --reasoning-effort xhigh, laptop grok CLI, 2026-12-10, FINISH row 2414; copied unchanged from ~/ym4d-lead/grok-check-r7/check.md (home and tmp paths masked); not an audit.

# Check of row 2395 (`library/redo-2022-7.md`)

Provenance: Grok 4.7, reasoning effort xhigh as launched, clone commit `747eddd26567119ab8a8d0855ace235d064e1a45`, Physics commit `a13caa4885f547c8d206265b031ba7649e539fd9`, not an audit. Started 2026-12-10T01:29:30Z. Checker only; author of the redo is gpt-6.2-astra. Verdict derived from primary rows and files before any earlier check of this redo.

Lane (read only): `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.

Task: rule 14 (d) redo run (7) of row 2388. For each PROVED claim: HOLDS, HOLDS WITH NARROWER SCOPE, or FAILS with the first failing line. Re-derive every exact constant (Lean 4.36.0 where finite). Ask whether any negative result rejects more than the exact statement tested. Ask whether the first unproved step is stated correctly and whether it is the crux, an equivalent restatement, or a side step. Ask whether the redo did what item (7) of row 2388 asked.

Row 2395 RESULT (quoted from FINISH.md, not yet checked): PROVED (3I+2K)/5 ≤ 249/250 at bare SU(2) Wilson β=3/10>69/250, uniformly on periodic four-cubes of side at least five. The old absolute-value allowance fails there, and its failure rejects only that sufficient test. Neither band endpoint moves. No E(r)/SeedSA, October entrance or N(r) step follows. The tested statement has no missing step. At β=1 the first unproved extension is the volume-uniform upper edge K≤(1−ε)I for some ε>0.

## Reading notes (not a verdict)

Primary files read before any earlier check of this redo: `library/redo-2022-7.md` (full), `library/test-registry-2022-check.md` item (7) at lines 90 and 106, FINISH rule 14 at line 71, `library/gap-largen-lq5-astra62.md` (row 1726) through the SU(2) specialization at line 314, `library/gap-largen-loopeq-build-astra62.md` lines 40–129 (row 1714), `library/gap-obscheck-strong-astra62.md` F4 at line 81, `library/gap-band-mid-fable.md` F4 at line 116, `library/test-registry-2022.md` S5/F4 at line 60. The row 1747 check was opened only for the quoted SU(2) range and the scope of the negative Rayleigh tests (lines 100–178), because the redo cites those lines as inputs.

Normalization match, re-derived: row 1726 uses \(S=Nb\sum\mathrm{Re}\,\mathrm{Tr}\) and \(H_0=\nabla^*\nabla+(N/2)I\). At \(N=2\), \(b=\beta/4\) makes this the redo's \(S=\beta\sum\tfrac12\mathrm{Re}\,\mathrm{Tr}\) and \(H_0=\nabla^*\nabla+I\). Then \(c=3/2\), \(r=4/3\), \(a=4b/3\), and \(Y_h=0\) so the scalar correction in (1) of row 1726 drops. One unit of \(R\) charges \(4\beta^2 A^2\).

Quaternion identities re-derived and they match the note: \(\mathrm{Re}\,M_h=D_h/6-\tfrac12|\sum X_i|^2\), \(|\mathrm{Im}\,M_h|\le D_h\), and \(\mathrm{Re}(M_h(1-cQ))\le(s_Q^2/6+|c|s_Q)D_h\le\tfrac23 D_h\). The HS/sphere factor \(1/2\) and the Laplacian \(3/2\) produce the parent contribution \(2\beta^2 A^2\). The pointwise lower bound \(\mathrm{Hess}\,S\ge-12\beta I\) is saturated at the identity.

The finite bounds and the resolvent identity for \(k^2\) are re-derived below.

## Verdict

Every PROVED claim in `library/redo-2022-7.md` holds. The redo does what item (7) of row 2388 asked. The negative result rejects only the sufficient scalar test it names. The tested statement has no missing step.

### Item (7)

Row 2388 lines 90 and 106 ask for one named damped or signed operator at a Wilson coupling above \(69/250\), proved strictly contractive or witnessed to fail, with the strong endpoint moving only if the coupling passes \(816009490/10^9\).

The redo names \(T=(3I+2K)/5\) for row 1726's operator \(K\) at bare SU(2) Wilson \(\beta=3/10\). Kernel arithmetic gives \(69/250<\beta<816009490/10^9\). The norm bound \(\lVert T\rVert\le249/250<1\) is a strict contraction. The strong endpoint stays. This is the requested run.

### Claim verdicts

Normalization, CITED from row 1726 and re-checked here. At \(N=2\), \(S=Nb\sum\mathrm{Re}\,\mathrm{Tr}\) and \(H_0=\nabla^*\nabla+(N/2)I\) become the redo's action and \(H_0=\nabla^*\nabla+I\) when \(b=\beta/4\). Then \(c=3/2\), \(r=4/3\), \(a=4b/3\). Line 314 of row 1726 sets \(Y_h=0\), so the scalar correction in its (1) drops. The Hilbert–Schmidt metric is twice the unit-sphere metric: the basis \(T_a=i\sigma_a/\sqrt2\) is HS-orthonormal and \(-\sum T_a^2=(3/2)I\).

1. Lines 11–16, the norm \(\lVert(3I+2K)/5\rVert\le249/250\) on every periodic four-cube of side at least 5, on the whole one-form space and on the cyclic Wilson space, with the covariance tail \(100(249/250)^m\). **HOLDS.**
2. Line 17, the signed return is charged at half the old allowance. **HOLDS.** The proved comparison is an upper bound: the depth-zero parent contributes at most \(2\beta^2 A^2\), and one unit of \(R\) charges \(4\beta^2 A^2\).
3. Line 17, the old absolute-value certificate fails its scalar inequality at this coupling. **HOLDS.** See the scope paragraph below.
4. Lines 29–63, the signed parent estimate. **HOLDS.** Re-derived: \(\mathrm{Re}\,M_h=D_h/6-\tfrac12|\sum X_i|^2\), \(|\mathrm{Im}\,M_h|\le D_h\), and \(\mathrm{Re}(M_h(1-cQ))\le(s_Q^2/6+|c|s_Q)D_h\le(1/6+1/2)D_h=(2/3)D_h\). The sphere/HS factor \(1/2\) and the Laplacian eigenvalue \(3/2\) leave \(1/3\). Summing \(D_h=\sum|X_i|^2\) with \(|X_i|^2=u_i^2/2\), three appearances of each velocity, and six plaquettes per link produces \(2\beta^2 A^2\). The weight split \(1/3\) on a repeated slot and \(1/2\) on a mixed slot partitions the sixteen ordered slots once.
5. Lines 66–73, the substituted bound (1), \(v=24ba(R-1/2)\) and \(u^2=b^2(4/3)k^2\). **HOLDS.** In row 1726, \(R=T_0(1+(g-1)/(Da^2))\) and \(T_0=\sum_{j\ge0}(5a)^j\). The depth-zero term of \(T_0\) is 1. Removing it and inserting the half-unit is \(R-1/2\). The quadratic-form coefficient of that half-unit is \(2\cdot24ba\cdot(1/2)=24ba=2\beta^2\), which matches the signed estimate. Slot derivatives keep the old \(k^2\). The series converges because \(5a=1/2<1\).
6. Lines 77–117, the bounds \(R<211/100\) and \(k^2<367/10\). **HOLDS.** The non-backtracking generating function \(G=(1-s^2)(I-sJ+5s^2 I)^{-1}\) was re-expanded from the recurrence and matches. The diagonal formula \((9/16)k^2=E+(E-s^{-2})h+F h_1\) has numerator identically zero as a polynomial identity in \(s,h,h_1\) (exact rational arithmetic). Because \(E-s^{-2}<0\) and \(F>0\), the lower return \(h\ge24s^4\) and the upper derivative sum bound \(k^2\). An independent breadth-first count on each torus of side \(5,6,7,8,9\) reproduces \([P_n]\) for \(n\le8\) and \([P_4^2]\). The maxima are \(6,366,360,6624\) and \([P_4^2]=9318<10000\). The tail \([P_n]\le[P_4^2]\cdot6\cdot5^{n-9}\) uses the row-sum bound on the symmetric middle factor.
7. Lines 119–133, \(K\le(99/100)I\). **HOLDS.** Row 1726's commutator gives \(B_0^2\ge2\gamma(6b)A^2\) and \(C=1/2+\gamma(6b)\), cited from lines 49–75 (row 1747, item 2, records that lemma as holding). From the quadratic \(4x^2+4\sqrt2\,tx=1\), the test \(4y<1\) and \(32t^2 y<(1-4y)^2\) at \(y=3/40\) gives \(\gamma(6b)>3/40\), so \(C>23/40\). The kernel inequality \((23/40)q^2-vq-u^2>0\) with \(q=99/100\) is the completed-square condition for \(\mathrm{Hess}\,S\le q H_0\). Conjugation by \(H_0^{-1/2}\) gives \(K\le qI\).
8. Lines 135–147, the lower edge, the spectrum of \(T\), and the covariance tail. **HOLDS.** Each ordered slot of \(\mathrm{Re}\,Q\) is at most \(u_eu_f/2\) after the sphere-to-HS conversion. Sixteen slots and six plaquettes give \(\mathrm{Hess}\,S\ge-12\beta I\). With \(H_0\ge I\), \(K\ge-(18/5)I\). The spectrum of \(T\) lies in \([-21/25,249/250]\), so \(\lVert T\rVert\le249/250\). The fixed point of \(z\mapsto(2/5)H_0^{-1/2}dG+Tz\) solves \((I-K)z=H_0^{-1/2}dG\) because \(I-T=(2/5)(I-K)\). Powers \(0\le j<m\) pair to zero, and \((2/5)/(1-249/250)=100\).
9. Lines 152–154, the failed test rejects only itself. **HOLDS.** Details below.

The bearing paragraph at lines 155–161 is labelled CITED / ARGUED in the redo. **HOLDS** as a scope statement. The estimate is a fixed bare coupling \(3/10\), below the yardstick strong endpoint \(816009490/10^9\) (FINISH line 73) and silent on the existential weak endpoint \(y_F>2^{2800}\). It supplies no \(E(r)\), SeedSA, October entrance, or \(N(r)\) statement.

### The negative result, rule 14

The old sufficient test is \(v_{\mathrm{old}}+u^2<C\) with \(v_{\mathrm{old}}=24baR\) and \(u^2=b^2(4/3)k^2\). Nonnegative returns give \(R\ge1/(1-5s)=2\). Row 1726 line 104 gives \(k^2\) nondecreasing in \(a\), so \(k^2\ge k^2(0)=32\). Hence \(v_{\mathrm{old}}+u^2\ge3/5\). The same quadratic test at \(y=1/10\) gives \(C<3/5\). The sufficient inequality fails at \(\beta=3/10\).

That failure rejects this sufficient test. The undamped norm \(\lVert K\rVert\) stays undecided by these bounds. The damped norm is proved separately. Row 1747's negative Rayleigh tests remain the charged large-rank witness and the fixed-exterior witness at \(b\ge1/4\). Here \(b=\beta/4=3/40<1/4\), and the redo does not use those witnesses to reject an operator family. The failure is a K3-style miss of one sufficient test. It stops no broader line.

### First unproved step

The tested statement, the damped contraction at \(\beta=3/10\), has no missing step.

The extension named in the RESULT, a damped contraction at \(\beta=1\), is a further question. At \(\beta=1\), \(a=1/3\) and \(5a=5/3>1\), so this parent-count majorant diverges. The same slot estimate gives the lower edge \(K\ge-12I\). An upper edge \(K\le(1-\varepsilon)I\), uniform on the same cubes, would put the spectrum of \((12I+K)/13\) in \([0,1-\varepsilon/13]\). That upper edge is stated correctly. It is the crux of this \(\beta=1\) extension. It is a side step relative to \(E(r)\)/SeedSA, the October entrance, and \(N(r)\), and item (7) does not ask for it.

### Constants

Re-derived and used: \(\beta=3/10\), \(b=3/40\), \(a=s=1/10\), \(r=4/3\), \(q=99/100\), \(C>23/40\), \(R<211/100\), \(k^2<367/10\), \(2\beta^2=9/50\), \(12\beta=18/5\), spectrum endpoints \(-21/25\) and \(249/250\), tail prefactor \(100\), old sum \(3/5\), and \(5/3>1\) at \(\beta=1\).

Exact Fraction evaluation of the majorants gives \(R\le262701/125000<211/100\), \(k^2\le163241816/4453125<367/10\), and \((23/40)q^2-vq-u^2\ge2811/2000000>0\). The kernel checks are the inequalities, recorded below.

### Lean

Replay folder `"/Volumes/SANDISK SSD/lean-replay/r2414"`, file `F4check.lean`, log `replay.log`. Free memory at both launches was 73 percent (`memory_pressure`). Command `~/.elan/bin/lean -j1 -M 4000 F4check.lean`. Lean 4.36.0. Proof term `of_decide_eq_true` with `with_unfolding_all`. No `native_decide`. The first packing of `damping_budget` did not reduce, and the recovered axiom line contained `sorryAx`; that packing is discarded. The split theorems below pass, and the successful log has no `sorryAx`.

```text
'F4check.short_walks' depends on axioms: [propext, Classical.choice, Quot.sound]
'F4check.walk_budget' depends on axioms: [propext, Classical.choice, Quot.sound]
'F4check.signed_budget' depends on axioms: [propext, Classical.choice, Quot.sound]
'F4check.old_allowance' depends on axioms: [propext, Classical.choice, Quot.sound]
'F4check.damping_budget' depends on axioms: [propext, Classical.choice, Quot.sound]
'F4check.beta_one_series' depends on axioms: [propext, Classical.choice, Quot.sound]
```

`short_walks` checks the five tori. `walk_budget` checks \(R\) and \(k^2\). `signed_budget` checks the coupling window, the half-unit identity \(2\beta^2=9/50\), \(\gamma>3/40\), and the completed square. `old_allowance` checks \(R\ge2\), \(k^2(0)=32\), the sum \(3/5\), and \(C<3/5\). `damping_budget` checks the spectrum and the prefactor 100. `beta_one_series` checks \(5/3>1\).

Cited inputs, read and applied, and not re-proved from the Casimir identities outward: the commutator shape of \(\gamma\) (row 1726, lines 49–75) and the link-index support of \(H_0^{-1/2}\) (row 1714, lines 100–121). The signed return, the substitution, the generating function, the \(k^2\) identity, the counts, and the damping arithmetic are re-derived here.

RESULT: HOLDS. At bare SU(2) Wilson \(\beta=3/10>69/250\), \(\lVert(3I+2K)/5\rVert\le249/250\) on every periodic four-cube of side at least 5; the finite bounds were replayed in Lean 4.36.0 with axioms propext, Classical.choice, Quot.sound. The old absolute sufficient test fails there and rejects only that test. Nothing in the tested statement failed. Its first unproved step is none. The stated \(\beta=1\) extension is blocked at the volume-uniform upper edge \(K\le(1-\varepsilon)I\), which is the crux of that extension and a side step relative to \(E(r)\)/SeedSA, the October entrance, and \(N(r)\).


