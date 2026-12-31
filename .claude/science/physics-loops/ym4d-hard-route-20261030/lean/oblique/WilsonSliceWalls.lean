import WilsonSlicePeel
import WilsonSliceReach

/-!
A local force at a moving wall detects just one prediction. Forces
two or more time steps apart are orthogonal, without any restriction
on the spatial positions chosen at different times.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Time.Shift
open Fold Wave Response Response.Screen Overlap.Two
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (w : Shift N) (β : ℝ)

theorem misses {i : ℕ} (hi : i < w.b-w.a) {p : Face N}
    (hp : (p.val.1 2).val = w.a+i) (k : ℕ) (ne : k ≠ i) :
    outside p (w.nextField β k) := by
  intro U V e
  apply predict_layer (w.layer k).depth ct β (by decide)
  intro x hx
  apply e x
  rintro rfl
  rw [Slab.wall,hp] at hx
  simp only [layer] at hx
  have := w.room
  omega

theorem detects {i : ℕ} (hi : i < w.b-w.a) {a : Sweep w} (h : w.onPlane i a)
    (k : ℕ) :
    test (law G N β) (a.direction β (w.nextField β i)) (w.nextField β k) =
      if k = i then a.slope β (w.nextField β i) else 0 := by
  split
  · next eq => rw [eq,a.pairing]
  · next ne =>
    rw [symmetry,Sweep.direction,Screen.vector,map_sum]
    apply sum_eq_zero
    intro p hp
    rw [symmetry]
    exact invisible β p _ _ (w.misses β hi (h p hp) k ne)

theorem misses_force (p q : Face N) (j : Move) (far : p.val.1 ∉ Local.nbr q.val.1)
    (f : Obs G N) (hf : outside p f) : outside p (force β q j f) := by
  intro U V e
  have m (k : Move) : moved β q k f U = moved β q k f V := by
    apply hf (rot β q k U) (rot β q k V)
    intro x hx
    funext l
    exact congrArg (fun v : Fin 4 → SU =>
      moves (choose β) q k.1.castSucc k.2 k.2 x l * v l) (e x hx)
  have a (k : Move) := accept_out β q k p far U V e
  simp only [force,flux,Screen.jump,ContinuousMap.add_apply,ContinuousMap.sub_apply,
    ContinuousMap.mul_apply,a,m,hf U V e]

theorem separate {i k : ℕ} (hi : i < w.b-w.a) (ne : k ≠ i)
    {a b : Sweep w} (h : w.onPlane i a)
    (sep : ∀ p ∈ a.D, ∀ q ∈ b.D, p.val.1 ∉ Local.nbr q.val.1) :
    test (law G N β) (a.direction β (w.nextField β i))
      (b.direction β (w.nextField β k)) = 0 := by
  unfold Sweep.direction Screen.vector
  rw [symmetry,map_sum]
  apply sum_eq_zero
  intro p hp
  rw [symmetry,map_sum]
  apply sum_eq_zero
  intro q hq
  exact invisible β p _ _ (misses_force β p q _ (sep p hp q hq) _
    (w.misses β hi (h p hp) k ne))

theorem first_depth {i : ℕ} (hi : i < w.b-w.a)
    {p : Face N} (hp : (p.val.1 2).val = w.a+i) :
    w.first.depth.r p.val.1 = 3+i := by
  have := w.room
  change w.first.level _ = _
  simp only [Slab.level,first,cut,hp]
  split_ifs <;> omega

theorem distant {i k : ℕ} (hi : i < w.b-w.a) (hk : k+1 < i)
    {a b : Sweep w} (h : w.onPlane i a) (g : w.onPlane k b) :
    test (law G N β) (a.direction β (w.nextField β i))
      (b.direction β (w.nextField β k)) = 0 := by
  apply w.separate β hi (by omega) h
  intro p hp q hq hn
  have l := Shift.one_step w.first.depth _ _ hn
  rw [w.first_depth hi (h p hp),w.first_depth (by omega : k < w.b-w.a) (g q hq)] at l
  omega

#print axioms detects
#print axioms separate
#print axioms distant
end ObliqueWilson.Time.Shift
