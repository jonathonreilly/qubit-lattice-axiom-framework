import WilsonShearCorrection

/-! No earlier bound is required for this finite comparison.
The correction uses only entries from the same short table. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

open Moments
variable (L : Mesh) (X : Block L)

theorem internal {n k : ℕ} (ok : aligned L n (k+1)) (low : 4 ≤ step L n)
    (fit : room L X n (2^(k+1))) :
    test L X n (k+1) ≤ lag L X n (2^(k+1)+1) + deduction k (table L X n (k+1)) := by
  obtain ⟨l,a,b⟩ := ok
  have h : step L n + after (k+1)*l = (2^(k+1)+1)*step L n := by
    rw [a]
    unfold before after
    ring
  let g := Moments.row L X n (step L n) l
  have v := Moments.split k g (predicted L X low (by rw [h]; exact fit))
  have u : (fun i => g (2*i)) = table L X n (k+1) := by
    funext i
    rw [table,dist,b]
    unfold g Moments.row
    congr 1
    ring
  have y : g (2*after (k+1)) = lag L X n (2^(k+1)+1) := by
    unfold g Moments.row lag
    congr 1
    rw [← h]
    ring
  rw [u,y] at v
  exact v

variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p) (P : Shape)

def penalty (k : ℕ) :=
  deduction k (fun i => signal K P (time (k+1) i))

theorem weights (g : Grids K P L X) :
    ∀ᶠ k in atTop, ∃ w : ℕ → ℝ, (∀ n, 0 ≤ w n) ∧
      Tendsto (fun n => w n * lag L X n 1) atTop (𝓝 (signal K P 1)) ∧
      Tendsto (fun n => w n * test L X n (k+1)) atTop (𝓝 (value K P (k+1))) ∧
      Tendsto (fun n => w n * deduction k (table L X n (k+1))) atTop (𝓝 (penalty K P k)) := by
  filter_upwards [(tendsto_add_atTop_nat 1).eventually g] with k h
  obtain ⟨w,a,b⟩ := h
  refine ⟨w,a,?_,?_,?_⟩
  · simpa only [anchor,time,Nat.cast_zero,zero_mul,add_zero] using b 0 (Nat.zero_le _)
  · simp only [test,value,form,mul_sum]
    refine tendsto_finsetSum _ fun i x => tendsto_finsetSum _ fun l y => ?_
    rw [mem_range] at x y
    refine ((b (i+l) (by omega)).const_mul _).congr' ?_
    exact .of_forall fun n => by dsimp; ring
  · simp only [penalty,deduction,mul_sum]
    refine tendsto_finsetSum _ fun i hi => ?_
    refine ((b i (Nat.le_of_lt_succ (mem_range.mp hi))).const_mul _).congr' ?_
    exact .of_forall fun n => by dsimp; ring

#print axioms internal
#print axioms weights
end ObliqueWilson.Time.Shear.Probe.LocalTime
