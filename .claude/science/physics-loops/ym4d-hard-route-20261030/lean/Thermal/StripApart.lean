import Thermal.BulkReduction

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {A B : Finset (Site N)} {β : ℝ} {f g : Config N → ℝ}

/-- The two groups of direction 1 links never meet on a face. -/
def stripApart (A B : Finset (Site N)) :=
  ∀ (x : Site N) (j : Dir), j ≠ 1 →
    (x ∉ A ∧ step x j ∉ A) ∨ (x ∉ B ∧ step x j ∉ B)

theorem strip_face {E : Finset (Site N)} {x : Site N} {a b : Dir}
    (hab : a < b) (hx : x ∉ E) (ha : b = 1 → step x a ∉ E)
    (hb : a = 1 → step x b ∉ E) (U Y : Config N) :
    ribbonFace (refit E U Y) x ⟨(a,b),hab⟩ = ribbonFace U x ⟨(a,b),hab⟩ := by
  have he (y : Site N) (j : Dir) (h : j = 1 → y ∉ E) : refit E U Y (y,j) = U (y,j) := by
    simp [refit, show ¬ (j = 1 ∧ y ∈ E) from fun ⟨hj,hy⟩ => h hj hy]
  simp only [ribbonFace,transport,he x a (fun _ => hx),he x b (fun _ => hx),
    he (step x a) b ha,he (step x b) a hb]

theorem strip_action (h : stripApart A B) (U X Y : Config N) :
    action (refit B (refit A U X) Y) + action U =
      action (refit A U X) + action (refit B U Y) := by
  have hs : refit B (refit A U X) Y = refit A (refit B U Y) X := by
    funext e
    rcases h e.1 0 (by decide) with ha|hb
    · simp [refit,ha.1]
    simp [refit,hb.1]
  simp only [action_eq_geometric,← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun p _ => ?_
  change ribbonFace (refit B (refit A U X) Y) x p + ribbonFace U x p =
    ribbonFace (refit A U X) x p + ribbonFace (refit B U Y) x p
  obtain ⟨⟨a,b⟩,hab⟩ := p
  change a < b at hab
  let j := if a = 1 then b else a
  have hj : j ≠ 1 := by
    unfold j
    split
    · exact fun hb => hab.ne (‹a = 1›.trans hb.symm)
    exact ‹a ≠ 1›
  have he {E : Finset (Site N)} (hx : x ∉ E ∧ step x j ∉ E) (V Z : Config N) :=
    strip_face hab hx.1 (fun hb => by simpa [j,show a ≠ 1 from fun ha => hab.ne (ha.trans hb.symm)] using hx.2)
      (fun ha => by simpa [j,ha] using hx.2) V Z
  rcases h x j hj with ha|hb
  · rw [hs,he ha,he ha,add_comm]
  rw [he hb,he hb]

theorem strip_density (h : stripApart A B) (β : ℝ) (U X Y : Config N) :
    density β (refit B (refit A U X) Y) * density β U =
      density β (refit A U X) * density β (refit B U Y) := by
  simp only [density,← Real.exp_add,← mul_add,strip_action h]

theorem strip_union (A B : Finset (Site N)) (U X Y : Config N) :
    refit (A ∪ B) U (refit B X Y) = refit B (refit A U X) Y := by
  funext e
  by_cases h : e.2 = 1 <;> by_cases ha : e.1 ∈ A <;> by_cases hb : e.1 ∈ B <;>
    simp [refit,h,ha,hb]

#print axioms strip_face
#print axioms strip_action
#print axioms strip_density
#print axioms strip_union
end
end GapChain.Thermal
