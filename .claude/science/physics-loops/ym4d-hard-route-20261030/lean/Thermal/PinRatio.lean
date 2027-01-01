import Thermal.PinTest

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {β : ℝ} {o : Fin (N 0)} {r d : ℕ} {E : Finset (Site N)}
variable {f g : Config N → ℝ} {ι : Type} [Fintype ι]
variable {F G : ι → Config N → ℝ} {R S : Site N → Prop}

def pinUpper (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (U : Config N) (b : ℝ) (R S : Site N → Prop) :=
  ∀ f g : Config N → ℝ, pinTest R f → pinTest S g →
    bulkMean β E o r d (f*g) U ≤
      Real.exp b * (bulkMean β E o r d f U * bulkMean β E o r d g U)

theorem pin_upper {U : Config N} {b : ℝ} (h : endRatio β E o r d U b) :
    pinUpper β E o r d U (4*b) (fun x => ribbonHeight o x ≤ r)
      (fun x => r+d ≤ ribbonHeight o x) := by
  rintro a c ⟨ca,pa,ha⟩ ⟨cc,pc,hc⟩
  exact (bulk_log_le (pin_positive β E o r d (ca.mul cc)
    (fun X => mul_pos (pa X) (pc X)) U) (mul_pos (pin_positive β E o r d ca pa U)
      (pin_positive β E o r d cc pc U))).mp
    (le_trans (le_abs_self _) (bulk_ratio h ha hc ca cc pa pc))

theorem pin_reverse {U : Config N} {b : ℝ} (h : pinUpper β E o r d U b R S) :
    pinUpper β E o r d U b S R := by
  intro a c ha hc
  rw [mul_comm a,mul_comm (bulkMean _ _ _ _ _ a _)]
  exact h c a hc ha

theorem pin_normalize [Nonempty ι] {U : Config N} {b : ℝ}
    (h : pinUpper β E o r d U b R S)
    (hf : ∀ i, pinTest R (F i)) (hg : ∀ i, pinTest S (G i)) :
    let a := fun i => bulkMean β E o r d (F i) U
    bulkMean β E o r d (fun X => pinPair F G X / pinPair (fun i _ => a i) G X) U ≤
      Real.exp b := by
  let P (f : Config N → ℝ) := bulkMean β E o r d f U
  let a := fun i => P (F i)
  have ha (i) : 0 < a i := pin_positive β E o r d (hf i).1 (hf i).2.1 U
  let D := pinPair (fun i _ => a i) G
  have pd (X) : 0 < D X := pin_pair_pos (fun i _ => ha i) (fun i => (hg i).2.1) X
  let T (i : ι) (X : Config N) := G i X / D X
  have ht (i) : pinTest S (T i) := pin_divide a ha hg i
  have eq : (fun X => ∑ i, a i * T i X) = (fun _ => 1) := by
    funext X
    simp only [T,← mul_div_assoc,← Finset.sum_div]
    exact div_self (pd X).ne'
  have one : (∑ i, a i * P (T i)) = 1 := by
    dsimp only [P]
    simp_rw [← pin_scale]
    rw [← pin_sum β E o r d (fun i X => a i * T i X)
      (fun i => (ht i).1.const_mul _),eq,pin_constant]
  have rel : (fun X => pinPair F G X / D X) = (fun X => ∑ i, (F i * T i) X) := by
    funext X
    simp only [pinPair,Finset.sum_div,Pi.mul_apply,T,mul_div_assoc]
  change P (fun X => pinPair F G X / D X) ≤ _
  rw [rel,show P _ = ∑ i, P (F i * T i) from
    pin_sum β E o r d (fun i => F i * T i) (fun i => (hf i).1.mul (ht i).1) U]
  calc
    _ ≤ ∑ i, Real.exp b * (a i * P (T i)) := Finset.sum_le_sum fun i _ => h _ _ (hf i) (ht i)
    _ = _ := by rw [← Finset.mul_sum,one,mul_one]

#print axioms pin_upper
#print axioms pin_reverse
#print axioms pin_normalize
end
end GapChain.Thermal
