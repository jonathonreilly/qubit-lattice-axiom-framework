import Thermal.Replacements

/-! Subtract the undifferentiated feature times the observable.
The no-replacement term combines with the two cross terms to
produce the negative squared change of the observable. -/

namespace GapChain.Thermal
open Kernel Filter Topology
noncomputable section
variable {X I J : Type*} [TopologicalSpace X] [CompactSpace X]

variable [Fintype I] [Fintype J] [DecidableEq I] [DecidableEq J]

def wordForm (a : ℝ) (v : I → J → C(X,ℝ)) (c : (I → J) → ℝ) (f : C(X,ℝ)) :=
  arrayForm (fun i => match i with
    | none => -f
    | some j => ContinuousMap.const _ (c j)) (prodJets a v)

theorem wordForm_gram {a : ℝ} (ha : 0 < a) (v : I → J → C(X,ℝ)) (c : (I → J) → ℝ) (f : C(X,ℝ)) :
    wordForm a v c f ∈ closure {q | FiniteGram q} :=
  form_gram _ (prodJets_gram ha v)

theorem wordForm_eval [Nonempty J] (a : ℝ) (v : I → J → C(X,ℝ)) (c : (I → J) → ℝ)
    (f : C(X,ℝ)) (hf : ∀ x, readWord c (rawValue v x) = f x) (x y : X) :
    wordForm a v c f (x,y) = wordWeight a v (x,y) *
      (f x * f y - f x ^ 2 - f y ^ 2 + ∑ r : I → Option J,
        chargeWord a r * readWord c (withChanges (rawValue v y) r) *
          readWord c (withChanges (rawValue v x) r)) := by
  have hu : ∀ j : I → J, prodJets a v (some j) none (x,y) = wordWeight a v (x,y) * monoValue (rawValue v y) j := fun j => (prodJets_rows a v x y j).2.1
  have hv : ∀ j : I → J, prodJets a v none (some j) (x,y) = wordWeight a v (x,y) * monoValue (rawValue v x) j := fun j => (prodJets_rows a v x y j).2.2
  have hw := (prodJets_rows a v x y (Classical.arbitrary (I → J))).1
  simp only [wordForm,arrayForm,ContinuousMap.sum_apply,ContinuousMap.add_apply,Fintype.sum_option,
    ContinuousMap.mul_apply,ContinuousMap.comp_apply,ContinuousMap.fst_apply,
    ContinuousMap.snd_apply,ContinuousMap.neg_apply,ContinuousMap.const_apply,hw,hu,hv,
    Finset.sum_add_distrib,contract_jets]
  have he (z : X) (b : ℝ) :
      (∑ j, -f z * c j * (b * monoValue (rawValue v z) j)) = -f z * b * f z := by
    conv_rhs => rhs; rw [← hf z]
    rw [readWord,Finset.mul_sum]
    exact Finset.sum_congr rfl fun _ _ => by ring
  have he' (b : ℝ) :
      (∑ j, c j * -f y * (b * monoValue (rawValue v y) j)) = -f y * b * f y := by
    conv_lhs => arg 2; ext j; rw [mul_comm (c j) (-f y)]
    exact he y b
  rw [he,he']
  ring

theorem charge_bound {a : ℝ} (ha : 0 < a) (x y : I → J → ℝ) (c : (I → J) → ℝ)
    (hx : ∀ r, |readWord c (withChanges x r)| ≤ 1)
    (hy : ∀ r, |readWord c (withChanges y r)| ≤ 1) :
    (∑ r : I → Option J, chargeWord a r * readWord c (withChanges y r) *
          readWord c (withChanges x r)) ≤
      (1+Fintype.card J * a⁻¹)^Fintype.card I - 1 + readWord c y * readWord c x := by
  let z : I → Option J := fun _ => none
  rw [← charge_sum,← Finset.sum_erase_add _ _ (Finset.mem_univ z),
    ← Finset.sum_erase_add _ (chargeWord a) (Finset.mem_univ z)]
  have hz (w : I → J → ℝ) : withChanges w z = w := rfl
  have h₁ : chargeWord a z = 1 := by simp [chargeWord,z,tariff]
  rw [h₁,hz,hz,one_mul,add_sub_cancel_right]
  refine add_le_add_left (Finset.sum_le_sum fun r _ => ?_) _
  have hp : 0 ≤ chargeWord a r := Finset.prod_nonneg fun i _ => by
    cases r i <;> simp [tariff,ha.le]
  have hh := mul_le_mul (hy r) (hx r) (abs_nonneg _) (by norm_num)
  rw [← abs_mul,one_mul] at hh
  rw [mul_assoc]
  exact mul_le_of_le_one_right hp ((le_abs_self _).trans hh)

#print axioms wordForm_gram
#print axioms wordForm_eval
#print axioms charge_bound
end
end GapChain.Thermal
