import Thermal.PathVariance
import Thermal.WordTests
import Thermal.InvariantFamily

/-! The three winding matrices now cost linear path length in the
variational bound. All the tests can use the same basepoint. -/

namespace GapChain.Thermal
open Wilson Kernel
noncomputable section
variable {L : ℕ} {β q : ℝ}

theorem entry_distance (u v : SU2) :
    ∑ k, (asCoords u.val k - asCoords v.val k)^2 = 4 * loss u v := by
  have hu := align_self u
  have hv := align_self v
  simp only [loss,halfTrace_mul_inv_entries,EntrySlot,Fintype.sum_prod_type,Fin.sum_univ_two,
    asCoords,if_true,one_ne_zero,if_false] at hu hv ⊢
  linarith only [hu,hv]

theorem word_changes (x : Vertex (cube L)) (u v : Slice (cube L)) :
    ∑ p, (wordTest p x u - wordTest p x v)^2 ≤
      120 * ∑ j : Fin 3 × EntrySlot, (routeCoord x j.1 L j.2 u - routeCoord x j.1 L j.2 v)^2 := by
  have he : (∑ j : Fin 3 × EntrySlot,
      (routeCoord x j.1 L j.2 u - routeCoord x j.1 L j.2 v)^2) =
      4 * separation (windingData x u) (windingData x v) := by
    rw [Fintype.sum_prod_type,separation,Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => entry_distance (line u x i L) (line v x i L)
  rw [he,← mul_assoc,show (120:ℝ)*4 = 480 by norm_num]
  exact word_step _ _

theorem winding_change (hb : 0 < β) (x : Vertex (cube L)) {u : C(Slice (cube L),ℝ)}
    (hp : ∀ y, 0 ≤ u y) :
    ∑ p, jump β u (wordTest p x) ≤ 2880 * (pathError β L * form β u u) := by
  let R := cube L
  let V (j : Fin 3 × EntrySlot) := stepSquare (routeCoord x j.1 L j.2) * temporal β R
  have hu := mean_mono β hp (k := ∑ p, stepSquare (wordTest p x) * temporal β R)
    (l := (120:ℝ) • ∑ j, V j) (fun y z => by
      simp only [V,ContinuousMap.sum_apply,ContinuousMap.smul_apply,smul_eq_mul,
        ContinuousMap.mul_apply,stepSquare,ContinuousMap.coe_mk,← Finset.sum_mul,← mul_assoc]
      exact mul_le_mul_of_nonneg_right (word_changes x y z) (Real.exp_pos _).le)
  rw [map_sum,map_smul,smul_eq_mul,map_sum] at hu
  refine le_trans (le_of_eq (Finset.sum_congr rfl fun p _ =>
    (mean_jump β u (f := wordTest p x) (word_gauge p x)).symm)) (hu.trans ?_)
  have h (j : Fin 3 × EntrySlot) : pairMean β u (V j) ≤ pathError β L * form β u u :=
    route_mean hb x j.1 (by rcases j with ⟨i,k⟩; fin_cases i <;> exact le_rfl) j.2 hp
  have hw := Finset.sum_le_sum (s := Finset.univ) fun i _ => h i
  rw [Finset.sum_const,Finset.card_univ,nsmul_eq_mul] at hw
  simp only [EntrySlot,Fintype.card_prod,Fintype.card_fin] at hw
  push_cast at hw
  linarith only [hw]

#print axioms entry_distance
#print axioms word_changes
#print axioms winding_change
end
end GapChain.Thermal
