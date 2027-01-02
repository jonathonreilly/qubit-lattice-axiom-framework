import Std

namespace S2520

-- Relations describe the edges left after deleting the next quotient edge.
-- Use both orientations for an undirected graph. Loops are harmless.
inductive Walk {V : Type} (r : V → V → Prop) : V → V → Prop
  | nil (x : V) : Walk r x x
  | cons {x y z : V} : r x y → Walk r y z → Walk r x z

variable {V W : Type} {r : V → V → Prop} {s : W → W → Prop}

theorem splice {x y z : V} (p : Walk r x y) (q : Walk r y z) : Walk r x z := by
  induction p with
  | nil => exact q
  | cons edge _ ih => exact .cons edge (ih q)
#print axioms splice

variable (π : V → W)

theorem projectWalk
    (down : ∀ x y, r x y → π x = π y ∨ s (π x) (π y))
    {x y : V} (p : Walk r x y) : Walk s (π x) (π y) := by
  induction p with
  | nil => exact .nil _
  | cons edge _ ih =>
    cases down _ _ edge with
    | inl same => rw [same]; exact ih
    | inr edge' => exact .cons edge' ih
#print axioms projectWalk

theorem liftWalk
    (fiber : ∀ x y, π x = π y → Walk r x y)
    (up : ∀ a b, s a b → ∃ x y, π x = a ∧ π y = b ∧ r x y)
    {a b : W} (p : Walk s a b) :
    ∀ x y, π x = a → π y = b → Walk r x y := by
  induction p with
  | nil =>
    intro x y hx hy
    exact fiber x y (hx.trans hy.symm)
  | cons edge _ ih =>
    intro x y hx hy
    obtain ⟨u, v, hu, hv, huv⟩ := up _ _ edge
    exact splice (fiber x u (hx.trans hu.symm)) (.cons huv (ih v y hv hy))
#print axioms liftWalk

theorem sameComponents
    (fiber : ∀ x y, π x = π y → Walk r x y)
    (down : ∀ x y, r x y → π x = π y ∨ s (π x) (π y))
    (up : ∀ a b, s a b → ∃ x y, π x = a ∧ π y = b ∧ r x y)
    (x y : V) : Walk r x y ↔ Walk s (π x) (π y) :=
  ⟨projectWalk π down, fun p => liftWalk π fiber up p x y rfl rfl⟩
#print axioms sameComponents

-- Dimension sums at a last edge, for any common saving h.
theorem improvedPowers (i j d u v h : Int) (hd : u + v = d) :
    -i-j+(d+i+j-h)=d-h ∧
    -i-j+(u+i-h)+(v+j-h)=d-2*h ∧
    4-i-j+(u+i-4)+(v+j-h)=d-h := by omega
#print axioms improvedPowers

end S2520
