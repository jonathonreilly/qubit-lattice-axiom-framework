import WilsonSliceFlowRates

/-!
A common frequent set for a local response and two thermal bounds.
All three tests are hypotheses. The integer r may grow with the cutoff.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Filter Topology StressCharge
namespace ObliqueWilson.Time.Dyadic
open Fold Wave Wave.Band.Transverse Response
attribute [local instance] Response.countable Response.prob

variable {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)

def joint (k : ℕ) :=
  ∃ᶠ q : ℕ in atTop, ∀ M : ℕ, ∃ᶠ i in l, ∃ h : room (u i) (k+1),
    Tilt.enough (u i).beta (slide (u i) h) ∧
    ∃ j L r m : ℕ, 0 < r ∧ M ≤ m ∧ 2^m * r ≤ L ∧
      Transfer.Scales (slide (u i) h) j L (q*r) ∧
      ∃ B E : ℝ, 1 ≤ B ∧ 1 ≤ E ∧
        Transfer.thermal (slide (u i) h) ct (u i).beta j (L*j) ≤ B ∧
        Transfer.thermal (slide (u i) h) ct (u i).beta j (Transfer.reach j L (q*r)) ≤ E ∧
        ((2:ℝ)^m)^2 ≤ L ∧ ((2:ℝ)^m)^2*Real.log B ≤ L ∧ w i^2*E^2 ≤ ((2:ℝ)^m)^r

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (matchAxis : matched p G u l w)
include matchAxis

theorem joint_error {k : ℕ} (c : joint u l w k) {ε : ℝ} (ep : 0 < ε) :
    ∃ᶠ i in l, ∃ h : room (u i) (k+1), Tilt.enough (u i).beta (slide (u i) h) ∧
      w i^2 * (slide (u i) h).far ct (u i).beta ≤ ε := by
  have e : 0 < ε/2 := by positivity
  let D := Z p (k+1)+1
  have dp : 0 < D := by unfold D; linarith only [Z_nn p (k+1)]
  obtain ⟨t,ht,te⟩ := Transfer.choose_t D dp e
  obtain ⟨q,freq,hq,fit⟩ := (c.and_eventually (Transfer.fit_numbers ht 3)).exists
  obtain ⟨M,late⟩ := eventually_atTop.1 ((Transfer.rates ht 2).and (Transfer.overhead_scale q e))
  have lim : Tendsto (fun i => w i ^ 2 * pair G (u i).beta (location (u i) (k+1)))
      l (𝓝 (Z p (k+1))) := matchAxis (k+1)
  have above : Z p (k+1) < D := lt_add_one _
  apply ((freq M).and_eventually (lim.eventually (gt_mem_nhds above))).mono
  rintro i ⟨⟨h,loc,j,L,r,m,pr,big,place,s,B,E,b,v,x,y,g,d,cost⟩,low⟩
  refine ⟨h,loc,?_⟩
  have rate : ((2:ℝ)^m)^(2*r) ≤ t^L := by
    rw [pow_mul]
    refine (pow_le_pow_left₀ (by positivity) (late m big).1 r).trans ?_
    rw [← pow_mul]
    exact pow_le_pow_right₀ ht.le place
  have a := Transfer.suppress_flow (slide (u i) h) ct (su_symm 2 (by decide))
    (su_cyclic 2 (by decide)) (su_bound 2 (by decide)) (u i).beta s b v x y
    (one_le_pow₀ (by norm_num)) g d ht.le rate
    (Nat.mul_le_mul_right r (by omega)) (Transfer.fit_mul ht fit)
  have z := Transfer.absorb_flow cost ((late m big).2 r pr) a
  change w i^2 * corr G (periodN (u i)) (u i).beta (2*(slide (u i) h).b) < D at low
  have nn : 0 ≤ t^2-1 := by nlinarith only [ht]
  linarith only [z,te,mul_le_mul_of_nonneg_left low.le nn]

theorem joint_step {k : ℕ} (c : joint u l w k) : 257 * Z p (k+1) ≤ Z p k := by
  by_contra! bad
  let ε := (257 * Z p (k+1) - Z p k) / 258
  have ep : 0 < ε := by unfold ε; linarith only [bad]
  have lim : Tendsto (fun i => 257 * (w i^2 * pair G (u i).beta (location (u i) (k+1))) -
      w i^2 * pair G (u i).beta (location (u i) k)) l (𝓝 (257 * Z p (k+1) - Z p k)) :=
    ((matchAxis (k+1)).const_mul 257).sub (matchAxis k)
  have e : 257*ε < 257 * Z p (k+1) - Z p k := by unfold ε; linarith only [bad]
  obtain ⟨i,⟨ok,h,err⟩,hi⟩ := ((joint_error u l w p matchAxis c ep).and_eventually
    (lim.eventually (lt_mem_nhds e))).exists
  have d := Tilt.signal _ _ h
  change 257 * (pair G (u i).beta (location (u i) (k+1)) -
    (slide (u i) ok).far ct (u i).beta) ≤ pair G (u i).beta (location (u i) k) at d
  linarith only [mul_le_mul_of_nonneg_left d (sq_nonneg (w i)),hi,err]

theorem gap_of_joint {A : Axis} {d : ℕ} (P : Rotation A d) (hd : 6 ≤ d)
    (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
    (tests : ∀ᶠ k : ℕ in atTop, joint u l w k) : Gap A := by
  apply gap_of_improved p P hd curl
  filter_upwards [tests] with k hk
  exact joint_step u l w p matchAxis hk

#print axioms joint_error
#print axioms joint_step
#print axioms gap_of_joint
end ObliqueWilson.Time.Dyadic
