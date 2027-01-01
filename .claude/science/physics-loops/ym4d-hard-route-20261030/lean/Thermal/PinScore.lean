import Thermal.PinLog

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {β : ℝ} {o : Fin (N 0)} {r d : ℕ} {E : Finset (Site N)}
variable {f g : Config N → ℝ} {ι : Type} [Fintype ι]
variable {F G : ι → Config N → ℝ} {R S : Site N → Prop}

theorem pin_project_score [Nonempty ι] {B : Config N → ℝ} (cb : Continuous B)
    (h : ∀ U, pinUpper β E o r d U (4 * B U) R S)
    (hf : ∀ i, pinTest R (F i)) (hg : ∀ i, pinTest S (G i)) :
    pinScore β F G ≤ pinScore β (fun i => bulkMean β E o r d (F i)) G + 4*wilsonMean β B := by
  let P := bulkMean β E o r d
  let D := pinPair (fun i => P (F i)) G
  let Y := pinPair F G
  have cy : Continuous Y := pin_pair_cont (fun i => (hf i).1) (fun i => (hg i).1)
  have py : ∀ X, 0 < Y X := pin_pair_pos (fun i => (hf i).2.1) (fun i => (hg i).2.1)
  have cd : Continuous D := pin_pair_cont (fun i => bulk_cont β E o r d (hf i).1)
    (fun i => (hg i).1)
  have pd : ∀ X, 0 < D X := pin_pair_pos (fun i => pin_positive β E o r d (hf i).1 (hf i).2.1)
    (fun i => (hg i).2.1)
  have ca := cy.log fun X => (py X).ne'
  have ce := cd.log fun X => (pd X).ne'
  have cs : Continuous (fun X => Real.log (Y X) - Real.log (D X)) := ca.sub ce
  have ht := pin_wilson_order β (bulk_cont β E o r d cs) (cb.const_mul 4)
    (fun U => pin_conditional (h U) hf hg)
  have he : wilsonMean β (fun X => 4 * B X) = 4 * wilsonMean β B := by
    simpa only [zero_add] using ribbon_affine β 0 4 cb
  rw [bulk_project β E o r d cs,pin_wilson_sub β ca ce,he] at ht
  simp only [pinScore,fun i => bulk_project β E o r d (hf i).1]
  dsimp only [Y,D,P] at ht
  linarith only [ht]

theorem pin_score_two [Nonempty ι] {A B : Config N → ℝ} {D : Finset (Site N)} {l k : ℕ}
    (ca : Continuous A) (cb : Continuous B)
    (ha : ∀ U, endRatio β E o r d U (A U)) (hb : ∀ U, endRatio β D o l k U (B U))
    (hsep : r+d < l)
    (hf : ∀ i, pinTest (fun x => ribbonHeight o x ≤ r) (F i))
    (hg : ∀ i, pinTest (fun x => l+k ≤ ribbonHeight o x) (G i)) :
    pinScore β F G ≤ pinScore β (fun i => bulkMean β E o r d (F i))
      (fun i => bulkMean β D o l k (G i)) + (4 * wilsonMean β A + 4 * wilsonMean β B) := by
  have hc (i) : pinTest (fun x => r+d ≤ ribbonHeight o x) (G i) :=
    ⟨(hg i).1,(hg i).2.1,fun V W he => (hg i).2.2 V W fun e h => he e (by omega)⟩
  have hp (i) : pinTest (fun x => ribbonHeight o x ≤ l) (bulkMean β E o r d (F i)) :=
    pin_extend β E o r d (hf i) (fun _ h => h.trans hsep.le)
  have t := pin_project_score ca (fun U => pin_upper (ha U)) hf hc
  have u := pin_project_score cb (fun U => pin_reverse (pin_upper (hb U))) hg hp
  rw [pin_score_comm β G,pin_score_comm β (fun i => bulkMean β D o l k (G i))] at u
  linarith only [t,u]

#print axioms pin_project_score
#print axioms pin_score_two
end
end GapChain.Thermal
