import WilsonExchange

/-!
A periodic height and the exact support of the corner averages.
All four forward links based at a site have that site's depth.
-/
noncomputable section
open YangMills.Wilson
namespace ObliqueWilson.Fold

variable {N : ℕ} {G : GaugeModel}

def radius (h : ZMod N) := min h.val (N - h.val)

theorem radius_step [NeZero N] (h : ZMod N) :
    radius (h+1) ≤ radius h + 1 ∧ radius h ≤ radius (h+1) + 1 := by
  unfold radius
  rw [show h+1 = ((h.val + 1 : ℕ) : ZMod N) by simp,ZMod.val_natCast]
  have v := h.val_lt
  by_cases e : h.val + 1 < N
  · rw [Nat.mod_eq_of_lt e]
    omega
  · have he : h.val + 1 = N := by omega
    rw [he,Nat.mod_self]
    omega

def height (x : Site N) := x 0 + x 1

private theorem height_move (x : Site N) (a : Fin 4) :
    height (x + Pi.single a 1) = height x ∨
    height (x + Pi.single a 1) = height x + 1 := by
  fin_cases a <;> simp [height, add_assoc, add_comm, add_left_comm]

def diagonal (N : ℕ) [NeZero N] : Depth N where
  r x := radius (height x)
  stable x := by
    change radius (x 1 + x 0) = radius (x 0 + x 1)
    rw [add_comm]
  origin := by simp [radius,height]
  near x a := by
    rcases height_move x a with h|h <;> rw [h]
    · omega
    · exact radius_step _
  face x a b := by
    have h := radius_step (height x)
    rcases height_move x a with ha|ha <;> rcases height_move x b with hb|hb <;>
      rw [ha,hb] <;> omega

variable (d : Depth N)

private theorem local_corner {x : Site N} (a b : Fin 4) (h : a < b)
    {U V : Field G N}
    (agree : ∀ y, d.r x ≤ d.r y + 2 → d.r y ≤ d.r x + 2 → U y = V y) :
    atCorner G x a b h U = atCorner G x a b h V := by
  have step (z : Site N) (j : Fin 4) :
      d.r z ≤ d.r (z - Pi.single j 1) + 1 ∧ d.r (z - Pi.single j 1) ≤ d.r z + 1 := by
    have t := d.near (z - Pi.single j 1) j
    rw [show z - Pi.single j 1 + Pi.single j 1 = z by abel] at t
    exact t
  have h₁ := d.near x a
  have h₂ := d.near x b
  have h₃ := step x a
  have h₄ := step x b
  have h₅ := step (x - Pi.single a 1) b
  have h₆ := d.near (x - Pi.single a 1) b
  have h₇ := d.near (x - Pi.single b 1) a
  have reduce : x - Pi.single a 1 - Pi.single b 1 + Pi.single a 1 = x - Pi.single b 1 := by
    abel
  unfold atCorner
  simp only [energy,reduce,sub_add_cancel]
  rw [agree x (by omega) (by omega),
    agree (x + Pi.single a 1) (by omega) (by omega),
    agree (x + Pi.single b 1) (by omega) (by omega),
    agree (x - Pi.single a 1) (by omega) (by omega),
    agree (x - Pi.single b 1) (by omega) (by omega),
    agree (x - Pi.single a 1 - Pi.single b 1) (by omega) (by omega),
    agree (x - Pi.single a 1 + Pi.single b 1) (by omega) (by omega),
    agree (x - Pi.single b 1 + Pi.single a 1) (by omega) (by omega)]

theorem local_mark {x : Site N} {U V : Field G N}
    (agree : ∀ y, d.r x ≤ d.r y + 2 → d.r y ≤ d.r x + 2 → U y = V y) :
    mark G x U = mark G x V := by
  simp only [mark,sides,Bool.false_eq_true,↓reduceIte]
  rw [local_corner d _ _ _ agree, local_corner d _ _ _ agree,
      local_corner d _ _ _ agree, local_corner d _ _ _ agree]

private theorem turn_corner (U : Field G N) (a b : Fin 4)
    (h : a < b) (h' : axis a < axis b) :
    atCorner G 0 a b h (turn U) = atCorner G 0 (axis a) (axis b) h' U := by
  simp only [atCorner,energy,turn,mirror_add,mirror_sub,mirror_zero,mirror_step]

theorem turn_mark (U : Field G N) : mark G 0 (turn U) = -mark G 0 U := by
  simp only [mark,sides,Bool.false_eq_true,↓reduceIte]
  rw [turn_corner U 0 2 _ (by decide),turn_corner U 0 3 _ (by decide),
    turn_corner U 1 2 _ (by decide),turn_corner U 1 3 _ (by decide), neg_sub]
  rfl

theorem inner {i : ℕ} (h : 2 ≤ i) (U : Field G N) :
    mark G 0 (flip d i U) = -mark G 0 U := by
  rw [← turn_mark]
  apply local_mark d
  intro y _ hy
  rw [d.origin, zero_add] at hy
  exact if_pos (hy.trans h)

theorem outer {i : ℕ} {x : Site N} (h : i + 2 < d.r x) (U : Field G N) :
    mark G x (flip d i U) = mark G x U := by
  apply local_mark d
  intro y hy _
  exact if_neg (show ¬ d.r y ≤ i by omega)

#print axioms diagonal
#print axioms inner
#print axioms outer
end ObliqueWilson.Fold
