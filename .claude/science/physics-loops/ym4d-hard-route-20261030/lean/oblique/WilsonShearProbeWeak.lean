import WilsonShearProbeLattice

/-! Only mixed limits of the unknown source are needed if a
family of comparison states approximates the desired continuum
vector and has known limiting norms. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe
open Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p)
variable (P : Shape) {A : Axis} {D : ℕ} (J : Rotation A D)
open Wave.Band.Transverse

variable (L : Mesh) (X : Block L) {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]

def Seen (j : ℕ) (ξ w : H) : Prop :=
  ∃ Y : Block L, Tendsto (fun n => corr L X Y n j) atTop (𝓝 (inner ℝ ξ w)) ∧
    Tendsto (fun n => corr L Y Y n j) atTop (𝓝 (‖w‖^2))

def Weak (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℝ H] : Prop :=
  ∀ᶠ j in atTop, ∃ ξ : H, ‖ξ‖^2 = signal K P (R j) ∧
    ξ ∈ closure {w | Seen L X j ξ w}

def Small : Prop := ∀ ε : ℝ, 0 < ε → ∀ᶠ j in atTop,
  ∃ᶠ n in atTop, R j ^ 8 * corr L X X n j ≤ ε

theorem transfer {j : ℕ} {ξ : H}
    (approx : ξ ∈ closure {w | Seen L X j ξ w}) {C : ℝ}
    (bound : ∃ᶠ n in atTop, corr L X X n j ≤ C) : ‖ξ‖^2 ≤ C := by
  let S := {w : H | 2 * inner ℝ ξ w - ‖w‖^2 ≤ C}
  have closed : IsClosed S := isClosed_le (by fun_prop) continuous_const
  have inc : {w | Seen L X j ξ w} ⊆ S := by
    rintro w ⟨Y,mixed,norm⟩
    exact le_of_tendsto_of_frequently ((mixed.const_mul 2).sub norm)
      ((bound.and_eventually (test_lower L X Y j)).mono fun _ h => h.2.trans h.1)
  have v : 2 * inner ℝ ξ ξ - ‖ξ‖^2 ≤ C := closure_minimal inc closed approx
  rw [real_inner_self_eq_norm_sq] at v
  linarith only [v]

theorem fade_of_weak (weak : Weak K P L X H) (small : Small L X) : Fades K P := by
  intro ε he
  filter_upwards [weak,small ε he] with j h b
  obtain ⟨ξ,x,a⟩ := h
  rw [← x,mul_comm]
  have p := pow_pos (R_pos j) 8
  apply (le_div_iff₀ p).mp
  exact transfer L X a (b.mono fun _ hn => (le_div_iff₀ p).mpr ((mul_comm _ _).le.trans hn))

include J in
theorem gap_of_weak (hd : 6 ≤ D)
    (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
    (weak : Weak K P L X H) (small : Small L X) : Gap A :=
  gap_of_fades K P J hd curl (fade_of_weak K P L X weak small)

#print axioms transfer
#print axioms fade_of_weak
#print axioms gap_of_weak
end ObliqueWilson.Time.Shear.Probe
