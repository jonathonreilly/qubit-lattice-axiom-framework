import WilsonSingle
import WilsonChord

/-!
In the exchanged crossing face, the Fold.gauge value at the origin
of the tangent link occurs only once. In the ordinary arrangement
it cancels. This computes the change of log likelihood exactly.
-/
noncomputable section
open YangMills.Wilson
namespace ObliqueWilson.Overlap
open Fold
variable {G : GaugeModel} {β : ℝ} {N : ℕ} {r : ℕ}
  (w : Frame G β) (y : Site N)

def point (h : G.Carrier) (z : Site N) := if z = y then h else (1:G.Carrier)

def motion (s : Moves) (U : Field G N) :=
  Fold.gauge (point y (w.H s.2.1 s.2.2)) (if s.1 then alter w.R y U else U)

theorem same_move (j : Fin 4) (s : Bool) (U : Field G N) :
    Same y (motion w y (true,j,s) U) (motion w y (false,j,s) U) := by
  intro x a h
  simp only [motion,Fold.gauge,Bool.false_eq_true,↓reduceIte,different y w.R U x a h]

variable [NeZero N]
def increment (T : Field G N → Field G N) (U : Field G N) (s : Moves) :=
  -β * action G (T (motion w y s U)) - (-β * action G (T U))

theorem span (cy : Cyclic G) (symm : SymmTrace G) (hn : 2 ≤ N)
    (U : Field G N) (i j : Moves) : increment w y id U i ≤ increment w y id U j + 6 := by
  have a (s : Moves) : action G (motion w y s U) =
      action G (if s.1 then alter w.R y U else U) := by
    simp only [action,motion,gauge_face cy]
  have v := abs_le.mp (action_price w cy symm hn y U)
  simp only [increment,id_eq,a]
  split_ifs <;> linarith only [v]

variable {y}
theorem crossing (flat : Flat r y) (hn : 2 ≤ N) (U : Field G N) :
    ∃ a b : G.Carrier, ∀ (s : Moves),
      energy G (Fold.flip (box N) r (motion w y s U)) (seamFace y) =
        1 - G.normalizedRealTrace
        (a * (w.H s.2.1 s.2.2 * (if s.1 then w.R * U y 2 else U y 2)) * b) := by
  let z := y - e N 0
  refine ⟨U (mirror z) (axis 0),
    (U (mirror (z+e N 2)) (axis 0))⁻¹ * (U (mirror z) (axis 2))⁻¹,?_⟩
  intro s
  let V := motion w y s U
  let T := Fold.flip (G := G) (box N) r
  have off (x : Site N) (hx : x 1 = y 1) (a : Fin 4) (ha : axis a ≠ 0)
      (le : (box N).r x ≤ r) : T V x a = U (mirror x) (axis a) := by
    have b : mirror x ≠ y := fun e => flat.skew ((congrFun e 0).symm.trans hx)
    have c : mirror x + Pi.single (axis a) 1 ≠ y := by
      intro e
      apply flat.skew
      have q : (mirror x) 0 = y 1 := hx
      simpa [Pi.single_apply,Ne.symm ha,q] using (congrFun e 0).symm
    simp only [T,Fold.flip,le,↓reduceIte,turn,V,motion,Fold.gauge,point,b,c,one_mul,inv_one,mul_one]
    split
    · exact different y w.R U _ _ (Or.inl b)
    · rfl
  have h : T V y 2 = w.H s.2.1 s.2.2 * (if s.1 then w.R * U y 2 else U y 2) := by
    have b : y + Pi.single (2:Fin 4) 1 ≠ y := forward_ne hn y 2
    simp only [T,Fold.flip,not_le.mpr (flat.outer y (Or.inl rfl)),↓reduceIte,V,motion,Fold.gauge,point,
      b,inv_one,mul_one]
    split <;> simp [alter]
  have l : z 1 = y 1 := by simp [z,e]
  have k : (z+e N 2) 1 = y 1 := by simp [l,e]
  change 1 - G.normalizedRealTrace
    (T V z 0 * T V (z+e N 0) 2 * (T V (z+e N 2) 0)⁻¹ * (T V z 2)⁻¹) = _
  rw [off z l 0 (by decide) flat.foot,off z l 2 (by decide) flat.foot,
    off _ k 0 (by decide) flat.side,show z+e N 0 = y from sub_add_cancel _ _,h,mul_assoc]

theorem mixed (cy : Cyclic G) (flat : Flat r y) (hn : 2 ≤ N) (U : Field G N) :
    Chord (increment w y id U) (increment w y (Fold.flip (box N) r) U) := by
  obtain ⟨a,b,cross⟩ := crossing w flat hn U
  obtain ⟨u,n,ev⟩ := w.chord (U y 2 * (b*a))
  refine ⟨β*(energy G (alter w.R y U) (seamFace y) - energy G U (seamFace y)),u,n,?_⟩
  intro j s
  have t := one_face flat (same_move w y j s U)
  have a₁ : energy G (motion w y (true,j,s) U) (seamFace y) =
      energy G (alter w.R y U) (seamFace y) := by simp [motion,gauge_face cy]
  have a₂ : energy G (motion w y (false,j,s) U) (seamFace y) =
      energy G U (seamFace y) := by simp [motion,gauge_face cy]
  simp only [diff,cross,a₁,a₂,Bool.false_eq_true,↓reduceIte] at t
  rw [mul_assoc a,cy a,mul_assoc a,cy a] at t
  simp only [mul_assoc] at t
  simp only [increment,id_eq]
  rw [← ev j s]
  have tv := congrArg (fun z => β*z) t
  linarith only [tv]

#print axioms span
#print axioms crossing
#print axioms mixed
end ObliqueWilson.Overlap
