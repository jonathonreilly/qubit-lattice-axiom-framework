import WilsonPlaneCompensate

/-! Charge all separated sites to a single surface bill. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
variable {ct : Continuous G.normalizedRealTrace} {β : ℝ}
  [IsProbabilityMeasure (law G N β)] (Q : Plan ct N β)
variable (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1)
  (r : Fin 4 → G.Carrier)
include tr

theorem gain (D : Finset (Face N)) (sep : Response.spaced D) {δ : ℝ}
    (h : |δ| * cap β ≤ 1/2) :
    (∑ p ∈ D, Q.val (Junction.charge ct β r δ p.val.1)) ≤
      expect β (work ct N β) - Q.val (work ct N β) := by
  let f := ∏ p ∈ D, Junction.factor ct β r δ p.val.1
  have pf (U : Field G N) : 0 < f U := by
    unfold f
    rw [ContinuousMap.prod_apply]
    exact prod_pos (fun p _ => (Junction.lower ct β r tr h p.val.1 U).1)
  have pos (U : Field G N) : 0 < (wt (N:=N) ct β*f) U := mul_pos (Real.exp_pos _) (pf U)
  have a := Q.price _ pos (no_cost ct β r δ D sep)
  have b := Q.order (f:= work ct N β + ∑ p ∈ D, Junction.charge ct β r δ p.val.1)
    (g:=logs (wt (N:=N) ct β * f) pos) (fun U => by
      change Real.log (wt (N:=N) ct β U) + _ ≤ Real.log (wt (N:=N) ct β U * f U)
      rw [Real.log_mul (show 0 < wt (N:=N) ct β U from Real.exp_pos _).ne' (pf U).ne']
      apply add_le_add le_rfl
      unfold f
      rw [ContinuousMap.sum_apply,ContinuousMap.prod_apply,Real.log_prod
        (fun p _ => (Junction.lower ct β r tr h p.val.1 U).1.ne')]
      exact sum_le_sum (fun p _ => (Junction.lower ct β r tr h p.val.1 U).2))
  rw [map_add,map_sum] at b
  exact le_sub_iff_add_le'.mpr (b.trans a)

theorem budget {n q : ℕ} (fit : n+2 ≤ N) (sw : Swept Q (n+1) q)
    (D : Finset (Face N)) (sep : Response.spaced D) {d : ℝ} (hd : 0 ≤ d) (small : d ≤ 1)
    (hit : ∀ p ∈ D, d ≤ 1 - Q.val (relative ct β r p.val.1)) :
    D.card * d^2 ≤ 4096 * |β| * cap β ^ 2 * ((n:ℝ)+1)^3 := by
  have c : 0 < cap β := Real.exp_pos _
  let δ := d/(4*cap β^2)
  have dp : 0 ≤ δ := by unfold δ; positivity
  have b : |δ| * cap β ≤ 1/2 := by
    rw [abs_of_nonneg dp]
    unfold δ
    field_simp
    linarith only [small,cap_ge β]
  have a := (gain Q tr r D sep b).trans (surface Q tr fit sw)
  have u : ∑ _p ∈ D, d^2 / (8 * cap β^2) ≤ 512 * |β| * ((n:ℝ)+1)^3 := by
    apply le_trans _ a
    apply sum_le_sum
    intro p hp
    rw [Junction.charge,map_sub,map_smul,map_smul,map_sub,Q.mass,smul_eq_mul,
      smul_eq_mul,mul_one]
    apply le_trans _ (sub_le_sub (mul_le_mul_of_nonneg_left (hit p hp) dp) le_rfl)
    unfold δ
    exact le_of_eq (by field_simp; ring)
  rw [sum_const,nsmul_eq_mul,← mul_div_assoc,div_le_iff₀ (by positivity)] at u
  linarith only [u]

#print axioms gain
#print axioms budget
end ObliqueWilson.Time.Information.Patch
