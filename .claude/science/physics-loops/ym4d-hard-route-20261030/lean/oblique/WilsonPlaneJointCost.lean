import WilsonPlaneSymmetric

/-! A variance bound using the size of the combination. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
variable {ct : Continuous G.normalizedRealTrace} {β : ℝ}
  [IsProbabilityMeasure (law G N β)] (Q : Plan ct N β)
variable (r u : Fin 4 → G.Carrier)

theorem wagers {B : ℝ} (bp : 0 < B) (D : Finset (Face N))
    (sep : Response.spaced D) (ne : D.Nonempty)
    (bd : ∀ p ∈ D, ∀ U, |diff ct β r u p.val.1 U| ≤ B)
    {d : ℝ} (hd : 0 ≤ d) (hit : ∀ p ∈ D, d ≤ Q.val (diff ct β r u p.val.1)) :
    D.card * (d^2/(8*B^2)) ≤ expect β (work ct N β) - Q.val (work ct N β) := by
  have le : d ≤ B := by
    obtain ⟨p,hp⟩ := ne
    have t := Q.order (f:=diff ct β r u p.val.1) (g:=B • (1 : Obs G N)) (fun U => by
      rw [ContinuousMap.smul_apply,ContinuousMap.one_apply,smul_eq_mul,mul_one]
      exact (abs_le.mp (bd p hp U)).2)
    rw [map_smul,Q.mass,smul_eq_mul,mul_one] at t
    exact (hit p hp).trans t
  let a := d/(4*B^2)
  have ap : 0 ≤ a := by unfold a; positivity
  have small : a*B ≤ 1/2 := by unfold a; field_simp; linarith
  let c (p : Face N) := a • diff ct β r u p.val.1 - (2*(a*B)^2) • (1 : Obs G N)
  have b (p) (hp : p ∈ D) (U : Field G N) :
      0 < bet ct β r u a p.val.1 U ∧ c p U ≤ Real.log (bet ct β r u a p.val.1 U) := by
    let x := diff ct β r u p.val.1 U
    have e : |a*x| ≤ a*B := by rw [abs_mul,abs_of_nonneg ap]; exact mul_le_mul_of_nonneg_left (bd p hp U) ap
    have h := log_gain (e.trans small)
    refine ⟨h.1,le_trans ?_ h.2⟩
    have k := pow_le_pow_left₀ (abs_nonneg _) e 2
    rw [sq_abs] at k
    change a*x - 2*(a*B)^2 * 1 ≤ _
    linarith only [k]
  let f := ∏ p ∈ D, bet ct β r u a p.val.1
  have pf (U : Field G N) : 0 < f U := by
    unfold f
    rw [ContinuousMap.prod_apply]
    exact prod_pos (fun p hp => (b p hp U).1)
  have pos (U : Field G N) : 0 < (wt (N:=N) ct β*f) U := mul_pos (Real.exp_pos _) (pf U)
  have free : expect β f = 1 := fair_bets ct β r u a D sep
  rw [integral_eq,law_int ct] at free
  change _ / Split.Z G N β = (1:ℝ) at free
  rw [div_eq_iff (Z_pos G ct N β).ne',one_mul] at free
  have price := Q.price _ pos free
  have t := Q.order (f:= work ct N β + ∑ p ∈ D, c p)
    (g:=logs (wt (N:=N) ct β * f) pos) (fun U => by
      change Real.log (wt (N:=N) ct β U) + _ ≤ Real.log (wt (N:=N) ct β U * f U)
      rw [Real.log_mul (show 0 < wt (N:=N) ct β U from Real.exp_pos _).ne' (pf U).ne']
      apply add_le_add le_rfl
      unfold f
      rw [ContinuousMap.sum_apply,ContinuousMap.prod_apply,Real.log_prod
        (fun p hp => (b p hp U).1.ne')]
      exact sum_le_sum (fun p hp => (b p hp U).2))
  rw [map_add,map_sum] at t
  apply le_trans _ (le_sub_iff_add_le'.mpr (t.trans price))
  rw [← nsmul_eq_mul,← sum_const]
  apply sum_le_sum
  intro p hp
  unfold c
  rw [map_sub,map_smul,map_smul,Q.mass,smul_eq_mul,smul_eq_mul,mul_one]
  apply le_trans _ (sub_le_sub (mul_le_mul_of_nonneg_left (hit p hp) ap) le_rfl)
  unfold a
  exact le_of_eq (by field_simp; ring)

#print axioms wagers
end ObliqueWilson.Time.Information.Patch
