import WilsonSliceRates
import WilsonSliceGap

/-!
Sufficient scalar condition on the unmarked integral. At a fixed
physical separation the polynomial degree must work for arbitrarily
many blocks. The choice of intermediate radius may depend on n.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Filter Topology StressCharge
namespace ObliqueWilson.Time.Dyadic
open Fold Wave Wave.Band.Transverse Response
attribute [local instance] Response.countable Response.prob

variable {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)

def control (k : ℕ) :=
  ∃ p : ℕ, ∃ᶠ n : ℕ in atTop, ∀ M : ℕ, ∀ᶠ i in l, ∀ h : room (u i) (k+1),
    ∃ j m : ℕ, M ≤ m ∧ Transfer.Fits (slide (u i) h) j (2^m*j) n ∧
      ∃ B : ℝ, 1 ≤ B ∧ Transfer.thermal (slide (u i) h) ct (u i).beta j (2^m*j) ≤ B ∧
        w i ^ 2 * B^(n+1) ≤ ((2:ℝ)^m)^p

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (matchAxis : matched p G u l w)
include matchAxis

theorem vanishing_cost {k : ℕ} (c : control u l w k) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ i in l, ∀ h : room (u i) (k+1),
      w i ^ 2 * (slide (u i) h).far ct (u i).beta ≤ ε := by
  have e : 0 < ε/2 := by positivity
  obtain ⟨d,arbitrarily⟩ := c
  let L := Z p (k+1)+1
  have lp : 0 < L := by unfold L; linarith only [Z_nn p (k+1)]
  obtain ⟨t,ht,te⟩ := Transfer.choose_t L lp e
  obtain ⟨n,cost,hd,fit⟩ := (arbitrarily.and_eventually (Transfer.fit_numbers ht (d+1))).exists
  obtain ⟨M,late⟩ := eventually_atTop.1 ((Transfer.rates ht (d+1)).and (Transfer.enough_scale n e))
  have lim : Tendsto (fun i => w i ^ 2 * pair G (u i).beta (location (u i) (k+1)))
      l (𝓝 (Z p (k+1))) := matchAxis (k+1)
  have above : Z p (k+1) < L := lt_add_one _
  filter_upwards [cost M,lim.eventually (gt_mem_nhds above)] with i hi low
  intro h
  obtain ⟨j,m,big,f,B,b,bd,poly⟩ := hi h
  have a := Transfer.suppress (slide (u i) h) ct (su_symm 2 (by decide))
    (su_cyclic 2 (by decide)) (su_bound 2 (by decide)) (u i).beta f b bd ht.le
    (late m big).1 hd fit
  have q := Transfer.absorb (by positivity : 0 < (2:ℝ)^m) poly (late m big).2 a
  change w i ^ 2 * corr G (periodN (u i)) (u i).beta (2*(slide (u i) h).b) < L at low
  have nn : 0 ≤ t^2-1 := by nlinarith only [ht]
  linarith only [q,te,mul_le_mul_of_nonneg_left low.le nn]

theorem gap_of_control {A : Axis} {d : ℕ} (P : Rotation A d) (hd : 6 ≤ d)
    (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
    (localSteps : ∀ᶠ k : ℕ in atTop, relaxation u l k)
    (unmarkedCost : ∀ᶠ k : ℕ in atTop, control u l w k) : Gap A := by
  apply gap_of_improved p P hd curl
  filter_upwards [localSteps,unmarkedCost] with k a b
  exact improved_of_error u l w p matchAxis a
    (fun _ => vanishing_cost u l w p matchAxis b)

#print axioms vanishing_cost
#print axioms gap_of_control
end ObliqueWilson.Time.Dyadic
