import WilsonPlanePeriodize

/-! Time 0 belongs to the positive side. For a temporal face
at negative time even the last link origin has time at most 0. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave

def onSide (up : Bool) (f : Point → ℝ) :=
  ∀ x, f x ≠ 0 → if up then 0 ≤ x 2 else x 2 < 0

def cells (n : ℕ) (up : Bool) :=
  (cubes n).filter (fun v => if up then 0 ≤ v.1 2 else v.1 2 < 0)

theorem room_for (L K : ℕ) [NeZero L] {up : Bool} (f : Point → ℝ)
    (h : HasCompactSupport f) (side : onSide up f) :
    ∀ᶠ n : ℕ in atTop, covers L K f (cells n up) := by
  have lp : 0 < L := NeZero.pos L
  filter_upwards [box_bound L K f h] with n a
  intro v hv
  refine mem_filter.mpr ⟨mem_cubes.mpr (a v hv),?_⟩
  have b := side _ hv
  obtain ⟨x,y⟩ := pitch L K v 2
  have p : 0 < (L:ℝ)^K := by positivity
  cases up
  · change bary L K v 2 < 0 at b
    exact_mod_cast (x.trans_lt (mul_neg_of_neg_of_pos b p))
  change 0 ≤ bary L K v 2 at b
  have g := mul_nonneg b p.le
  have z : bary L K v 2 * L^K < (v.1 2:ℝ)+1 := by
    have d := v.2.property
    unfold bary
    rw [div_mul_cancel₀ _ p.ne']
    split_ifs <;> first | omega | linarith
  have k : (0:ℤ) < v.1 2+1 := by exact_mod_cast g.trans_lt z
  change 0 ≤ v.1 2
  omega

theorem covered_all (L K : ℕ) [NeZero L] {ι : Type} (I : Finset ι)
    {up : Bool} (f : ι → Point → ℝ) (h : ∀ i ∈ I, HasCompactSupport (f i))
    (side : ∀ i ∈ I, onSide up (f i)) :
    ∀ᶠ n : ℕ in atTop, ∀ i ∈ I, covers L K (f i) (cells n up) :=
  (eventually_all_finset _).mpr fun i hi => room_for L K (f i) (h i hi) (side i hi)

#print axioms room_for
#print axioms covered_all
end ObliqueWilson.Time.Smeared
