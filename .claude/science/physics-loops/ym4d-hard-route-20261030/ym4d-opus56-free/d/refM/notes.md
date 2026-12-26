# Referee M: notes on Section 5 of attack.md (Route T)

Started 2026-12-23. Not opened before the verdict: Section 7 of attack.md, work/ref*, work/audit*, work/bak, work/notes.

## Pass 1 (on paper, whole text of Sections 1, 2, 5)
- Sec 1: Lemma 1.1-1.3, Thm 1 (a)-(d) rederived. Psi_2(1/50)=5.10e-3 <= 13/2500=5.2e-3 ok.
- Lemma 7.2 rederived: ok (s even, t=s/2, A^2<=A, K symmetric, sig measure preserving, 2N-s>=s).
- (5.3) prefactor rederived: 4*(1/2)*(2pi^2)^{-3v} det(L0)^{1/2}(2pi/beta)^{9v/2}(detQ_V/detL0)^{-1/2} ok.
- (5.5) rederived: s^{12}=det(RR*) from the change of measure on ker R. ok
- (e): densities rederived, ta, v ta^2 ok; total = (Bs)^C kappa^{-v} exp(3/2 v h0 + 3 v I) ok.
- (f)(i): A_1 Z* om_1 = 4 rederived; equivalent to det(H_perp) det(L0)^2 = det(t*t) det(Q_V). ok
- (f)(ii),(iii),(iv): ok on first pass. constants order K_3 (from H>=s^{-C}, s^4 tau), C_4 (from |H|/c_2), K_2>2K_3+10.
- Step 3, 4, 5, 6: ok on first pass.

## Candidates to look at again
- Table in Sec 0 says "for ALL base sizes", Cor 7.1 only base sides >= 8s. (wording)
- W(0) multiple of identity, derivative bounds of W up to order 5: does the draft give them?
- "8r+8 < s/2 - 1"

## Numerics done (own programs in work/refM/src)
- det_id.c mode 0: det(H_perp)det(L0)^2=|t|^2 det(Q_V), one colour, 13 cases (W=1, 1+0.3lap, random real 6x6 kernel), residual <= 1e-12. OK
- det_id.c mode 1: (5.5) per colour, 27 cases s=2,3,4, phases 0/random/small, 3 kinds of W, residual <= 5e-12. OK
- chain.c: Lemma 7.2 exact on 272 113 random chains with/without flip, no violation, worst ratio 1.0.
- phig.py: Phi_G from determinants = formula (2.2) (3 lattices), Phi_G(4n)=0.0029,0.00098,0.00062,...0.00033 (n=2..24). Remark 2.3.1 ok.
- det_id mode 2: log det H - 2 v I per colour (W=1): s=2,3,4: -5.295,-4.625,-4.06 (zero phases): grows like +log s, consistent with Step 2 (d).
- MAIN THEOREM: no failing step so far. Next: Section 5.4 against the draft and the release.

## Section 5.4 checks (pass 1)
- Lemma (calendars): rederived from Wait.engine/Program.exhaust/Bar.bill. Correct: M is used only in (vol), minLength<=4(M+i+1), AsDivisors. bill(j0,x)<=C0 L^{C0} e^x ok.
- "every sufficiently large B is admissible": Bar.exists_above states only "some value >= b"; but Bar's three fields are upward closed, so ok.
- himalayasV has the quantifier form claimed. matrixClockWithOrdinaryPanels itself is existential; the order is only inside its proof (originalMatrixPanelCampaign).
- W(0)=wI: proved in draft sec 635; derivative bounds up to 5: (2271). OK
- (G1): direct chord term unclipped in F^q (sec 625). OK

## Pass 2 (line by line again), status: main text of 5.1-5.3: NO failing step found.
Mismatches in wording found so far:
- line 23 (table): "for ALL base sizes" but Cor 7.1 (line 586): "ALL base sides >= 8 s". Smaller base sides not covered by any argument in Sec 5.
- line 755 "The draft claims all of them" vs item 2 (line 763ff): equivariance in (S1) is NOT in the draft (only in law); also zeta as local function of (U,xi) is the author's addition.
- line 1146 "no longer necessary to go into the proofs of the release" vs 5.4: minLength equality "is read off from the source and not from a statement".
- gridsum.c: Step 2(a): sum h - v h0 -> 0 (s=4..24, 4 shifts, W(0)=1.3*1, random real kernel); with W(0) not scalar the sums differ by constants of order 0.1. log sum: O(log s). OK
- toy.py: variance inequality (chaos 1,2,3; blocks) min ratio 1.48>=1; square-root identity exact to 1e-13.
- mineig.c: lambda_min(H_perp) = 0.141 (2^4), 0.0083 (4^4); as the file says.
- minLength: only Period.lean raises it; cushion takes it as a parameter (0 at the use). Claim ok.

## VERDICT FIXED (before opening Section 7 / work/ref* / work/audit*): 
No failing step in 5.1-5.3 (Prop 5, Thm 7, Cor 7.1, Lemmas 7.2, 7.3, Steps 1-6). Kill test U(1): first failure at Step 2 (b) = (5.3) through Sec 2.2 Step 3 (i) (|g1g2+g2g1| cannot be small); file names the right step.
Wording errors only: line 23 (ALL base sizes), line 751 (draft claims all of them, every compact simple group: twisted boxes only for SU(n) in draft sec 653ff; equivariance and local forward drawing of zeta not in the draft), line 1146.
One-site check by hand: Z*(1^4,twist)=pi^-6 (pi/2beta)^{9/2} from direct integration = 2 kappa/128. OK

## After the verdict (Section 7 l. 926-1067 and work/auditK/notes.md opened only now)
- Third pass over 5.1-5.3, line by line: verdict unchanged, no failing step.
- auditK/notes.md covers Lemma 1094 only (ordinary boxes); no occurrence of twisted boxes, equivariance, or the local drawing of zeta. So "audited once" (l. 751) and "survived one audit" (l. 762) do not cover: (S2) with a twist (draft sec 653-659, Lemma 1126, G = SU(n) only, l. 37114), equivariance in (S1) (draft l. 37244: "No equivariance of a chosen Borel sampler with a fixed reverse seed is being assumed"), zeta as a local function of (U, xi).
- Referee L's point 1 (base sides between 8s and 2s m(eta)) was repaired in Cor 7.1 but the table (l. 23) still says "ALL base sizes".
- Draft (2326): sides s*powers of two, s divisible by 8. For m = 4 the proof uses only sides s, 2s, 8s, 16s: harmless.
