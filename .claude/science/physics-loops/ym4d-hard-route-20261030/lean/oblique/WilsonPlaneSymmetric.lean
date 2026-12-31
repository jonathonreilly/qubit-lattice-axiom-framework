import WilsonPlaneFiniteRadius

/-! The multiplier may combine two changes before the logarithm
is taken. This allows exact cancellation of the linear term. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
variable (r u : Fin 4 → G.Carrier) (δ : ℝ)

def diff (x : Site N) := 1 - relative ct β r x + (1 - relative ct β u x)
def bet (x : Site N) := 1 + δ • diff ct β r u x

variable [IsProbabilityMeasure (law G N β)]

theorem cancel_one (r : Fin 4 → G.Carrier) (x : Site N) (f : Obs G N)
    (h : ∀ U, f (changeLinks r x U) = f U) :
    expect β (f * (1-relative ct β r x)) = 0 := by
  rw [mul_sub,mul_one,map_sub,integral_eq,integral_eq,law_int ct,law_int ct]
  have a (U : Field G N) :
      weight β U * (f * relative ct β r x) U = (fun V => weight β V * f V) (changeLinks r x U) := by
    have e : weight β U * relative ct β r x U = weight β (changeLinks r x U) :=
      mul_div_cancel₀ _ (Real.exp_pos _).ne'
    simp only [ContinuousMap.mul_apply,h]
    rw [mul_left_comm,e,mul_comm]
  simp_rw [a]
  rw [change_int r x (fun V => weight β V * f V),sub_self]

omit [IsProbabilityMeasure (law G N β)] [SecondCountableTopology G.Carrier] in
theorem other_sites (v : Fin 4 → G.Carrier) (x : Site N) (D : Finset (Face N))
    (a : ∀ p ∈ D, x ∉ Local.nbr p.val.1) (U : Field G N) :
    (∏ p ∈ D, bet ct β r u δ p.val.1) (changeLinks v x U) =
      (∏ p ∈ D, bet ct β r u δ p.val.1) U := by
  rw [ContinuousMap.prod_apply,ContinuousMap.prod_apply]
  apply prod_congr rfl
  intro p hp
  simp only [bet,diff,ContinuousMap.add_apply,ContinuousMap.smul_apply,
    ContinuousMap.sub_apply,ContinuousMap.one_apply,
    relative_far ct β r _ (a p hp) (Junction.fixed v x U),
    relative_far ct β u _ (a p hp) (Junction.fixed v x U)]

theorem fair_bets (D : Finset (Face N)) (sep : Response.spaced D) :
    expect β (∏ p ∈ D, bet ct β r u δ p.val.1) = 1 := by
  induction D using Finset.induction_on with
  | empty => rw [prod_empty,unit_mass]
  | @insert p D hp ih =>
    let x := p.val.1
    let f := ∏ y ∈ D, bet ct β r u δ y.val.1
    have far : ∀ y ∈ D, x ∉ Local.nbr y.val.1 := fun y hy =>
      sep y (mem_insert_of_mem hy) p (mem_insert_self _ _) (fun e => hp (e ▸ hy))
    have b (v) := cancel_one ct β v x f (other_sites ct β r u δ v x D far)
    rw [prod_insert hp,mul_comm (bet _ _ _ _ _ _)]
    change expect β (f*(1 + δ • (1-relative ct β r x + (1-relative ct β u x)))) = 1
    rw [mul_add,mul_one,mul_smul_comm,mul_add,map_add,map_smul,map_add,b,b,add_zero,
      smul_zero,add_zero]
    exact ih (fun i hi j hj => sep i (mem_insert_of_mem hi) j (mem_insert_of_mem hj))

#print axioms cancel_one
#print axioms fair_bets
end ObliqueWilson.Time.Information.Patch
