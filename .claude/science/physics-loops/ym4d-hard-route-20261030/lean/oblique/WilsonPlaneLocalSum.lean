import WilsonPlanePeel

/-! Uniform approximation errors and errors in projection can
be budgeted separately. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.LocalTrial
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response Cylinder
attribute [local instance] Response.countable Response.prob Cylinder.suCompact

variable {N : ℕ} [NeZero N]

variable {ι : Type} [Fintype ι]

theorem combine (L : Slab N) (β : ℝ) (q : ℕ) (f : Obs G N) (g : ι → Obs G N)
    {a D : ℝ} (t : ∀ U, |f U - ∑ j, g j U| ≤ a) (small : ∀ j, err L β q (g j) ≤ D) :
    err L β q f ≤ 8*a^2 + 2*Junction.bill (fun _ : ι => 1) 1*D := by
  let R := Tangent.residue β L (3*q+3)
  let s := ∑ j, g j
  have c : energyOf β (R (f-s)) ≤ (2*a)^2 :=
    Tangent.residual_bound β L _ _ (fun U => by
      simpa only [s,ContinuousMap.sub_apply,ContinuousMap.sum_apply] using t U)
  have d : energyOf β (R s) ≤ Junction.bill (fun _ : ι => 1) 1 * D := by
    unfold s
    rw [map_sum]
    have b := sum_le_sum (s:=univ) (fun i _ => small i)
    have h := Junction.sum_cost ct β (fun _ : ι => (1:ℝ)) (fun i => R (g i))
    simp only [one_smul] at h
    rw [sum_const,card_univ,nsmul_eq_mul] at b
    refine h.trans ?_
    rw [Junction.bill,one_pow,mul_one,mul_assoc]
    exact mul_le_mul_of_nonneg_left b (sum_nonneg fun _ _ => zero_le_one)
  change energyOf β (R f) ≤ _
  rw [show R f = R (f-s) + R s by rw [map_sub,sub_add_cancel]]
  apply (SlabEnergy.triangle ct β _ _).trans
  linarith only [c,d]

def uniformAt (β : ℝ) (t k : ℕ) :=
  ∀ (d : ℕ) (R : Reader ℝ) {ε : ℝ}, 0 < ε →
  ∀ᶠ q : ℕ in atTop, ∀ {N : ℕ} [NeZero N], 2*q+3 < N →
    ∀ L : Slab N, L.a = 5 → L.opposed → t+1 < L.b →
    ∀ (S : Finset (Link N)), Box t k d S → ∀ f : Obs G N, R.uses S f → err L β q f ≤ ε

#print axioms combine
end ObliqueWilson.Time.LocalTrial
