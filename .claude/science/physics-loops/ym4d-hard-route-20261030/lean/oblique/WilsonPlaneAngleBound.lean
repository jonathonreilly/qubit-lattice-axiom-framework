import WilsonPlaneSecant

/-! Cancel the square of the rotation angle at fixed volume. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N]
variable (d : Step) (j : Fin 3) (dy : 0 < d.y)
variable (β : ℝ) (bp : 1 ≤ β) (small : 160 * (β*d.y) ≤ 1)
variable (L : Slab N) (l : L.a = 5) (op : L.opposed) (i : Fin 4) (hi : i < 2)
variable {q : ℕ} (large : 3 ≤ q) (fit : 2*q+3 < N)

def price (β : ℝ) (q : ℕ) := 51360 * Real.sqrt (110592 * β / (q:ℝ))

include dy bp small l op large fit

theorem small_loss :
    Patch.loss ct β (moveLeg d j i true) L (2*q+3) ≤ price β q * (β*d.y)^2 := by
  have v : 0 < β := by linarith
  have a := rotation_loss d j dy β bp small i L l op large fit
  have p : 0 < (q:ℝ) := by exact_mod_cast (show 0 < q by omega)
  unfold price
  apply le_of_sq_le_sq _ (by positivity)
  rw [mul_pow,mul_pow,Real.sq_sqrt (by positivity)]
  apply le_of_mul_le_mul_left _ p
  refine a.trans (le_of_eq ?_)
  field_simp

include hi in
theorem angle_bound :
    energyOf β (residue β L (2*q+3) (component j i N hi)) ≤
      200 * (β*d.y)^2 + 18 * price β q := by
  let R := residue β L (2*q+3)
  let f := component j i N hi
  let g := probeRatio d j β L i hi
  let a := β*d.y
  have p : 0 < a := mul_pos (by linarith) dy
  have e : a • R f = R (a • f - (g-1)) + R g := by
    rw [map_sub,map_smul,map_sub,show R 1 = 0 from residue_unit _ _ _,sub_zero,sub_add_cancel]
  have b : energyOf β (R (a • f - (g-1))) ≤ (2*(5*a^2))^2 :=
    residual_bound β L _ _ (approximation d j dy β bp small L l i hi)
  have h : energyOf β (R g) ≤ 9 * (price β q * a^2) := by
    refine (transfer β L _ l op (moveLeg d j i true) _ (corrected i hi L l _ β (by omega))
      (fun U => correction_cost d j dy β bp small i _ U (by omega) L hi)).trans ?_
    exact mul_le_mul_of_nonneg_left (small_loss d j dy β bp small L l op i large fit) (by norm_num)
  have w : a^2 * energyOf β (R f) = energyOf β (a • R f) :=
    ((Wave.square (law G N β)).scale a (R f)).symm
  change energyOf β (R f) ≤ 200 * a^2 + 18 * price β q
  apply le_of_mul_le_mul_left _ (sq_pos_of_pos p)
  rw [w,e]
  apply (SlabEnergy.triangle ct β _ _).trans
  linarith only [b,h]

#print axioms small_loss
#print axioms angle_bound
end ObliqueWilson.Time.Tangent
