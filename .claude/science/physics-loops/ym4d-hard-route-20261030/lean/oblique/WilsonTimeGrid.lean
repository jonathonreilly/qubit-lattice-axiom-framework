import WilsonTimeSmear

/-!
A finite sum for the Wilson measure. The test is evaluated on
the mesh in a fixed reference annulus. On fitting grids all
nonzero terms have separation at least a quarter of the shell.
-/
noncomputable section
open YangMills.Wilson Finset
namespace ObliqueWilson.Time.Angular
open Fold

abbrev Grid := Fin 4 → ℤ
def box (a : ℕ) : Finset Grid := Icc (fun _ => -(a:ℤ)) (fun _ => (a:ℤ))
def loc (a : ℕ) (z : Grid) : X := fun i => (z i : ℝ) / a
def site (N : ℕ) (z : Grid) : Site N := fun i => (z i : ZMod N)

def bare (G : GaugeModel) (L : Window) (c : Cutoff) (k : ℕ) :=
  let a := shell c k
  (∑ z ∈ box a, smear L (loc a z) * pair G c.beta (site (periodN c) z)) / (a:ℝ)^4

theorem abs_radius {N : ℕ} [NeZero N] (v : ℤ) (h : 2*v.natAbs < N) :
    Fold.radius (v : ZMod N) = v.natAbs := by
  have a (n : ℕ) (l : 2*n < N) : Fold.radius (n : ZMod N) = n := by
    rw [Fold.radius,ZMod.val_natCast,Nat.mod_eq_of_lt (by omega),min_eq_left (by omega)]
  rcases le_total 0 v with t|t
  · rw [← a v.natAbs h] -- replace the target radius via the absolute value
    congr 1
    rw [← Int.cast_natCast,show (v.natAbs:ℤ) = v by omega]
  have b : (v : ZMod N) = -(v.natAbs : ZMod N) := by
    rw [← Int.cast_natCast,← Int.cast_neg,show -(v.natAbs:ℤ) = v by omega]
  rw [b]
  have c : Fold.radius (-(v.natAbs : ZMod N)) ≤ Fold.radius (v.natAbs : ZMod N) := by
    simpa [Fold.radius] using radius_sub (0:ZMod N) (v.natAbs : ZMod N)
  have d : Fold.radius (v.natAbs : ZMod N) ≤ Fold.radius (-(v.natAbs : ZMod N)) := by
    simpa [Fold.radius] using radius_sub (0:ZMod N) (-(v.natAbs : ZMod N))
  exact (le_antisymm c d).trans (a v.natAbs h)

theorem away {a : ℕ} {z : Grid} (pa : 0 < a) (h : 1/4 < S (loc a z)) :
    ∃ i, a < 4*(z i).natAbs := by
  by_contra! e
  have w (i) : loc a z i ^ 2 ≤ 1/16 := by
    have p : (0:ℝ) < a := by exact_mod_cast pa
    have v : -1/4 ≤ loc a z i ∧ loc a z i ≤ 1/4 := by
      have g : -(a:ℝ) ≤ 4*(z i:ℝ) ∧ 4*(z i:ℝ) ≤ a := by
        exact_mod_cast (show -(a:ℤ) ≤ 4*z i ∧ 4*z i ≤ (a:ℤ) by have := e i; omega)
      rw [loc,le_div_iff₀ p,div_le_iff₀ p]
      constructor <;> linarith
    nlinarith only [v.1,v.2]
  have u := sum_le_sum (s:=univ) (fun i _ => w i)
  rw [sum_const,card_univ,Fintype.card_fin,nsmul_eq_mul] at u
  norm_num at u
  exact not_le.mpr h (u.trans (by norm_num))

theorem separated (L : Window) (c : Cutoff) (k : ℕ) (ok : room c k)
    {z : Grid} (hz : z ∈ box (shell c k)) (nz : smear L (loc (shell c k) z) ≠ 0) :
    shell c k < 4 * extent (site (periodN c) z) := by
  have p := (start c).trans_le ((growing c).monotone (Nat.zero_le k))
  obtain ⟨i,e⟩ := away (by omega : 0 < shell c k) ((smooth_smear L).2.2 _ nz).1
  have l : -(shell c k:ℤ) ≤ z i := (mem_Icc.mp hz).1 i
  have r : z i ≤ (shell c k:ℤ) := (mem_Icc.mp hz).2 i
  have u := Dyadic.fit c ok
  have t := component (site (periodN c) z) i
  rw [site,abs_radius (z i) (by rw [Dyadic.period_eq]; omega)] at t
  omega

#print axioms abs_radius
#print axioms away
#print axioms separated
end ObliqueWilson.Time.Angular
