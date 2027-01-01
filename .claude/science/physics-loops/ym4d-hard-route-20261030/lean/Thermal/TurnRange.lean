import Thermal.TurnPeak

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

variable {β : ℝ} {hv : R.Valid} {p : ℕ}

def endSpread (H : ℝ) (k : PairFn (Slice R)) :=
  ∀ x y v, Real.log (k (x,y)) ≤ H + Real.log (k (x,v))

theorem tree_range (hb : 0 ≤ β) (t : ℕ) (hm : ∀ i, 2^p < spatialSides R i)
    (x : Slice R) {v : Slice R} (h : treeUnit hv v) (s : Finset (Fin 3)) :
    let k := hideAll (localOrder hv) (cylinder β R t)
    ∀ y, treeUnit hv y → (∀ i, i ∉ s → y (highSite hv,i) = v (highSite hv,i)) →
    Real.log (k (x,y)) ≤ s.card * (3*(12*β/2^p)) + Real.log (k (x,v)) := by
  intro k
  induction s using Finset.induction_on with
  | empty =>
    intro y hy he
    have hh : k (x,y) = k (x,v) := top_compare _ _ hy h (fun i => he i (by simp))
    simp [hh]
  | @insert i s hi ih =>
    intro y hy he
    let e := (highSite hv,i)
    let b := (y e)⁻¹ * v e
    let z := y * rotateLink e b
    have hz := tree_change hy i b
    have ht := ih z hz (by
      intro j hj
      by_cases hji : j = i
      · subst j; simp [z,rotateLink,b,e]
      simp [z,rotateLink,e,hji,he j (by simp [hji,hj])])
    have hw := top_peak hb t (hm i) hy x 1 b
    have hu : rotateLink e 1 = 1 := by funext j; simp [rotateLink]
    change Real.log (k (x,y * rotateLink e 1)) ≤ 3*(12*β/2^p) + Real.log (k (x,z)) at hw
    rw [hu,mul_one] at hw
    rw [Finset.card_insert_of_notMem hi,Nat.cast_add,Nat.cast_one]
    linarith only [ht,hw]

theorem winding_spread (hb : 0 ≤ β) (hv : R.Valid) (t : ℕ)
    (hm : ∀ i, 2^p < spatialSides R i) :
    endSpread (108*β/2^p) (hideAll (localOrder hv) (cylinder β R t)) := by
  intro x y v
  obtain ⟨a,ha⟩ := forest_gauge (face_down hv) y
  obtain ⟨b,hb'⟩ := forest_gauge (face_down hv) v
  have hh := tree_range hb t hm x (hv := hv) (v := gaugeAction R (v,b)) hb'
    Finset.univ (gaugeAction R (y,a)) ha (by simp)
  have ht := hide_endGauge (cylinder_endGauge β R t) (localOrder hv)
  rw [ht,ht,Finset.card_univ,Fintype.card_fin] at hh
  norm_num at hh
  rwa [show 3 * (3 * (12 * β / 2^p)) = 108 * β / 2^p by ring] at hh

#print axioms tree_range
#print axioms winding_spread
end
end GapChain.Thermal
