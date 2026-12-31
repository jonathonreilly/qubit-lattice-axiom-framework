import WilsonSliceFlowSum

/-!
An absolute time difference of kernels, tested on positive vectors.
The squared kernel norm at the shorter scale enters logarithmically.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Flow
open Fold Wave Transfer

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]

theorem choose_scale {z L v M A : ℝ} (hz : 0 < z) (hp : 0 < L) (hm : 0 ≤ M)
    (l : z^2 ≤ L) (a : z^2*A ≤ L)
    (h : L*(z⁻¹*v) ≤ 2*L*(z⁻¹)^2*M+2*A*M+10*M) :
    z*v ≤ 14*M := by
  have r := mul_le_mul_of_nonneg_left h (sq_nonneg z)
  rw [mul_add,mul_add,show z^2*(L*(z⁻¹*v))=L*(z*v) by field_simp,
    show z^2*(2*L*(z⁻¹)^2*M)=2*L*M by field_simp] at r
  apply le_of_mul_le_mul_left _ hp
  linarith only [r,mul_le_mul_of_nonneg_right a hm,mul_le_mul_of_nonneg_right l hm]

namespace Powers
variable {K : ℕ → PairKernel G N} {m L : ℕ} {M z B : ℝ} {f : Obs G N}
  (a : Powers K m) (pf : Pos f) (unit : n2 f = 1) (pl : 0 < L) (hm : 4*L+2 ≤ m)
  (cap : ∀ r, r ≤ 4*L+2 → moment (K 1) f r ≤ M) (hb : 1 ≤ B)
  (hsq : hs (K L) ≤ B)
include a pf unit pl hm cap hb hsq

theorem estimate (hz : 0 < z) (l : z^2 ≤ (L:ℝ)) (b : z^2*Real.log B ≤ (L:ℝ)) :
    z*variation K f (4*L) ≤ 14*M := by
  have pm : 1 ≤ M := unit.symm.trans_le (cap 0 (by omega))
  have pb := zero_lt_one.trans_le hb
  have q := orbit_pos a.pos f pf
  have first : ent K f (4*L) L ≤ Real.log B*M+1 := by
    have t := entropy_upper pf (q (4*L-L)) (a.strict pl (by omega)) pb
    rw [a.integrated f pl (by omega) (r:=2*L) (by omega)] at t
    exact t.trans (add_le_add (mul_le_mul_of_nonneg_left (cap _ (by omega))
      (Real.log_nonneg hb)) ((mul_le_mul_of_nonneg_left hsq
        (inv_nonneg.mpr pb.le)).trans_eq (inv_mul_cancel₀ pb.ne')))
  have last : -M ≤ ent K f (4*L) (3*L) := by
    have t := entropy_lower pf (q (4*L-3*L)) (a.strict (i:=3*L) (by omega) (by omega))
    rw [show ip f f = 1 from unit,one_mul] at t
    exact (neg_le_neg (cap (4*L-3*L) (by omega))).trans t
  apply choose_scale hz (by exact_mod_cast pl : 0 < (L:ℝ)) (zero_le_one.trans pm) l b
  exact sum_bound _ (convex a.sym f) (moment_nn f) cap (ent K f (4*L)) pl
    (fun _ _ hi e => a.step_bound pf hm cap (inv_nonneg.mpr hz.le) hi e) first last pm

end Powers
#print axioms choose_scale
#print axioms Powers.estimate
end ObliqueWilson.Time.Flow
