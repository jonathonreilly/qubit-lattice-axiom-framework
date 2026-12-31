import WilsonShearProbeWeak

/-! A one-unit decline far down a finite sequence propagates
backward through the Gram inequality. No reading is divided out. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)
namespace Probe
open Smear
variable {B d : ℕ} (per : N = 2*B) (lo : 4 ≤ d) (hi : d+4 ≤ B)
open StressCharge Filter Topology
variable (L : Mesh) (X : Block L) {n m k : ℕ} {κ : ℝ}

def lag (n k : ℕ) :=
  pair (L.β n) (X.f n) (X.f n) (k * step L n + k * step L n)

theorem at_scale (n j : ℕ) : lag L X n (2^j) = corr L X X n j := rfl

theorem backward (Y Z : Obs G N) (hκ : 0 < κ) (h : Q β Z ≤ κ * bil β Y Z) :
    bil β Y Z ≤ κ * Q β Y := by
  have e := nonneg β (Z - κ • Y)
  rw [Q,map_sub,map_smul,Columns.sym β _ Z,Columns.sym β _ Y,
    map_sub,map_sub,map_smul,map_smul,Columns.sym β Z Y] at e
  simp only [smul_eq_mul] at e
  unfold Q at *
  apply le_of_mul_le_mul_left _ hκ
  linarith only [e,h]

def room (n k : ℕ) := (k+1) * step L n + X.depth n + 4 ≤ L.B n+1

theorem prev (hs : 4 ≤ step L n) (hk : 1 ≤ k) (fit : room L X n (k+1))
    (hκ : 0 < κ) (drop : lag L X n (k+2) ≤ κ * lag L X n (k+1)) :
    lag L X n (k+1) ≤ κ * lag L X n k := by
  let a := k * step L n
  let b := (k+2) * step L n
  have ha : 4 ≤ a := hs.trans (Nat.le_mul_of_pos_left _ hk)
  have hab : a ≤ b := Nat.mul_le_mul_right _ (by omega)
  change b + X.depth n + 4 ≤ L.B n+1 at fit
  let d := L.B n+1-4
  have lo : 4 ≤ d := by unfold d; omega
  have hi : d+4 ≤ L.B n+1 := by unfold d; omega
  have bc : b+X.depth n ≤ d := by unfold d; omega
  have per : side L n = 2*(L.B n+1) := rfl
  let F := packet (L.β n) per lo hi (X.f n)
  have e : Q (L.β n) (F a) = lag L X n k :=
    packets _ per lo hi _ _ (X.odd n) (X.odd n) ha (by omega) ha (by omega)
  have f : Q (L.β n) (F b) = lag L X n (k+2) :=
    packets _ per lo hi _ _ (X.odd n) (X.odd n) (by omega) bc (by omega) bc
  have g : bil (L.β n) (F a) (F b) = lag L X n (k+1) := by
    rw [show F = _ from (rfl : F = packet (L.β n) per lo hi (X.f n)),
      packets _ per lo hi _ _ (X.odd n) (X.odd n) ha (by omega) (by omega) bc,lag]
    congr 1
    unfold a b
    ring
  rw [← f,← g] at drop
  rw [← g,← e]
  exact backward _ _ _ hκ drop

#print axioms backward
#print axioms prev
end Probe
end ObliqueWilson.Time.Shear
