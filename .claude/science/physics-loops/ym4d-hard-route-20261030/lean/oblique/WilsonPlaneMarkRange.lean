import WilsonPlanePatchCylinder

/-! The corner-averaged transverse mark uses only a fixed
spatial neighborhood. Its actual lags can be much larger. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.LocalTrial
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response Cylinder
attribute [local instance] Response.countable Response.prob Cylinder.suCompact

variable {N : ℕ}

theorem back_one {d : ℕ} {x : Site N} (b : withinRange d x) (i : Fin 4) :
    withinRange (d+1) (x-Pi.single i 1) :=
  beside b (mem_biUnion.mpr ⟨_,Local.step_src x i,mem_insert_self _ _⟩)

theorem mark_frozen (a : ℕ) (U : Field G N) :
    mark G (Time.point a) (freeze 3 U) = mark G (Time.point a) U := by
  let x : Site N := Time.point a
  have f (y : Site N) (v : withinRange 2 y) (i j : Fin 4) (h : i < j) :
      YangMills.Wilson.energy G (freeze 3 U) ⟨(y,i,j),h⟩ =
      YangMills.Wilson.energy G U ⟨(y,i,j),h⟩ := by
    have t (k : Fin 4) : withinRange 3 (y+Pi.single k 1) :=
      beside v (mem_biUnion.mpr ⟨y,mem_insert_self _ _,
        mem_insert_of_mem (mem_image_of_mem _ (mem_univ k))⟩)
    simp only [YangMills.Wilson.energy,freeze,if_pos (t i),if_pos (t j),
      if_pos (enlarge_range v (by decide : 2 ≤ 3))]
  have c (i j : Fin 4) (h : i < j) : atCorner G x i j h (freeze 3 U) = atCorner G x i j h U := by
    rw [atCorner,atCorner,f _ (at_center a 2),f _ (back_one (at_center a 1) i),
      f _ (back_one (at_center a 1) j),f _ (back_one (back_one (at_center a 0) i) j)]
  change mark G x _ = mark G x _
  simp only [mark,sides,↓reduceIte,c]

variable [NeZero N] {t a b : ℕ}

theorem confined_mark (p : 3 ≤ a) (u : a ≤ t) (v : 3 ≤ b) (z : b ≤ t) (fit : t+6 < N) :
    ∃ S : Finset (Link N), inRange (t+6) S ∧ confined 3 S ∧ twiceSource.uses S
      (contrastAt (Time.point (5+a)) (Time.point (5+b)) (N:=N)) := by
  classical
  have h : twiceSource.uses (stripLinks N (t+6))
      (contrastAt (Time.point (5+a)) (Time.point (5+b))) :=
    Reader.uses.post (⟨fun y => y.1-y.2,by fun_prop⟩ : C(ℝ × ℝ,ℝ))
      ((read_source p u fit).pair (read_source v z fit))
  have k := freeze_reader 3 h
  simp only [contrastAt,ContinuousMap.coe_mk,mark_frozen] at k
  refine ⟨_,?_,?_,k⟩
  · exact fun _ e => (mem_filter.mp (mem_filter.mp e).1).2
  exact fun _ e => (mem_filter.mp e).2

#print axioms mark_frozen
#print axioms confined_mark
end ObliqueWilson.Time.LocalTrial
