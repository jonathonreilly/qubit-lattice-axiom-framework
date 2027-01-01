import ArmEarlyIntegral

/-! Only a strict lower bound is passed back to earlier times.
Even a reference normalization depending on the table is allowed. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial Moments
namespace Earlier

open Recovery
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (L : Mesh) (Y : Block L)

theorem matched {k i : ℕ} {w : ℕ → ℝ}
    (g : ∀ s, s ≤ 2*width (k+i) →
      Tendsto (fun n => w n * table L Y n (k+i) s) atTop (𝓝 (p.u (time (k+i) s)).V)) :
    Tendsto (fun n => w n * collect (offset k i) i (table L Y n (k+i)))
      atTop (𝓝 (average p k i)) := by
  simp only [average,collect,mul_sum]
  refine tendsto_finsetSum _ fun s hs => ?_
  have h := (Nat.le_of_lt_succ (mem_range.mp hs)).trans (available k i)
  refine ((g s h).const_mul _).congr' ?_
  exact .of_forall fun n => by dsimp; ring

theorem earlier (g : Tables p L Y) (align : Aligned L) :
    ∀ᶠ k in atTop, ∀ c : ℝ, c * (p.u 1).V < (p.u (tick k)).V →
      ∀ᶠ n in atTop, c * lag L Y n 1 < early L Y n k := by
  filter_upwards [align] with k target
  intro c hc
  have t : Tendsto (fun i : ℕ => k+i) atTop atTop :=
    tendsto_atTop_mono (f:=id) (fun _ => Nat.le_add_left _ _) tendsto_id
  obtain ⟨i,h,a,w,pw,q⟩ := (((prior p k).eventually (lt_mem_nhds hc)).and
    ((t.eventually align).and (t.eventually g))).exists
  have x := (q 0 (Nat.zero_le _)).const_mul c
  simp only [anchor,time,Nat.cast_zero,zero_mul,add_zero] at x
  filter_upwards [target,a,L.fits _ (tick_pos k),fits L Y (k+i),
    x.eventually_lt (matched p L Y q) h] with n d o f u m
  have z := mul_le_mul_of_nonneg_left (lattice L Y d o (by have := f.1; omega) u.2) (pw n)
  rw [mul_left_comm] at m
  exact lt_of_mul_lt_mul_left (m.trans_le z) (pw n)

#print axioms matched
#print axioms earlier
end Earlier
end ObliqueWilson.Time.Shear.Probe.LocalTime
