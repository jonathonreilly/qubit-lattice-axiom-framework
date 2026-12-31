import WilsonShearCriterion

/-! A relative comparison, posed only at pairs of adjacent scales.
No division by a possibly zero finite reading. -/
noncomputable section
open MeasureTheory Real Finset StressCharge
namespace ObliqueWilson.Time.Shear.Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α}
open Filter Topology Wave.Band.Transverse
variable {A : Axis} {D : ℕ} (P : Rotation A D) (K : Momentum p) (L : Mesh)

def raw (n j : ℕ) :=
  sample (2*(L.B n+1)) (L.β n) (L.t n (R j))

def Adjacent : Prop := ∀ᶠ j in atTop, ∃ w : ℕ → ℝ, (∀ n, 0 ≤ w n) ∧
  Tendsto (fun n => w n * raw L n j) atTop (𝓝 (M K (R j))) ∧
  Tendsto (fun n => w n * raw L n (j+1)) atTop (𝓝 (M K (R (j+1))))

theorem adjacent (h : Match L K) : Adjacent K L :=
  .of_forall fun j => ⟨fun n => L.Z n ^ 2,fun _ => sq_nonneg _,
    h _ (R_pos j),h _ (R_pos (j+1))⟩

def drops (n j : ℕ) : Prop :=
  256*((j:ℝ)+2) * raw L n (j+1) ≤ ((j:ℝ)+1) * raw L n j

def Test : Prop := ∀ᶠ j in atTop, ∃ᶠ n in atTop, drops L n j

def weighted (j : ℕ) := ((j:ℝ)+1) * (R j ^ 8 * M K (R j))

theorem descent (adj : Adjacent K L) (test : Test L) :
    ∀ᶠ j in atTop, weighted K (j+1) ≤ weighted K j := by
  filter_upwards [adj,test] with j hj pass
  obtain ⟨w,hw,h₀,h₁⟩ := hj
  have h : 256*((j:ℝ)+2) * M K (R (j+1)) ≤ ((j:ℝ)+1) * M K (R j) := by
    refine le_of_tendsto_of_tendsto_of_frequently
      (h₁.const_mul _) (h₀.const_mul _) (pass.mono ?_)
    intro n h
    unfold drops at h
    linarith only [mul_le_mul_of_nonneg_left h (hw n)]
  rw [R_succ] at h
  rw [weighted,weighted,R_succ,Nat.cast_succ]
  linarith only [mul_le_mul_of_nonneg_left h (show 0 ≤ R j ^ 8 by positivity)]

theorem small (adj : Adjacent K L) (test : Test L) {c : ℝ} (hc : 0 < c) :
    ∀ᶠ j in atTop, R j ^ 8 * M K (R j) < c := by
  obtain ⟨j,hj⟩ := eventually_atTop.1 (descent K L adj test)
  have h (i : ℕ) (hi : j ≤ i) : weighted K i ≤ weighted K j := by
    induction i,hi using Nat.le_induction with
    | base => exact le_rfl
    | succ i hi ih => exact (hj i hi).trans ih
  filter_upwards [eventually_ge_atTop j,
    (tendsto_natCast_atTop_atTop (R:=ℝ)).eventually_gt_atTop (weighted K j / c)] with i hi big
  have a := (div_lt_iff₀ hc).mp big
  by_contra! hz
  have b := h i hi
  rw [weighted] at b
  linarith only [a,b,hc,mul_le_mul_of_nonneg_left hz (show 0 ≤ (i:ℝ)+1 by positivity)]

#print axioms adjacent
#print axioms descent
#print axioms small
end ObliqueWilson.Time.Shear.Smear
