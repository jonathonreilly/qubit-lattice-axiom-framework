import WilsonSliceSpeed

/-!
Pass the depth estimate to the same sequence as the matching.
For a positive matched pair, the strict test on η holds on some
interval to the right of zero.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Filter Topology
namespace ObliqueWilson.Time.Dyadic
open Fold Wave Wave.Band.Transverse Response
attribute [local instance] Response.countable Response.prob

variable {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)

theorem small_toll (s : sublinear_cost u l w) (k : ℕ) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ i in l, ∀ h : room (u i) (k+1), w i^2*toll (u i) h ≤ ε := by
  have v : 0 < (index k : ℝ) := by unfold index; positivity
  let δ := ε / (1024 * index k)
  have dp : 0 < δ := by unfold δ; positivity
  have e : 1024 * (index k:ℝ) * δ = ε := mul_div_cancel₀ _ (by positivity)
  filter_upwards [s δ dp] with i hi
  intro h
  let c := u i
  let q := multiples c k
  have m : (length c:ℝ) ≤ 16 * (index k:ℝ) * q := by exact_mod_cast (many c h).2
  have b : w i ^ 2 * (quarter c (available c h)).cost ct c.beta ≤ (length c : ℝ)*δ := hi _
  rw [toll,← mul_div_assoc,div_le_iff₀ (Nat.cast_pos.mpr (many c h).1)]
  change w i ^ 2 * (64*(quarter c (available c h)).cost ct c.beta) ≤ ε * q
  linarith only [b,mul_le_mul_of_nonneg_right m dp.le,congrArg (fun x : ℝ => x*q) e]

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (matchAxis : matched p G u l w) (s : sublinear_cost u l w)
include matchAxis s

theorem depth {k : ℕ} {η : ℝ} (pos : 0 < η)
    (testη : 257*η*(Z p k - Z p (k+1)) < 128*Z p (k+1)) :
    ∀ᶠ i in l, ∀ (h : room (u i) (k+1+1)) (j : ℕ → (slide (u i) h).Sweep) (n : ℕ),
    256*pair G (u i).beta (location (u i) (k+1)) ≤
      257*(slide (u i) h).saved (u i).beta j n →
    η * shell (u i) (k+1) < ((slide (u i) h).reached j n:ℝ) := by
  let ε := (128*Z p (k+1) - 257*η*(Z p k - Z p (k+1))) / (514*η)
  have ep : 0 < ε := div_pos (sub_pos.mpr testη) (by positivity)
  have d : 257*η*ε < 128*Z p (k+1) - 257*η*(Z p k - Z p (k+1)) := by
    have e : 514*η*ε = 128*Z p (k+1) - 257*η*(Z p k - Z p (k+1)) :=
      mul_div_cancel₀ _ (by positivity)
    linarith only [e,testη]
  have lim := ((matchAxis (k+1)).const_mul 128).sub
    (((matchAxis k).sub (matchAxis (k+1))).const_mul (257*η))
  filter_upwards [lim.eventually (lt_mem_nhds d),small_toll u l w s (k+1) ep] with i a b
  intro h j n target
  apply required _ h j n _ target
  change 257*η*ε < 128*(w i^2 * pair G (u i).beta (location (u i) (k+1))) -
    257*η*(w i^2 * pair G (u i).beta (location (u i) k) -
      w i^2 * pair G (u i).beta (location (u i) (k+1))) at a
  by_contra! bad
  linarith only [a,mul_le_mul_of_nonneg_left (b h) (by positivity : (0:ℝ) ≤ 257*η),
    mul_le_mul_of_nonneg_left bad (sq_nonneg (w i))]

#print axioms small_toll
#print axioms depth
end ObliqueWilson.Time.Dyadic
