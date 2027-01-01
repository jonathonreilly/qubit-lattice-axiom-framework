import Thermal.PinCover

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {X : Type} [TopologicalSpace X] [CompactSpace X] [Nonempty X]

/-- Approximate a strictly positive kernel multiplicatively. A small
strictly positive correction keeps all the one-variable tests admissible. -/
theorem pin_approx (H : C(X × X,ℝ)) (hp : ∀ z, 0 < H z) {δ : ℝ} (hd : 0 < δ) :
    ∃ (s : Finset X) (_ : Nonempty s) (f g : s → C(X,ℝ)),
      (∀ i x, 0 < f i x) ∧ (∀ i y, 0 < g i y) ∧
      ∀ x y, Real.exp (-δ)*H (x,y) ≤ ∑ i, f i x * g i y ∧
        ∑ i, f i x * g i y ≤ Real.exp (2*δ)*H (x,y) := by
  let L : C(X × X,ℝ) := ⟨_,H.continuous.log fun z => (hp z).ne'⟩
  let A := L.curry
  obtain ⟨s,hs,w,hw,hn,hc⟩ := pin_cover A hd
  let : Nonempty s := hs
  let D (i : s) (x : X) := dist (A i) (A x)
  let ε := Real.exp (2*δ) - Real.exp δ
  have he : 0 < ε := sub_pos.mpr (Real.exp_lt_exp.mpr (by linarith))
  let b := ε / (Fintype.card s:ℝ)
  have hn' : 0 < (Fintype.card s:ℝ) := by positivity
  have hb : 0 < b := div_pos he hn'
  let f (i : s) : C(X,ℝ) := ⟨fun x => w i x + b * Real.exp (-D i x),
    (w i).continuous.add (continuous_const.mul (continuous_const.dist A.continuous).neg.rexp)⟩
  let g (i : s) := H.curry i
  refine ⟨s,hs,f,g,fun i x => add_pos_of_nonneg_of_pos (hn i x)
    (mul_pos hb (Real.exp_pos _)),fun i y => hp (i,y),?_⟩
  intro x y
  have h (i : s) : dist (Real.log (g i y)) (Real.log (H (x,y))) ≤ D i x :=
    ContinuousMap.dist_apply_le_dist (f := A i) (g := A x) y
  have hw' (i : s) :
      w i x * (Real.exp (-δ) * H (x,y)) ≤ w i x * g i y ∧
      w i x * g i y ≤ w i x * (Real.exp δ * H (x,y)) := by
    by_cases hz : w i x = 0
    · simp [hz]
    have he' := pin_log_distance (hp (i,y)) (hp (x,y)) ((h i).trans (hc i x hz).le)
    exact ⟨mul_le_mul_of_nonneg_left he'.1 (hn i x),mul_le_mul_of_nonneg_left he'.2 (hn i x)⟩
  have ht (i : s) : b * Real.exp (-D i x) * g i y ≤ b * H (x,y) := by
    rw [mul_assoc,Real.exp_neg]
    apply mul_le_mul_of_nonneg_left _ hb.le
    rw [inv_mul_le_iff₀ (Real.exp_pos _)]
    exact (pin_log_distance (hp (i,y)) (hp (x,y)) (h i)).2
  constructor
  · calc
      _ = ∑ i, w i x * (Real.exp (-δ) * H (x,y)) := by rw [← Finset.sum_mul,hw,one_mul]
      _ ≤ _ := Finset.sum_le_sum fun i _ => (hw' i).1.trans
        (mul_le_mul_of_nonneg_right (le_add_of_nonneg_right
          (mul_pos hb (Real.exp_pos _)).le) (hp (i,y)).le)
  calc
    _ ≤ ∑ i, (w i x * (Real.exp δ * H (x,y)) + b * H (x,y)) := by
      refine Finset.sum_le_sum fun i _ => ?_
      simp only [f,ContinuousMap.coe_mk,add_mul]
      exact add_le_add (hw' i).2 (ht i)
    _ = _ := by
      rw [Finset.sum_add_distrib,← Finset.sum_mul,hw,one_mul,Finset.sum_const,Finset.card_univ,
        nsmul_eq_mul,← mul_assoc,show (Fintype.card s:ℝ) * b = ε from mul_div_cancel₀ _ hn'.ne']
      unfold ε
      ring

#print axioms pin_approx
end
end GapChain.Thermal
