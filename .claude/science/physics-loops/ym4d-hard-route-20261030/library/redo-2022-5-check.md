Provenance (lead): grok-4.7 --reasoning-effort xhigh, laptop grok CLI, 2026-12-10, FINISH row 2412; copied unchanged from ~/ym4d-lead/grok-check-r5/check.md (home and tmp paths masked); not an audit.

# Check of FINISH row 2412

Provenance: Grok 4.7, effort xhigh as launched in row 2412, clone commit 747eddd26567119ab8a8d0855ace235d064e1a45, Physics commit a13caa4885f547c8d206265b031ba7649e539fd9, not an audit.

Verdict: every PROVED claim in `library/redo-2022-5.md` HOLDS. No PROVED claim FAILS. The one-step certificate dies at the stated rate. The uniform cylinder rate stays open. Its first unproved step is the crux, stated correctly.

## What item (5) asked

Row 2388, `test-registry-2022-check.md` line 86, and the same item at line 104. Exact redo: one explicit alternative, box-uniform minorization or a spatial specification, tested for a uniform rate of the Wilson cylinder transition. A rate certificate. No recorded endpoint moves until a rate is proved.

The reopening text names the one-step form. `gap-obscheck-weak-astra62.md` line 103 gives the example \(P(x,\cdot)\ge\delta\pi(\cdot)\). Line 161 says to reopen box-uniform bounds and spatial specifications. `test-registry-2022.md` line 77 lists the same pair of alternatives.

## Claim verdicts

All line numbers are `library/redo-2022-5.md`.

**Lines 11–18. HOLDS.** At each fixed finite \(\beta>0\), including \(51/50\), on the stationary SU(2) Wilson cylinder whose spatial torus is the cube of side \(2n\), \(n\ge2\): if \(P_n(x,\cdot)\ge\delta_n\nu_n\) for \(\pi\)-almost every incoming slice, with one probability \(\nu_n\) on the gauge-invariant events, then \(\delta_n\le q_\beta^{n^3}\), where \(q_\beta^2=1-e^{-10\beta}r_\beta^8/16\) and \(0<q_\beta<1\). Here \(r_\beta=\int w\,c_\beta\) and \(w=\tfrac12\operatorname{Tr}\). A mass bounded below independently of \(n\) is impossible. The stationary law \(\pi\) is one allowed reference.

**Lines 32–47. HOLDS.** The \(n^3\) marked 1–2 plaquettes at the even corners are link-disjoint. Both incoming tilts are positive, gauge invariant, and absolutely continuous with respect to \(\pi\). Self-adjointness of the product kernel gives
\(\int(\psi/A)b_s P_nf\,dH=\lambda^{-1}\int(Cb_s)hf\,dH\).

**Lines 49–54, applied inside that proof. HOLDS.** The normalized product convolution multiplies a simple plaquette trace by \(r_\beta^4\). Each of the four links contributes one factor, including an inverted link, because \(w(g^{-1})=w(g)\). Disjoint marks factor. With \(a=r_\beta^4/2\), \(Cb_s=\prod_i(1+saW_i)\). For finite \(\beta>0\), \(r_\beta\in(0,1)\), so \(0<a<1/2\).

**Lines 60–102. HOLDS.** The auxiliary joint \(A(y)^2 C(y,z)h(z)\) has \(y\)-marginal \(\mu\propto h\,dH\). Given the other layer and every non-distinguished link, the distinguished links are independent. Each meets four spatial plaquettes and one temporal factor. Each of those five log-weights has oscillation at most \(2\beta\), so the conditional density with respect to Haar is at least \(e^{-10\beta}\) at every group element. Under Haar, the free-link trace has mean \(0\) and second moment \(1/4\). Therefore \(\operatorname{Var}(W_i\mid\mathcal B)\ge e^{-10\beta}/4\). The Cauchy–Schwarz comparison then gives \(q_\beta^2=1-a^2v_\beta=1-e^{-10\beta}r_\beta^8/16\), and testing \(\{f_+\le f_-\}\) against its complement gives \(\delta_n\le q_\beta^{n^3}\).

**Line 108. HOLDS.** A one-step split \(P(x,\cdot)=\delta\nu+(1-\delta)R_x\) contracts essential oscillation by \(1-\delta\). For bounded tests, \(|\operatorname{Cov}_\pi(F,P^tG)|\le\|F-\pi F\|_\infty\operatorname{osc}(G)(1-\delta)^t\).

The integer skeleton of the constants was replayed in Lean. The Haar moment \(1/4\), the eigenvalue \(r_\beta^4\), and the oscillation count \(10\beta\) are written proofs. They are not kernel facts.

## Constants

Wilson weight \(\exp(\beta\sum_p w(U_p))\), with \(w=\operatorname{Re}\) on the unit quaternions, as in `gap-m1r-astra62.md` line 27. Row 1990’s slice factor is \(M=\exp((\beta/2)\sum\operatorname{Re}U_b)\) (`gap-m1r2-astra62.md` lines 108–114). The redo’s \(A\) is that factor. Two slabs restore one spatial weight, so the exponent of \(A^2\) carries coefficient \(\beta\) on each spatial plaquette. The temporal factor carries the same coefficient \(\beta\).

Face count: a direction-1 edge in the spatial three-torus meets two 1–2 faces and two 1–3 faces, and no 2–3 face. Side \(2n\ge4\) keeps those four faces distinct. Log-range of \(\beta w\) on \([-1,1]\) is \(2\beta\). Five factors give \(10\beta\). The density lower bound is \(e^{-10\beta}\). The Haar second moment is \(1/4\), because left multiplication equates the four quaternion coordinates and their squares sum to 1. Thus \(v_\beta=e^{-10\beta}/4\). Then
\(a^2 v_\beta=(r_\beta^4/2)^2\cdot(e^{-10\beta}/4)=r_\beta^8 e^{-10\beta}/16\).

The inequality direction survives the denominator \(1-a^2 m_i^2\le1\): \(\operatorname{Var}\ge v_\beta\ge v_\beta(1-a^2 m_i^2)\).

Coupling placement: \(51/50-1011/1000=9/1000\), so \(51/50>1011/1000\). That is the threshold in (M-1r), `gap-m1r-astra62.md` lines 15–21.

Marked count: \(n\) positions in each of three directions, \(n^3\) cells. The cells \((2i,2j,2k)+\{0,1\}^3\) are disjoint on the torus of side \(2n\). A unit square flips one transverse parity, so it contains at most one distinguished edge.

## Lean 4.36.0

Free memory before the job: 73 percent (`memory_pressure`). Replay folder `/Volumes/SANDISK SSD/lean-replay/r2412/Finite.lean`. Command `~/.elan/bin/lean -j1 -M 4000 Finite.lean`. Version string: `Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`. Import `Init`. Plain `decide` or a proof term. No `native_decide`. No `sorry`.

Kernel output, verbatim:

```text
'R2412.oneLinkBudget' does not depend on any axioms
'R2412.separatedEdges' does not depend on any axioms
'R2412.markedCount' depends on axioms: [propext]
'R2412.namedCoupling' does not depend on any axioms
'R2412.lossFactor' does not depend on any axioms
'R2412.constantAssembly' does not depend on any axioms
'R2412.couplingGap' does not depend on any axioms
'R2412.sixteenSplit' depends on axioms: [propext]
```

The first five theorems are the author’s. Their axiom lines match the receipt in the redo. `constantAssembly` checks \(2\cdot(4+1)=10\), \(2^2\cdot2^2=16\), and \(4+4=8\). `couplingGap` checks \((51\cdot1000-1011\cdot50)\cdot1000=9\cdot(50\cdot1000)\). `sixteenSplit` checks \(n\cdot16=n\cdot4\cdot4\) for every natural \(n\). `propext` appears on the two `calc` proofs.

## Scope of the negative result

The result that can stop a line is the one-step bound above. Its exact statement is: input-independent one-step minorization on this cylinder, spatial side \(2n\) with \(n\ge2\), at one fixed \(\beta>0\), with a common reference on the gauge-invariant events of the slice.

That statement is what the redo uses. Lines 110 and 120 keep the uniform rate, a spatial specification, a several-step common component, and decay of a fixed local test open. The same mass bound applies at couplings \(\le1/32\), where a different estimate might still give a rate. The yardstick endpoints stay \(816009490/10^9\) and existential \(y_F>2^{2800}\) (FINISH.md line 73). No \(E(r)\)/SeedSA, October-entrance, or \(N(r)\) step is claimed.

An \(m\)-step minorization with \(m\ge2\), and a common component that is only required to match on a local algebra too small to see all \(n^3\) marks, remain open. Stopping either of those by this result would go past the statement tested. This redo does not stop them.

## First unproved step

Stated correctly, at lines 112–117. At \(\beta=51/50\), a rate \(m>0\) and a finite \(C_{F,G}\), independent of the torus and of \(t\), such that every pair of bounded local spatial gauge-invariant tests has stationary covariance at most \(C_{F,G}e^{-mt}\) on every large even rectangular spatial torus.

This is the crux. It is the uniform rate of the Wilson cylinder transition, in stationary covariance form, for the local tests (M-1r) names. It is an equivalent restatement of that rate. It is not a side step, and the negative theorem does not reduce it to a smaller lemma.

It is necessary for periodic (M-1r) at this coupling. Row 1990, lines 169–178, passes the even time-circle covariance to \(\langle f,P^tf\rangle_\pi\) at fixed box. (M-1r) also asks for the finite-circle factor \(\min(t,T-t)\) with a constant independent of the time period (`gap-m1r-astra62.md` lines 15–21). The redo states that further obligation in the next sentence. The cylinder rate asked by item (5) is the stationary bound.

## Did the redo do item (5)?

Yes. It tested the box-uniform alternative, in the one-step form named when L4 was reopened, against a uniform rate. The certificate fails, and the failure is proved. The spatial-specification alternative was optional under the word “or”. No rate was proved, so no endpoint moves. That matches the bearing sentence in item (5).

## Sources used, and what was left unread

Read before any earlier check of this redo: FINISH.md rule 14 at line 71 and the yardstick endpoint sentence; rows 2388, 2393, and 2412; the redo, all 182 lines; item (5) and the L4 registry entry; `gap-m1r2-astra62.md` lines 105–178; `gap-m1r-astra62.md` lines 13–79; `gap-obscheck-weak-astra62.md` lines 92–103 and 161; the RESULT line of `gap-m1r51-astra62.md`. The redo’s provenance commit `520bb38a9` is an ancestor of the clone HEAD.

The Perron package is the written argument in row 1990, lines 125–158: a strictly positive continuous symmetric kernel on a compact space, simple positive top eigenfunction. The gauge-averaged temporal kernel agrees with the product convolution on gauge-invariant functions, up to the constant absorbed in \(\lambda\).

PR 10114 was not opened. The eigenvalue it is cited for is re-derived here and is the same identity as `gap-m1r-astra62.md` lines 61–64. The outline locators are not steps of the inequality. No earlier check of row 2393 was read. `scripts/lab_ops.py` is absent from the Physics checkout, which is behind `origin/main`; this claim’s primaries are the lane files above.

RESULT: Every PROVED claim in library/redo-2022-5.md HOLDS, including \(\delta_n\le q_\beta^{n^3}\) with \(q_\beta^2=1-e^{-10\beta}r_\beta^8/16\) and \(0<q_\beta<1\), replayed in Lean 4.36.0 for the integers 10, 16, 8, \(n^3\), and \(51/50-1011/1000=9/1000\). Nothing in the written proof failed. The negative result rejects only input-independent one-step minorization on the side-\(2n\) cylinder. The first unproved step is the box-uniform local cylinder covariance bound at \(51/50\): the crux, stated correctly, equivalent to the uniform rate item (5) asked for. The redo did that one-step test. The rate, both endpoints, and the spatial-specification alternative stay open.
