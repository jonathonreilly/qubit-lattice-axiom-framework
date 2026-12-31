import WilsonSliceAverage

/-!
Combine the ordered covariance test and the unmarked integral.
Both are hypotheses about finite Wilson fields along the cutoff.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Filter Topology StressCharge
namespace ObliqueWilson.Time.Dyadic
open Fold Wave Wave.Band.Transverse Response
attribute [local instance] Response.countable Response.prob

variable {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)

def localResponse (k : ℕ) :=
  ∃ᶠ i in l, ∃ h : room (u i) (k+1), Tilt.enough (u i).beta (slide (u i) h)

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (matchAxis : matched p G u l w)
include matchAxis

theorem response_gain {k : ℕ} (a : localResponse u l k) (b : control u l w k) :
    257 * Z p (k+1) ≤ Z p k := by
  by_contra! bad
  let ε := (257 * Z p (k+1) - Z p k) / 258
  have ep : 0 < ε := by unfold ε; linarith only [bad]
  have lim : Tendsto (fun i => 257 * (w i^2 * pair G (u i).beta (location (u i) (k+1))) -
      w i^2 * pair G (u i).beta (location (u i) k)) l (𝓝 (257 * Z p (k+1) - Z p k)) :=
    ((matchAxis (k+1)).const_mul 257).sub (matchAxis k)
  have e : 257*ε < 257 * Z p (k+1) - Z p k := by unfold ε; linarith only [bad]
  obtain ⟨i,⟨ok,h⟩,hi,err⟩ := (a.and_eventually
    ((lim.eventually (lt_mem_nhds e)).and (vanishing_cost u l w p matchAxis b ep))).exists
  have d := Tilt.signal _ _ h
  change 257 * (pair G (u i).beta (location (u i) (k+1)) -
    (slide (u i) ok).far ct (u i).beta) ≤ pair G (u i).beta (location (u i) k) at d
  linarith only [mul_le_mul_of_nonneg_left d (sq_nonneg (w i)),hi,err ok]

variable {A : Axis} {d : ℕ} (P : Rotation A d) (hd : 6 ≤ d)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
  (c : ∀ᶠ k : ℕ in atTop, control u l w k)
include P hd curl c

theorem gap_of_response (localTest : ∀ᶠ k : ℕ in atTop, localResponse u l k) : Gap A := by
  apply gap_of_improved p P hd curl
  filter_upwards [localTest,c] with k a b
  exact response_gain u l w p matchAxis a b

theorem response_obstruction (low : ¬Gap A) :
    ∃ᶠ k : ℕ in atTop, ∀ᶠ i in l, ∀ h : room (u i) (k+1),
      ∀ o, Tilt.allowed (slide (u i) h) o →
        Tilt.benefit (u i).beta (slide (u i) h).first.closed o < Real.log 257 := by
  by_contra! bad
  apply low
  apply gap_of_response u l w p matchAxis P hd curl c
  filter_upwards [bad] with k hk
  exact hk

#print axioms response_gain
#print axioms gap_of_response
#print axioms response_obstruction
end ObliqueWilson.Time.Dyadic
