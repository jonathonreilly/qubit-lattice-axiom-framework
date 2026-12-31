import WilsonShearLate

/-! Only short tables in the matching hypothesis. A possible
sufficient condition uses ordinary Wilson correlations, with a
uniform relative comparison at half distance and a single late
test on each of selected refinements. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

variable (L : Mesh) (X : Block L)

def Aligned : Prop := ∀ᶠ j in atTop, ∀ᶠ n in atTop, aligned L n j

theorem dyadic (timing : ∀ k : ℕ, ∀ᶠ n in atTop, L.t n (1/R k) = 2^(n-k)) :
    Aligned L := by
  apply Eventually.of_forall
  intro j
  filter_upwards [timing 0,timing (5*j+1),eventually_ge_atTop (5*j+2)] with n a b e
  rw [show R 0 = 1 by simp [R],div_one,Nat.sub_zero] at a
  rw [show 1/R (5*j+1) = tick j by
    rw [tick,R_succ,R,R,mul_comm 5 j,pow_mul]] at b
  have h : 2 * Moments.before j * 2^(n-(5*j+2)) * 2 = (2:ℕ)^n := by
    unfold Moments.before
    rw [← pow_mul,← pow_succ',← pow_add,← pow_succ,show j*5+1+(n-(5*j+2))+1 = n by omega]
  refine ⟨2^(n-(5*j+2)),?_,?_⟩
  · rw [step,a,← h,Nat.mul_div_cancel _ (by decide : 0 < 2)]
  · rw [b,← pow_succ',show n-(5*j+2)+1 = n-(5*j+1) by omega]

def Late : Prop :=
  ∃ κ C : ℝ, 0 < κ ∧ κ < 1 ∧
    ∀ k : ℕ, ∃ᶠ n in atTop, ∃ m, k ≤ m ∧ relative L X n m κ C

theorem wins_of_late (align : Aligned L) (h : Late L X) : Wins L X := by
  obtain ⟨κ,C,a,b,q⟩ := h
  have nn : ∀ᶠ n in atTop, 0 ≤ lag L X n 1 := by
    simpa only [← at_scale,pow_zero] using positive L X 0
  apply Eventually.frequently
  filter_upwards [align,margin a b C] with j good pay
  refine ((q (2^j+1)).and_eventually
    (good.and ((large_step L).and (nn.and (fits_lag L X (2^j)))))).mono ?_
  rintro n ⟨⟨m,le,w⟩,ok,lo,p,r⟩
  exact reaches L X a ok lo p r le w pay

variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p) (P : Shape)
variable {A : Axis} {D : ℕ} (J : Rotation A D) (hd : 6 ≤ D)

include hd J in
theorem gap_of_late (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
    (g : Grids K P L X) (align : Aligned L) (h : Late L X) : Gap A :=
  gap_of_wins K P J hd L X curl g (wins_of_late L X align h)

#print axioms dyadic
#print axioms wins_of_late
#print axioms gap_of_late
end ObliqueWilson.Time.Shear.Probe.LocalTime
