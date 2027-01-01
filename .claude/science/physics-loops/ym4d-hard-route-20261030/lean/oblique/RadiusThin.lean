import RadiusRetiming

/-! Measurements at successive even offsets. Only a sparse
sequence of orders is needed for each desired time. The step
can be chosen separately for each order. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh) (X : Block L)


variable {a b : ℕ → ℕ} {v : ℝ} {j k : ℕ}
variable {l : ℕ → ℕ}

def count (j k : ℕ) := 2*k*(2^j)^3

def row (l : ℕ → ℕ) (n i : ℕ) := Moments.row L X n (step L n) (l n) (2*i)

def Match (j k : ℕ) (l : ℕ → ℕ) : Prop :=
  ∃ w : ℕ → ℝ, (∀ n, 0 ≤ w n) ∧
    ∀ i, i ≤ count j k →
      Tendsto (fun n => w n * row L X l n i) atTop (𝓝 (p.u (time j i)).V)

def Thin : Prop :=
  ∀ k : ℕ, 1 ≤ k → ∃ᶠ j in atTop,
    ∃ l : ℕ → ℕ, Located L l (tick j) ∧ Match p L X j k l

theorem loc (j : ℕ) :
    Located L (fun n => 16 * L.t n (tick (j+1))) (tick j) := by
  have z := R_pos (j+1)
  have a := (L.scale (tick (j+1)) (by unfold tick; positivity)).const_mul 32
  rw [show 32 * tick (j+1) = tick j by rw [tick,tick,R_succ]; field_simp; ring] at a
  apply a.congr'
  exact .of_forall fun n => by dsimp; push_cast; ring

theorem thin (g : Tables p L X) : Thin p L X := by
  intro k _
  have u : Tendsto (fun j : ℕ => (2:ℕ)^j) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by decide)
  refine Eventually.frequently ?_
  filter_upwards [(tendsto_add_atTop_nat 1).eventually g,u.eventually_ge_atTop (2*k)]
    with j h room
  obtain ⟨w,nn,m⟩ := h
  refine ⟨_,loc L j,w,nn,?_⟩
  intro i hi
  have e : count j k ≤ Shear.Probe.LocalTime.width j := by
    rw [count,Shear.Probe.LocalTime.width,pow_succ' ((2:ℕ)^j) 3]
    exact Nat.mul_le_mul_right _ room
  have f : Shear.Probe.LocalTime.width (j+1) = 16 * Shear.Probe.LocalTime.width j := by unfold Shear.Probe.LocalTime.width; rw [pow_succ]; ring
  have t := m (32*i) (by rw [f]; omega)
  rw [show time (j+1) (32*i) = time j i by
    simp only [time,tick,R_succ,Nat.cast_mul,Nat.cast_ofNat]; field_simp; ring] at t
  apply t.congr'
  refine .of_forall fun n => ?_
  dsimp only [row,Moments.row,table,Shear.Probe.LocalTime.dist]
  rw [show 32*i*L.t n (tick (j+1)) = 2*i*(16*L.t n (tick (j+1))) by ring]

#print axioms loc
#print axioms thin
end Drift
end ObliqueWilson.Time.Staple.Radius
