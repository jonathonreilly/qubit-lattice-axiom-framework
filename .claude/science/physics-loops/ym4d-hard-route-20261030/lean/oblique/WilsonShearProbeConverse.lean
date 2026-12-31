import WilsonShearProbeCriterion

/-! With full matching for translates of just one fixed block,
the sparse test is also necessary, even for a vanishing probe. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe
open Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p)
variable (P : Shape) {A : Axis} {D : ℕ} (J : Rotation A D)
open Wave.Band.Transverse

variable (L : Mesh) (X : Block L) {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]

def Matched : Prop :=
  ∀ k : ℕ, 1 ≤ k → Tendsto (fun n => lag L X n k) atTop (𝓝 (signal K P k))

theorem weak_of_match (h : Matched K P L X) : Weak K P L X ℝ := by
  refine .of_forall fun j => ?_
  have g : Tendsto (fun n => corr L X X n j) atTop (𝓝 (signal K P (R j))) := by
    simpa only [at_scale,Nat.cast_pow,Nat.cast_ofNat,R] using
      h (2^j) (one_le_pow₀ (by decide))
  have a := ge_of_tendsto g (positive L X j)
  let v := sqrt (signal K P (R j))
  have e : ‖v‖^2 = signal K P (R j) := by
    rw [Real.norm_eq_abs,sq_abs]
    exact sq_sqrt a
  refine ⟨v,e,subset_closure (show Seen L X j v v from ?_)⟩
  exact ⟨X,by rw [real_inner_self_eq_norm_sq,e]; exact g,by rw [e]; exact g⟩

theorem exp_bound {δ : ℝ} (hd : 0 < δ)
    (edge : ∀ᵐ z ∂p.law.μ, 0 < p.law.E z → δ ≤ p.law.E z)
    (m : ℕ) (hm : 1 ≤ m) :
    signal K P (m+1) < exp (-(δ/2)) ^ m * ((p.u 1).V + 1) := by
  have a := (p.u 1).bounds.1
  have b : 1 ≤ (m:ℝ) := by exact_mod_cast hm
  have e : 1 ≤ ((m:ℝ)+1)/2 := by linarith
  have q : 0 < ((m:ℝ)+1)/2 := by linarith
  have v : (p.u (m+1)).V ≤ exp (-(δ/2)) ^ m * (p.u 1).V := by
    by_cases live : p.law.μ = 0
    · rw [p.heat _ (by positivity),CurlRay.heat,live,integral_zero_measure]
      positivity
    have u := rate (atZero p) live edge q
    rw [show 2*(((m:ℝ)+1)/2) = m+1 by ring,zero_value _ (by positivity),zero_value _ q] at u
    apply u.trans
    rw [← Real.exp_nat_mul]
    exact mul_le_mul (exp_monotone (by linarith)) (reserve p e)
      (p.u _).bounds.1 (exp_pos _).le
  exact ((Probe.sandwich K P (show 0 < (m:ℝ)+1 by positivity)).1.trans v).trans_lt
    (mul_lt_mul_of_pos_left (by linarith) (by positivity))

theorem sparse_of_gap (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ A.energy)
    (h : Matched K P L X) (gap : Gap A) : Sparse L X := by
  obtain ⟨δ,hδ,g⟩ := gap.2
  have edge : ∀ᵐ z ∂p.law.μ, 0 < p.law.E z → δ ≤ p.law.E z :=
    support.mono fun _ hz => g _ hz
  refine ⟨exp (-(δ/2)),(p.u 1).V+1,exp_pos _,exp_lt_one_iff.mpr (by linarith),?_⟩
  have a : signal K P (↑(1:ℕ)) < (p.u 1).V + 1 := by
    rw [Nat.cast_one]
    linarith only [(Probe.sandwich K P one_pos).1]
  apply Filter.Eventually.frequently
  filter_upwards [eventually_ge_atTop 1] with m hm
  have b := h (m+1) (by omega)
  rw [Nat.cast_succ] at b
  apply Filter.Eventually.frequently
  filter_upwards [(h 1 le_rfl).eventually (gt_mem_nhds a),
    b.eventually (gt_mem_nhds (exp_bound K P hδ edge m hm))] with n hn zn
  exact ⟨hn.le,Or.inr zn.le⟩

include J in
theorem gap_iff_diagonal (hd : 6 ≤ D)
    (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
    (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ A.energy)
    (h : Matched K P L X) : Gap A ↔ Diagonal L X :=
  ⟨fun g => diagonal_of_sparse L X (sparse_of_gap K P L X support h g),
    gap_of_diagonal K P J L X hd curl (weak_of_match K P L X h)⟩

#print axioms weak_of_match
#print axioms exp_bound
#print axioms sparse_of_gap
#print axioms gap_iff_diagonal
end ObliqueWilson.Time.Shear.Probe
