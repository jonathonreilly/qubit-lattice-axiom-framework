import WilsonSliceLength

/-!
Two conditional ways of using the same three unmarked integrals.
A stronger rate permits use of the raw bounded mark. The weaker
rate suffices given approximation at fixed physical separation.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Filter StressCharge
namespace ObliqueWilson.Time.Dyadic
open Fold Wave Wave.Band.Transverse Response
attribute [local instance] Response.countable Response.prob

variable {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)

def sublinear_cost :=
  ∀ δ : ℝ, 0 < δ → ∀ᶠ i in l, ∀ h : 8 ≤ half (u i),
    w i ^ 2 * (quarter (u i) h).cost ct (u i).beta ≤ length (u i) * δ

theorem scaled (s : sublinear_cost u l w) (k : ℕ) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ i in l, ∀ h : room (u i) (k+1),
      w i ^ 2 * (buffer (u i) h).diagram.info ct (u i).beta ≤ ε := by
  have v : 0 < (index k : ℝ) := by unfold index; positivity
  let δ := ε / (16 * index k)
  have dp : 0 < δ := by unfold δ; positivity
  have e : 16 * (index k:ℝ) * δ = ε := mul_div_cancel₀ _ (by positivity)
  filter_upwards [s δ dp] with i hi
  intro h
  let c := u i
  let q := multiples c k
  let a := quarter c (available c h)
  have z := (buffer c h).unmarked ct c.beta a q (many c h).1 (fits_quarter c h)
  have m : (length c:ℝ) ≤ 16 * (index k:ℝ) * q := by exact_mod_cast (many c h).2
  have b : w i ^ 2 * a.cost ct c.beta ≤ (length c : ℝ)*δ := hi _
  apply le_of_mul_le_mul_left _ (Nat.cast_pos.mpr (many c h).1 : (0:ℝ) < q)
  change (q:ℝ) * (w i ^ 2 * (buffer c h).diagram.info ct c.beta) ≤ _
  linarith only [mul_le_mul_of_nonneg_left z (sq_nonneg (w i)),b,
    mul_le_mul_of_nonneg_right m dp.le,congrArg (fun x : ℝ => x*q) e]

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (matchAxis : matched p G u l w)
  {A : Axis} {d : ℕ} (P : Rotation A d) (hd : 6 ≤ d)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
  (localSteps : ∀ᶠ k : ℕ in atTop, relaxation u l k)
include P hd curl matchAxis localSteps

theorem gap_of_cost (s : sublinear_cost u l w) : Gap A := by
  apply gap_of_improved p P hd curl
  filter_upwards [localSteps] with k hk
  apply improved_of_error u l w p matchAxis hk
  intro ε ep
  filter_upwards [scaled u l w s k (show 0 < ε/64 by positivity)] with i hi
  intro h
  have a := (buffer (u i) h).far_le ct (u i).beta (su_bound 2 (by decide))
  linarith only [mul_le_mul_of_nonneg_left a (sq_nonneg (w i)),hi h]

theorem gap_of_cost_and_tails (s : sublinear_cost u l (fun _ => 1))
    (integrability : ∀ᶠ k : ℕ in atTop, tails u l w k) : Gap A := by
  apply gap_of_improved p P hd curl
  filter_upwards [localSteps,integrability] with k hk ht
  apply improved_of_error u l w p matchAxis hk
  intro ε ep
  obtain ⟨M,m⟩ := ht (ε/4) (by positivity)
  let δ := ε / (16*M^2 + 1)
  have dp : 0 < δ := by unfold δ; positivity
  have e : δ * (16*M^2+1) = ε := div_mul_cancel₀ _ (by positivity)
  filter_upwards [m,scaled u l _ s k dp] with i hi b
  intro h
  obtain ⟨g,hg,bd,err⟩ := hi h
  have y := b h
  rw [one_pow,one_mul] at y
  have a := (buffer (u i) h).smooth ct (u i).beta (w i) g hg bd
  linarith only [a,err,dp,e,mul_le_mul_of_nonneg_left y (sq_nonneg M)]

#print axioms scaled
#print axioms gap_of_cost
#print axioms gap_of_cost_and_tails
end ObliqueWilson.Time.Dyadic
