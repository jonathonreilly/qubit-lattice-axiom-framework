import WilsonSliceBracket

/-!
For kernels centered at time c, doubling the displacement
multiplies squared distance by at least four. The difference
is a squared second difference at three wider spaced times.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]

theorem five {X Y Z V W : PairKernel G N} (l : bracket X Y = hs V)
    (r : bracket Y Z = hs W) (e : bracket X Z = hs Y) (f : bracket V W = hs Y) :
    4*hs (V-W) ≤ hs (X-Z) := by
  have p := hs_nn ((X-Y)-(Y-Z))
  rw [hs_sub,hs_sub,hs_sub,map_sub,interchange (X-Y) Y,
    interchange (X-Y) Z,map_sub,map_sub,interchange Y X,
    interchange Z X,interchange Z Y] at p
  rw [hs_sub,hs_sub]
  unfold hs at *
  linarith only [p,l,r,e,f]

variable (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  (β : ℝ) (I : Slab N) (ρ : ℝ) (c : ℕ)
include s cy

theorem centered {i j a : ℕ} (p : 0 < i) (u : i < a) (e : i+j = 2*a) (h : space I j) :
    bracket (blockK ct β I ρ i) (blockK ct β I ρ j) = hs (blockK ct β I ρ a) := by
  have eq : a-i+(a-i+i) = j := by omega
  have z := midpoint ct s cy β I ρ p (by omega : 0 < a-i) (by rw [eq]; exact h)
  rw [eq,show a-i+i = a by omega] at z
  exact z

theorem double {j : ℕ} (p : 0 < j) (l : 2*j < c) (h : space I (c+2*j)) :
    4*hs (blockK ct β I ρ (c-j) - blockK ct β I ρ (c+j)) ≤
    hs (blockK ct β I ρ (c-2*j) - blockK ct β I ρ (c+2*j)) := by
  apply five (Y:=blockK ct β I ρ c)
  all_goals apply centered ct s cy β I ρ <;> unfold space at * <;> omega

theorem dilate {j : ℕ} (p : 0 < j) (m : ℕ)
    (l : 2^m*j < c) (h : space I (c+2^m*j)) :
    (2^m:ℝ)^2 * hs (blockK ct β I ρ (c-j) - blockK ct β I ρ (c+j)) ≤
      hs (blockK ct β I ρ (c-2^m*j)) + hs (blockK ct β I ρ (c+2^m*j)) := by
  have a : (2^m:ℝ)^2 * hs (blockK ct β I ρ (c-j) - blockK ct β I ρ (c+j)) ≤
      hs (blockK ct β I ρ (c-2^m*j) - blockK ct β I ρ (c+2^m*j)) := by
    induction m with
    | zero => simp
    | succ m ih =>
      rw [pow_succ' (2:ℕ),Nat.mul_assoc] at l h ⊢
      have d := double ct s cy β I ρ c (by positivity : 0 < 2^m*j) l h
      have b := ih (by omega) (by unfold space at *; omega)
      rw [pow_succ' (2:ℝ)]
      linarith only [d,b]
  have y : 0 < 2^m*j := by positivity
  conv_rhs at a => rw [hs_sub,centered ct s cy β I ρ (a:=c) (by omega) (by omega) (by omega) h]
  linarith only [a,hs_nn (blockK ct β I ρ c)]

#print axioms five
#print axioms double
#print axioms dilate
end ObliqueWilson.Time.Transfer
