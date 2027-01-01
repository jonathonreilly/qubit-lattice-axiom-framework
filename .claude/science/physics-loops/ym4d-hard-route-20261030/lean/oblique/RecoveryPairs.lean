import RecoveryPoint

/-! A signed test on a single refinement. Both dyadic lags
are fixed before passing to arbitrarily fine meshes. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
variable (L : Mesh) (X : Block L)

def difference (j m n : ℕ) := R j ^ 8 *
  (lag L X n (2^j) - R m ^ 6 * lag L X n (2^(j+m)))

def testAt (j m : ℕ) (c : ℝ) : Prop :=
  ∃ᶠ n in atTop, difference L X j m n ≤ c * lag L X n 1

def PairDips : Prop :=
  (∃ B : ℝ, 0 < B ∧ ∀ᶠ j in atTop, testAt L X j 1 B) ∧
  ∀ m : ℕ, ∀ ε : ℝ, 0 < ε → ∃ᶠ j in atTop, testAt L X j m ε

variable (g : Tables p L X) (ok : Aligned L) (sym : Symmetric L X)

include g ok sym
theorem transfer {j m : ℕ} {c : ℝ} (h : testAt L X j m c) :
    fall p j m ≤ c * (p.u 1).V := by
  rcases (p.u 1).bounds.1.eq_or_lt with w|live
  · have a := sixth p one_pos (show 1 ≤ R j from one_le_pow₀ (by norm_num))
    rw [← w,one_pow,one_mul] at a
    have k : 0 ≤ scaled p (R (j+m)) :=
      mul_nonneg (pow_nonneg (R_pos _).le _) (p.u _).bounds.1
    rw [← w,mul_zero]
    exact mul_nonpos_of_nonneg_of_nonpos (sq_nonneg _) (sub_nonpos.mpr (a.trans k))
  have t := ((dyadic p L X g ok sym live j).sub
    ((dyadic p L X g ok sym live (j+m)).const_mul (R m ^ 6))).const_mul (R j ^ 8)
  have d : Tendsto (fun n => scale p L X n * difference L X j m n) atTop
      (𝓝 (fall p j m)) := by
    rw [show fall p j m = R j^8 * ((p.u (R j)).V - R m^6 * (p.u (R (j+m))).V) by
      unfold fall scaled
      rw [show R (j+m) = R j * R m from pow_add _ _ _]
      ring]
    exact t.congr' (.of_forall fun n => by dsimp [difference]; ring)
  have a := (normalize (still p) origin L X (point_grids p L X g)
    (by rwa [point_value p one_pos])).1
  apply le_of_tendsto_of_tendsto_of_frequently d tendsto_const_nhds
  refine (h.and_eventually a).mono ?_
  rintro n ⟨u,v⟩
  apply (mul_le_mul_of_nonneg_left u (div_pos live v).le).trans
  exact le_of_eq (by field_simp)

theorem flat_of_pairs (h : PairDips L X) : Flat p := by
  obtain ⟨⟨B,hB,t⟩,d⟩ := h
  have pos := (p.u 1).bounds.1
  refine ⟨⟨B*(p.u 1).V+1,by positivity,?_⟩,?_⟩
  · exact t.mono fun j hj => (transfer p L X g ok sym hj).trans (le_add_of_nonneg_right zero_le_one)
  intro m ε he
  have w : 0 < (p.u 1).V+1 := by positivity
  refine (d m (ε/((p.u 1).V+1)) (by positivity)).mono ?_
  intro j hj
  refine (transfer p L X g ok sym hj).trans ?_
  rw [div_mul_eq_mul_div,div_le_iff₀ w]
  linarith

#print axioms transfer
#print axioms flat_of_pairs
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
