import WilsonPlaneSelect
import WilsonTimeShape

/-!
The squared loss is the norm of a linear map. For nearby times of
the same parity its change is controlled by a secant at an earlier
physical separation.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.SlabEnergy
open Fold Wave Information

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
open Curvature

def residual (d : ℕ) (f : Obs G N) := ahead ct β d f - planeMean ct β f

include ct
theorem triangle (f g : Obs G N) :
    energyOf β (f+g) ≤ 2 * energyOf β f + 2 * energyOf β g := by
  let := probability (N:=N) G ct β
  apply two_cost
  change test (law G N β) (f+g) (f+g) = _
  rw [map_add]

theorem split (d : ℕ) (a b : ℕ) :
    energyOf β (residual ct β d (difference ct N a b)) ≤
      2*singleLoss ct β N d a + 2*singleLoss ct β N d b := by
  let := probability (N:=N) G ct β
  let u := residual ct β d (pastMark ct N a)
  let v := residual ct β d (pastMark ct N b)
  have e : residual ct β d (difference ct N a b) = u + -v := by
    simp only [u,v,residual,difference,ahead,planeMean,map_sub]
    abel
  have m : energyOf β (-v) = energyOf β v := by
    change test (law G N β) (-v) (-v) = test (law G N β) v v
    rw [map_neg,symmetry,map_neg,symmetry,neg_neg]
  rw [e]
  have r := triangle ct β u (-v)
  rw [m] at r
  exact r

theorem compare (d : ℕ) (a b : ℕ) :
    singleLoss ct β N d a ≤ 2*singleLoss ct β N d b +
      2*energyOf β (ahead ct β d (difference ct N a b)) := by
  let := probability (N:=N) G ct β
  let f := residual ct β d (pastMark ct N b)
  let g := residual ct β d (difference ct N a b)
  have e : residual ct β d (pastMark ct N a) = f+g := by
    simp only [f,g,residual,difference,ahead,planeMean,map_sub]
    abel
  have t := triangle ct β f g
  rw [← e] at t
  have y : energyOf β g ≤ energyOf β (ahead ct β d (difference ct N a b)) := by
    unfold g residual
    rw [lost]
    exact sub_le_self _ ((Wave.square _).pos _)
  exact t.trans (add_le_add le_rfl (mul_le_mul_of_nonneg_left y (by norm_num)))

variable {H' a j u L : ℕ} (s : SymmTrace G) (cy : Cyclic G) (per : N = 2*H')
  (p : 3 ≤ u) (e : 2*u ≤ a) (l : a ≤ j) (b : j < a+L) (z : 2*j+3 ≤ H')
include s cy per p e l b z

theorem secant :
    (u:ℝ)*(corr G N β (2*a) - corr G N β (2*j)) ≤ L*corr G N β (2*u) := by
  have h : Regular.Shape (Regular.values G N β) u j 2 :=
    Regular.shape per ct β s cy p (by omega)
  have v := (h.bound (h:=a-u) (x:=u) (p:=1) (by decide) le_rfl (by omega)).1
  have w := (h.bound (h:=j-a) (x:=a) (p:=1) (by decide) (by omega) (by omega)).2
  rw [pow_one,one_mul,Nat.add_sub_of_le (by omega : u ≤ a)] at v
  rw [pow_one] at w
  simp only [Regular.block,Nat.add_sub_of_le (by omega : u ≤ a),Nat.add_sub_of_le l] at v w
  have t := (mul_le_mul_of_nonneg_left w (Nat.cast_nonneg (a-u))).trans
    ((mul_left_comm _ _ _).le.trans (mul_le_mul_of_nonneg_left v (Nat.cast_nonneg (j-a))))
  change ((a-u:ℕ):ℝ)*(corr G N β (2*a)-corr G N β (2*j)) ≤
    ((j-a:ℕ):ℝ)*(corr G N β (2*u)-corr G N β (2*a)) at t
  have x := sub_nonneg.mpr (lower_time ct β s cy per (by omega) l (by omega))
  have y := corr_nn ct β s cy per (a:=a) ⟨by omega,by omega⟩
  have f := corr_nn ct β s cy per (a:=u) ⟨p,by omega⟩
  have r : (u:ℝ) ≤ ((a-u:ℕ):ℝ) := by exact_mod_cast (show u ≤ a-u by omega)
  have q : ((j-a:ℕ):ℝ) ≤ L := by exact_mod_cast (show j-a ≤ L by omega)
  linarith only [t,mul_le_mul_of_nonneg_right r x,mul_le_mul_of_nonneg_right q f,
    mul_nonneg (Nat.cast_nonneg (j-a)) y]

theorem move_loss (par : ∃ m, j = a+2*m) :
    u*singleLoss ct β N H' a ≤ 2*u*singleLoss ct β N H' j + 2*L*corr G N β (2*u) := by
  let := probability (N:=N) G ct β
  obtain ⟨m,eq⟩ := par
  have k := lower_time ct β s cy per (a:=a+m) (b:=j) (by omega) (by omega) (by omega)
  rw [show 2*(a+m) = a+j by omega] at k
  have r := compare ct β (N:=N) H' a j
  rw [aligned_norm ct β per ⟨by omega,by omega⟩ ⟨by omega,by omega⟩ s cy] at r
  linarith only [secant ct β s cy per p e l b z,
    mul_le_mul_of_nonneg_left r (Nat.cast_nonneg u),mul_le_mul_of_nonneg_left k (Nat.cast_nonneg u)]

#print axioms split
#print axioms compare
#print axioms secant
#print axioms move_loss
end ObliqueWilson.Time.SlabEnergy
