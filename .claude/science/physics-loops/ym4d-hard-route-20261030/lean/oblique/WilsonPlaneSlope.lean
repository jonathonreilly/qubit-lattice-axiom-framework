import WilsonPlaneChain

/-!
Bound the mean logarithmic change across a long strip using only
the first t increments of the block entropy. The last width need
not equal the others. No strip of width one is needed.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Information
open Fold Wave Split

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

namespace Strip

def rise (N : ℕ) [NeZero N] (t : ℕ) := J ct β N (t+1) - J ct β N 1

theorem secant {t h : ℕ} (size : t+1 < N) (pos : 0 < h) (le : h ≤ t) :
    t * rise ct β N h ≤ h * rise ct β N t := by
  induction t, le using Nat.le_induction with
  | base => exact le_rfl
  | succ n hn ih =>
    have b (k : ℕ) (hk : k ≤ n) :
        rise ct β N k ≤ k * (J ct β N (n+1+1) - J ct β N (n+1)) := by
      induction k with
      | zero => simp [rise]
      | succ k hki =>
        have a := Information.convex ct β (N := N) (s:=1) (l:=k+1) (n:=n+1)
          (by omega) (by omega)
        rw [Nat.cast_succ]
        unfold rise at *
        linarith only [a,hki (by omega)]
    have v : ((n:ℝ)+1) * rise ct β N n ≤ n * rise ct β N (n+1) := by
      have c := b n le_rfl
      unfold rise at *
      linarith only [c]
    rw [Nat.cast_succ]
    apply le_of_mul_le_mul_left _ (show 0 < (n:ℝ) by exact_mod_cast (pos.trans_le hn))
    linarith only [mul_le_mul_of_nonneg_left (ih (by omega)) (show 0 ≤ (n:ℝ)+1 by positivity),
      mul_le_mul_of_nonneg_left v (Nat.cast_nonneg (α:=ℝ) h)]

theorem small (L : Slab N) {g : Obs G N} (hg : (one N L.b).reads g)
    (pg : ∀ U, 0 < g U) :
    bulk L ct β + meanLog β g - meanLog β (send ct β L g) ≤ rise ct β N (L.b-L.a) := by
  let := probability (N := N) G ct β
  have := L.span
  have := L.right
  have p : ∀ U, 0 < part L.depth ct β true U := fun U => Real.exp_pos _
  have v := Region.variational ct β _ _ (start L) _
    (product (kept ct β L) ((one N L.b).reads_mono _ (last L) hg))
    (fun U => mul_pos (p U) (pg U))
  rw [log_mul β p pg, Slab.count,
    linear ct β L.a 1 (by omega) (by omega) (fun x => in_block x _ _)] at v
  exact v

theorem total {t : ℕ} (lo : 3 ≤ t) (size : t+1 < N)
    (n : ℕ) (L : Slab N) (width : L.b = L.a+n) (g : Obs G N)
    (hg : (one N L.b).reads g) (pg : ∀ U, 0 < g U) :
    t * (bulk L ct β + meanLog β g - meanLog β (send ct β L g)) ≤
      n * rise ct β N t := by
  let := probability (N := N) G ct β
  induction n using Nat.strong_induction_on generalizing L g with
  | h n ih =>
    have := L.span
    have := L.left
    have := L.right
    by_cases a : n ≤ t
    · have h := small ct β L hg pg
      rw [show L.b-L.a=n by omega] at h
      exact (mul_le_mul_of_nonneg_left h (Nat.cast_nonneg t)).trans
        (secant ct β size (by omega) a)
    let k := min t (n-2)
    have b : 2 ≤ k ∧ k ≤ t ∧ k+2 ≤ n := by unfold k; omega
    let A : Slab N := ⟨L.a,L.a+k,L.left,by omega,by omega⟩
    let B : Slab N := ⟨L.a+k,L.b,by omega,by omega,L.right⟩
    have x := ih k (by omega) A rfl (send ct β B g) ((one N B.a).reads_avg _)
      (positive ct β B pg)
    have y := ih (n-k) (by omega) B (by simp only [B]; omega) g hg pg
    have e : bulk L ct β = bulk A ct β + bulk B ct β := by
      have join : part L.depth ct β true = part A.depth ct β true * part B.depth ct β true := by
        ext U
        exact join_pieces L A B rfl rfl rfl β U
      change meanLog β (part L.depth ct β true) = _
      rw [join,log_mul β (fun _ => Real.exp_pos _) (fun _ => Real.exp_pos _)]
      rfl
    rw [e,chain ct β L A B rfl rfl rfl hg]
    rw [Nat.cast_sub (by omega)] at y
    linarith only [x,y]

#print axioms secant
#print axioms small
#print axioms total
end Strip
end ObliqueWilson.Time.Information
