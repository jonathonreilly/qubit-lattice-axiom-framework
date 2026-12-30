import Signs

namespace GapChain.ShortSteps
open Wilson MeasureTheory
noncomputable section

abbrev Plaquette (n : Sides) := Site n × Plane
abbrev Colour := Plane × Fin 2
variable {n : Sides}

def colour (p : Plaquette n) : Colour :=
  (p.2, ⟨(p.1 p.2.val.2).val % 2, Nat.mod_lt _ (by decide)⟩)

def tr (p : Plaquette n) (U : Config n) : ℝ :=
  halfTrace (transport U p.1 p.2.val.1 p.2.val.2)

theorem continuous_tr (p : Plaquette n) : Continuous (tr p) :=
  continuous_faceTrace (n := n) (p.1,⟨p.2.val, p.2.property.ne⟩)

theorem tr_bounds (p : Plaquette n) (U : Config n) : -1 ≤ tr p U ∧ tr p U ≤ 1 := by
  unfold tr
  have h := halfTrace_le_one (centerMinus * transport U p.1 p.2.val.1 p.2.val.2)
  rw [halfTrace_centerMinus] at h
  exact ⟨by linarith, halfTrace_le_one _⟩

theorem parity (x : Site n) (j : Dir) (he : 2 ∣ n j) (hn : 2 ≤ n j) :
    ((Wilson.step x j) j).val % 2 ≠ (x j).val % 2 := by
  let : NeZero (n j) := ⟨by omega⟩
  rw [show Wilson.step x j j = x j + 1 by simp [Wilson.step, finRotate_apply], Fin.val_add]
  rw [Nat.mod_mod_of_dvd _ he]
  have : (1 : Fin (n j)).val = 1 := Nat.mod_eq_of_lt hn
  rw [this]
  omega

/-- Within one plane use the upper coordinate for the parity. The
time period can be odd because this coordinate is always spatial. -/
theorem flip_colour (hn : ∀ j : Dir, 0 < j → 2 ∣ n j ∧ 2 ≤ n j)
    (p : Plaquette n) : ∃ g : Config n, ∀ q : Plaquette n,
    colour p = colour q → ∀ U, tr q (g*U) = if p = q then -tr q U else tr q U := by
  classical
  rcases p with ⟨x,r⟩
  let i := r.val.1
  let j := r.val.2
  have hij : j ≠ i := r.property.ne'
  have hj : 0 < j := lt_of_le_of_lt (Fin.zero_le _) r.property
  let g : Config n := fun l => if l = (x,i) then centerMinus else 1
  refine ⟨g, ?_⟩
  rintro ⟨y,s⟩ he U
  have hrs : r = s := congrArg Prod.fst he
  subst s
  have hxy : (x j).val % 2 = (y j).val % 2 :=
    congrArg Fin.val (congrArg Prod.snd he)
  have hm : Wilson.step y j ≠ x := by
    intro h
    apply parity y j (hn j hj).1 (hn j hj).2
    rwa [h]
  change halfTrace (transport (g*U) y i j) =
    if (x,r) = (y,r) then -halfTrace (transport U y i j) else halfTrace (transport U y i j)
  by_cases heq : x = y
  · subst y
    simp [transport, g, Pi.mul_apply, Prod.ext_iff, hij, hm, mul_assoc, halfTrace_centerMinus]
  · simp [transport, g, Pi.mul_apply, Prod.ext_iff, hij, hm, heq, Ne.symm heq]

def stripe (n : Sides) (c : Colour) := Finset.univ.filter (fun p : Plaquette n => colour p = c)

theorem stripe_bound (hn : ∀ j : Dir, 0 < j → 2 ∣ n j ∧ 2 ≤ n j) (b : ℝ) (c : Colour) :
    (∫ U, Real.exp (score b tr (stripe n c) U) ∂haar n) ≤ 1 := by
  apply sign_moment b continuous_tr tr_bounds
  intro i hi
  obtain ⟨g,hg⟩ := flip_colour hn i
  exact ⟨g,fun j hj => hg j (((Finset.mem_filter.mp hi).2).trans (Finset.mem_filter.mp hj).2.symm)⟩

#print axioms continuous_tr
#print axioms tr_bounds
#print axioms parity
#print axioms flip_colour
#print axioms stripe_bound
end
end GapChain.ShortSteps
