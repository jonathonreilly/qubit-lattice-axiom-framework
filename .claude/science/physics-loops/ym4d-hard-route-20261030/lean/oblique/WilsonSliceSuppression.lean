import WilsonSliceSingle

/-!
A finite-volume power estimate in terms of one normalized
unmarked integral. No assumption of uniformity in N or β.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split

def constant (n : ℕ) (B : ℝ) := 16*(2*n+1)*(6*B)^n*B

theorem discard {B F A D X Y : ℝ} {n : ℕ} (b : 1 ≤ B) (a : 1 ≤ A)
    (x : X ≤ (6*B)^n*B) (y : Y ≤ B)
    (h : A*D*F ≤ 16*(((n:ℝ)+1)*X + n*Y)) : D*F ≤ constant n B := by
  have bp := zero_lt_one.trans_le b
  have u : B ≤ (6*B)^n*B :=
    le_mul_of_one_le_left bp.le (one_le_pow₀ (by linarith : 1 ≤ 6*B))
  unfold constant
  rcases le_total 0 (D*F) with p|p
  · linarith only [h,mul_le_mul_of_nonneg_right a p,
      mul_le_mul_of_nonneg_left x (by positivity : 0 ≤ (n:ℝ)+1),
      mul_le_mul_of_nonneg_left (y.trans u) (Nat.cast_nonneg (α:=ℝ) n)]
  · exact p.trans (by positivity)

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (w : Shift N) (ct : Continuous G.normalizedRealTrace)
  (s : SymmTrace G) (cy : Cyclic G) (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1)
  (β : ℝ) [IsProbabilityMeasure (law G N β)]
  {j m n d : ℕ} {B t : ℝ}
include s cy tr

theorem suppress (h : Fits w j (2^m*j) n) (b : 1 ≤ B)
    (bd : thermal w ct β j (2^m*j) ≤ B)
    (ht : 1 ≤ t) (rate : ((2:ℝ)^m)^d ≤ t^(2^m : ℕ))
    (hd : d ≤ n) (fit : (n:ℝ) ≤ ((n:ℝ)-d+1)*t) :
    ((2:ℝ)^m)^d * (w.far ct β - (t^2-1)*corr G N β (2*w.b)) ≤ constant n B := by
  let R := 2^m*j
  have a := h.basic
  have f := h.limit
  have u : (2^m+2)*j = R+2*j := Nat.add_mul _ _ _
  have v : space w.inner (n*(2*R+j)+2*j) := by
    unfold R
    unfold space at *
    omega
  have y : (2^m+2)*j ≤ endpoint w j R := by rw [u]; exact f.2.2.1
  have g : space w.inner ((2^m+2)*j) := by
    have x : space w.inner (endpoint w j R) := f.1
    unfold space at *
    omega
  have i : (d:ℝ) ≤ n := by exact_mod_cast hd
  refine discard b (by linarith only [i] : 1 ≤ (n:ℝ)-d+1)
    (h.total_le β ct s cy b bd (m:=m) rfl)
    (h.paths β ct s cy b bd _ (by rw [u]; omega) y) ?_
  exact power w ct s cy tr β (scale_pos _ _ _ _) h.shift h.start
    (by omega) v g (one_le_pow₀ (by norm_num)) ht rate hd fit

#print axioms discard
#print axioms suppress
end ObliqueWilson.Time.Transfer
