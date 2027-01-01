import RadiusFork

/-! Discrete interior continuity from reflection positivity.
Double the distance back from b while keeping the anchor fixed. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh) (X : Block L)


variable {n a b c : ℕ}

def atHeight (n t : ℕ) := Shear.Probe.pair (L.β n) (X.f n) (X.f n) (t+t)

theorem falling (rev : X.f n ∘ Fin.rev = X.f n) (ha : 5 ≤ a) (ab : a ≤ b)
    (room : b+a+X.depth n ≤ L.B n+1+1) :
    atHeight L X n b ≤ atHeight L X n a := by
  have v := Recovery.envelope (L.β n) (X.f n) (B:=L.B n+1) rfl (X.odd n) ha ab room
  simpa only [rev,max_self,atHeight] using v

theorem chord (hc : 4 ≤ c) (avg : c+b = a+a) (ab : a ≤ b)
    (room : b+X.depth n+4 ≤ L.B n+1) :
    2 * atHeight L X n a ≤ atHeight L X n c + atHeight L X n b := by
  let d := L.B n+1-4
  have lo : 4 ≤ d := by unfold d; omega
  have hi : d+4 ≤ L.B n+1 := by unfold d; omega
  have cb : c + X.depth n ≤ d := by unfold d; omega
  have bb : b + X.depth n ≤ d := by unfold d; omega
  let F := packet (N:=side L n) (L.β n) rfl lo hi (X.f n)
  have e := Columns.two (L.β n) (F c) (F b)
  unfold F at e
  rw [Q,Q,packets _ _ lo hi _ _ (X.odd n) (X.odd n) hc cb (by omega) bb,
    packets _ _ lo hi _ _ (X.odd n) (X.odd n) hc cb hc cb,
    packets _ _ lo hi _ _ (X.odd n) (X.odd n) (by omega) bb (by omega) bb,avg] at e
  exact e

theorem double (rev : X.f n ∘ Fin.rev = X.f n) (lo : 5 ≤ step L n)
    (m : ℕ) (sa : step L n ≤ a) (ab : a ≤ b) (room : b+step L n+X.depth n ≤ L.B n+1)
    (space : step L n + 2^m*(b-a) ≤ b) :
    R m * (atHeight L X n a - atHeight L X n b) ≤ atHeight L X n (step L n) := by
  induction m generalizing a with
  | zero =>
    have l : 4 ≤ L.B n+1-4 := by omega
    have h : L.B n+1-4+4 ≤ L.B n+1 := by omega
    have w : b+X.depth n ≤ L.B n+1-4 := by omega
    have z : 0 ≤ atHeight L X n b := by
      rw [atHeight,← packets (N:=side L n) _ rfl l h _ _ (X.odd n) (X.odd n)
        (by omega) w (by omega) w]
      exact Columns.nonneg _ _
    rw [show R 0 = 1 by rfl,one_mul]
    exact (sub_le_self _ z).trans (falling L X rev lo sa (by omega))
  | succ m ih =>
    rw [pow_succ,mul_assoc] at space
    have p := Nat.mul_le_mul_right (2*(b-a)) (one_le_pow₀ (n:=m) (by decide : 1 ≤ (2:ℕ)))
    let c := a-(b-a)
    have e : c+b = a+a := by unfold c; omega
    have u : step L n ≤ c := by omega
    have t := ih u (by omega) (by rw [show b-c = 2*(b-a) by omega]; exact space)
    have v := chord L X (n:=n) (by omega) e ab (by omega)
    rw [R_succ]
    linarith only [t,mul_le_mul_of_nonneg_left v (R_pos m).le]

#print axioms falling
#print axioms chord
#print axioms double
end Drift
end ObliqueWilson.Time.Staple.Radius
