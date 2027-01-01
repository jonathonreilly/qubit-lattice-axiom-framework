import WilsonShearProbeChain

/-! A finite reflected pair at one end of a period equals a pair
at the other end with the order of the time slices reversed. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime.Recovery
open Fold Wave Response Columns Smear
attribute [local instance] Response.countable Response.prob

variable {N B m : ℕ} [NeZero N] (β : ℝ) (F : Fin m → Obs G N)

theorem swap (f g : Obs G N) {r s : ℕ} (h : r+s = N) :
    cross β 2 f g (r:ZMod N) = cross β 2 g f (s:ZMod N) := by
  have e : (r:ZMod N) + s = 0 := by rw [← Nat.cast_add,h,ZMod.natCast_self]
  have a := shift_pair β 2 r s g f
  rw [e,slide_zero,Columns.sym] at a
  exact a

theorem opposite_pair (per : N = 2*B) {a b : ℕ} (sum : a+b+m = B+1) :
    pair β F F (a+a) = pair β (F ∘ Fin.rev) (F ∘ Fin.rev) (b+b) := by
  rw [pair,pair,Finset.sum_comm]
  refine sum_equiv Fin.revPerm (by simp) (fun i _ => ?_)
  refine sum_equiv Fin.revPerm (by simp) (fun j _ => ?_)
  simp only [Function.comp_apply,Fin.revPerm_apply,Fin.rev_rev]
  exact congrArg Neg.neg (swap β _ _ (by simp only [Fin.val_rev]; omega))

theorem convex_pairs (per : N = 2*B) (odd : ∀ i, F i ∈ oddSlab) {a : ℕ}
    (ha : 4 ≤ a) (room : a+2+m+4 ≤ B) :
    2*pair β F F (a+1+(a+1)) ≤ pair β F F (a+a) + pair β F F (a+2+(a+2)) := by
  have lo : 4 ≤ B-4 := by omega
  have hi : B-4+4 ≤ B := by omega
  have h : a+m ≤ B-4 := by omega
  have t : a+2+m ≤ B-4 := by omega
  have e := Columns.two β (packet β per lo hi F a) (packet β per lo hi F (a+2))
  rw [Q,Q,packets β per lo hi F F odd odd ha h (by omega) t,
    packets β per lo hi F F odd odd ha h ha h,
    packets β per lo hi F F odd odd (by omega) t (by omega) t,
    show a+(a+2) = a+1+(a+1) by omega] at e
  exact e

#print axioms opposite_pair
#print axioms convex_pairs
end ObliqueWilson.Time.Shear.Probe.LocalTime.Recovery
