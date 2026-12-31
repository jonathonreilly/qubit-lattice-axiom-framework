import WilsonShearProbeChain

/-! The late separation can depend on the refinement. A single
fixed decrement on that diagonal, plus control at one and weak
identification, suffices without a rate of convergence. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe
open Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p)
variable (P : Shape) {A : Axis} {D : ℕ} (J : Rotation A D)
open Wave.Band.Transverse

variable (L : Mesh) (X : Block L) {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]

theorem sparse_small (ok : Diagonal L X) : Small L X := by
  obtain ⟨κ,C,hκ,hk,h⟩ := envelope L X ok
  have u := transient (neg_pos.mpr (Real.log_neg hκ hk)) (C/κ)
  intro ε he
  filter_upwards [u.eventually (gt_mem_nhds he)] with j hj
  have p : 1 ≤ (2:ℕ)^j := one_le_pow₀ (by decide)
  have a : exp (-(-log κ * R j)) = κ^(2^j) := by
    rw [neg_mul,neg_neg,mul_comm]
    have b := Real.exp_nat_mul (log κ) (2^j)
    simpa only [Nat.cast_pow,Nat.cast_ofNat,Real.exp_log hκ,R] using b
  have e : κ^((2:ℕ)^j-1)*C = exp (-(-log κ * R j)) * (C/κ) := by
    rw [a,← mul_div_assoc,eq_div_iff hκ.ne',mul_right_comm,← pow_succ,Nat.sub_add_cancel p]
  refine (h _ p).mono ?_
  intro n hn
  rw [at_scale,e] at hn
  exact (mul_le_mul_of_nonneg_left hn (by positivity : 0 ≤ R j^8)).trans hj.le

include J in
theorem gap_of_diagonal (hd : 6 ≤ D)
    (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
    (weak : Weak K P L X H) (ok : Diagonal L X) : Gap A :=
  gap_of_weak K P J L X hd curl weak (sparse_small L X ok)

#print axioms sparse_small
#print axioms gap_of_diagonal
end ObliqueWilson.Time.Shear.Probe
