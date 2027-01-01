import CircleMesh

/-! A single clover at the spatial origin. The clock and block
below are actual inputs of the Wilson criterion. Only the separate
comparison in CircleTest is known to match the control heat. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear
namespace Circle
open Moments

theorem timing (β Z : ℕ → ℝ) (bp : ∀ n, 0 ≤ β n) :
    Aligned (mesh β Z bp) := by
  apply Eventually.of_forall
  intro j
  filter_upwards [eventually_ge_atTop j] with n hn
  have q : units n = 4 * before j * before (n-j) := by
    unfold units before
    rw [mul_assoc,← mul_pow,← pow_add,Nat.add_sub_of_le hn]
  refine ⟨before (n-j),?_,?_⟩
  · change sites n 1 / 2 = _
    simp only [sites,one_mul,Nat.floor_natCast]
    rw [q,show 4*before j*before (n-j) = 2*before j*before (n-j)*2 by ring,
      Nat.mul_div_cancel _ (by decide : 0 < 2)]
  change sites n (tick j) = _
  have t : tick j * units n = ((2*before (n-j):ℕ):ℝ) := by
    rw [q]
    unfold tick R before
    push_cast
    field_simp
    norm_num
  rw [sites,t,Nat.floor_natCast]

theorem space (L : Mesh) (j : ℕ) :
    ∀ᶠ n in atTop, height L n j + 1 + 4 ≤ L.B n + 1 := by
  have u : R j < 2*R j := by linarith [R_pos j]
  have t := (physical L j).eventually_lt (L.scale _ ((R_pos j).trans u)) u
  filter_upwards [t,L.fits _ ((R_pos j).trans u),safe_height L j] with n a b c
  have d := lt_of_mul_lt_mul_left a (L.pos n).le
  have z : 2 * height L n j < L.t n (2*R j) := by exact_mod_cast d
  omega

def localBlock (L : Mesh) : Block L :=
  from_clover L (fun _ => 1) (fun _ _ x => if x = 0 then 1 else 0)
    (by
      intro n i x h
      by_cases e : x = 0
      · simp [e]
      exact (h (if_neg e)).elim)
    (space L)

theorem reversal (L : Mesh) : Recovery.Symmetric L (localBlock L) := by
  apply Eventually.of_forall
  intro n
  rfl

#print axioms timing
#print axioms space
#print axioms localBlock
#print axioms reversal
end Circle
end ObliqueWilson.Time.Shear.Probe.LocalTime
