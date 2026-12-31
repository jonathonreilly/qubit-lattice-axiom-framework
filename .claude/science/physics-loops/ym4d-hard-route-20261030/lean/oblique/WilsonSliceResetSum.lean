import WilsonSliceResetEdge

/-!
A uniform bound on the discrepancy from 72, together with a
linear lower bound on the weighted signal. Constants need only
be independent of both the horizon m and the cutoff K.
-/
noncomputable section
open Finset
namespace ObliqueWilson.Time.Reset

variable (K m : ℕ)

def S := Curvature.signal (signal K) (2^m)
def T := Curvature.measured (fun i => read K i (trial K i)) (2^m)

theorem formula :
    T K m = Curvature.measured (Curvature.diff (signal K)) (2^m) := by
  unfold T Curvature.measured
  apply sum_congr rfl
  intro i hi
  have := mem_Ico.mp hi
  exact congrArg (Curvature.U i * ·) (captures K (by omega : 1 ≤ i))

theorem falls (n : ℕ) : Curvature.falls (signal K) n :=
  ⟨nonneg K n,fun _ _ _ h _ => decreases K h⟩

theorem reference : signal K 1 ≤ 4 := by simpa using (band K 0 (Nat.zero_le _)).2

variable {K m}

theorem growth (l : m ≤ K) :
    (m+1:ℝ)/2048 ≤ Curvature.samples (signal K) m := by
  have a := sum_le_sum (s:=range (m+1)) fun i h => (band K i
    (le_trans (Nat.le_of_lt_succ (mem_range.mp h)) l)).1
  rw [sum_const,card_range,nsmul_eq_mul,Nat.cast_succ] at a
  unfold Curvature.samples
  linarith only [a]

theorem large (h : 2^32 ≤ m) (l : m ≤ K) :
    (m:ℝ) ≤ 2^27 * S K m := by
  have v : 2 ≤ m := le_trans (by decide) h
  have a := (growth l).trans (Curvature.comparison _ v (falls K _))
  have b : (2:ℝ)^32 ≤ m := by exact_mod_cast h
  unfold S
  linarith only [a,b,reference K]

theorem discrepancy (h : 2 ≤ m) (l : m ≤ K) :
    |T K m - 72*S K m| ≤ 13*4^8*4 := by
  have e := edge_le K h l
  have k : 4 ≤ 2^m := pow_le_pow_right₀ (by decide : (1:ℕ) ≤ 2) h
  have a := Curvature.ceiling (signal K) (Curvature.diff (signal K)) k
    (nonneg _ _) (decreases K (Nat.le_succ _)) (fun _ _ => le_rfl)
  have t : signal K 4 ≤ 4 := (decreases K (by decide : 1 ≤ 4)).trans (reference K)
  rw [formula]
  unfold S
  apply abs_le.mpr
  constructor
  · linarith only [e,Curvature.telescope (signal K) k,nonneg K 4]
  · linarith only [a,t]

#print axioms formula
#print axioms growth
#print axioms large
#print axioms discrepancy
end ObliqueWilson.Time.Reset
