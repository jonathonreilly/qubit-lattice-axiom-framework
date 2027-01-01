import Thermal.LiftWindow
import Thermal.LiftProducts

/-! Take an infimum over all exterior fields. The clipped infimum
is continuous by compactness and depends only on the retained links.
The positive correction pays for the worst exterior. -/

namespace GapChain.Thermal
open Wilson
noncomputable section
variable {N : Sides} {p : Site N × Plane} {k : ℕ} {β : ℝ}

def liftCorrected (β : ℝ) (k : ℕ) (p : Site N × Plane) (U : Config N) :=
  liftMean β (faceValue p) U + 2*liftMean β (defectPenalty β k p) U

def exteriorValues (β : ℝ) (k : ℕ) (p : Site N × Plane) :
    C(Config N, C(Config N,ℝ)) :=
  ContinuousMap.curry ⟨fun z => max 0 (1 - liftCorrected β k p (patchField k p z.1 z.2)),by
    have hc : Continuous (liftCorrected β k p) :=
      (lift_mean_cont _ (value_cont _)).add
        (continuous_const.mul (lift_mean_cont _ (penalty_cont ..)))
    exact continuous_const.max (continuous_const.sub (hc.comp (patch_cont k p)))⟩

def localTrace (β : ℝ) (k : ℕ) (p : Site N × Plane) (U : Config N) :=
  1 - ‖exteriorValues β k p U‖

theorem local_trace_cont (β : ℝ) (k : ℕ) (p : Site N × Plane) :
    Continuous (localTrace β k p) :=
  continuous_const.sub (exteriorValues β k p).continuous.norm

theorem local_trace_le (β : ℝ) (k : ℕ) (p : Site N × Plane) (U V : Config N) :
    localTrace β k p U ≤ liftCorrected β k p (patchField k p U V) := by
  have h := (exteriorValues β k p U).norm_coe_le_norm V
  rw [Real.norm_eq_abs] at h
  have he : 1 - liftCorrected β k p (patchField k p U V) ≤ ‖exteriorValues β k p U‖ :=
    (le_max_right (0:ℝ) _).trans ((le_abs_self _).trans h)
  unfold localTrace
  linarith only [he]

theorem local_trace_ge {a : ℝ} (ha : a ≤ 1) {U : Config N}
    (h : ∀ V, a ≤ liftCorrected β k p (patchField k p U V)) :
    a ≤ localTrace β k p U := by
  unfold localTrace
  apply le_sub_iff_add_le.mpr
  rw [add_comm,← le_sub_iff_add_le]
  apply ((exteriorValues β k p U).norm_le (sub_nonneg.mpr ha)).mpr
  intro V
  rw [Real.norm_eq_abs]
  change |max 0 (1 - liftCorrected β k p (patchField k p U V))| ≤ _
  rw [abs_of_nonneg (le_max_left _ _)]
  exact max_le (sub_nonneg.mpr ha) (sub_le_sub_left (h V) 1)

theorem local_trace_bound (β : ℝ) (k : ℕ) (p : Site N × Plane) (U : Config N) :
    |localTrace β k p U| ≤ 1 := by
  refine abs_le.mpr ⟨local_trace_ge (by norm_num) (fun V => ?_),
    sub_le_self _ (norm_nonneg _)⟩
  exact ((abs_le.mp (lift_mean_bound β p (patchField k p U V))).1).trans
    (le_add_of_nonneg_right (mul_nonneg (by norm_num) (averaged_penalty ..)))

theorem local_trace_eq {U V : Config N} {z : BitLink N}
    (h : ∀ e ∈ nearLinks k p, U e = liftBy z V e) (β : ℝ) :
    localTrace β k p U = localTrace β k p V := by
  have ht (X Y : Config N) (hh : ∀ e ∈ nearLinks k p, X e = liftBy z Y e) :
      localTrace β k p Y ≤ localTrace β k p X := by
    refine local_trace_ge (sub_le_self _ (norm_nonneg _)) fun W => ?_
    rw [patch_lift hh,liftCorrected,lift_mean_invariant,lift_mean_invariant]
    exact local_trace_le β k p Y (liftBy z W)
  refine le_antisymm (ht V U ?_) (ht U V h)
  intro e he
  have hh := congrFun (lift_undo z V) e
  change V e = bitUnit (z e.1 e.2) * U e
  rw [h e he]
  exact hh.symm

theorem local_trace_free (β : ℝ) (k : ℕ) (p : Site N × Plane) :
    signFree (localTrace β k p) :=
  ⟨local_trace_cont ..,local_trace_bound β k p,fun z _ => local_trace_eq (z := z) (fun _ _ => rfl) β⟩

theorem local_trace_error (hb : 64 ≤ β) (hk : 0 < k) (hn : ∀ i, k ≤ N i)
    (p : Site N × Plane) (U : Config N) :
    |liftMean β (faceValue p) U - localTrace β k p U| ≤
      2 * liftMean β (defectPenalty β k p) U := by
  have hh : liftMean β (faceValue p) U - 2*liftMean β (defectPenalty β k p) U ≤
      localTrace β k p U := by
    apply local_trace_ge ((sub_le_self _ (mul_nonneg (by norm_num) (averaged_penalty ..))).trans
      (abs_le.mp (lift_mean_bound β p U)).2)
    intro V
    have ht := lift_compare hb hk hn (patch_trace k p U V)
    unfold liftCorrected
    linarith only [ht]
  have ht := local_trace_le β k p U U
  rw [patch_same,liftCorrected] at ht
  exact abs_le.mpr ⟨by linarith only [ht],by linarith only [hh]⟩

#print axioms local_trace_cont
#print axioms local_trace_le
#print axioms local_trace_ge
#print axioms local_trace_bound
#print axioms local_trace_eq
#print axioms local_trace_free
#print axioms local_trace_error
end
end GapChain.Thermal
