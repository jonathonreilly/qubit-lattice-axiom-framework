import WilsonChain

/-!
Cubic layers on the straight torus. At distance n use a layer of
radius n in physical units. Only one coordinate of the offset has
to separate the two open boxes.
-/
noncomputable section
open YangMills.Wilson Finset
namespace ObliqueWilson.Fold

variable {N : ℕ} [NeZero N]

theorem radius_sub (x y : ZMod N) : radius (x-y) ≤ radius x + radius y := by
  have a := x.val_lt
  have b := y.val_lt
  have c := (x-y).val_lt
  have e : (x-y).val + y.val = x.val ∨ (x-y).val + y.val = x.val + N := by
    rcases lt_or_ge ((x-y).val + y.val) N with h|h
    · left
      simpa only [sub_add_cancel] using (ZMod.val_add_of_lt (a := x-y) (b := y) h).symm
    · right
      simpa only [sub_add_cancel] using ZMod.val_add_val_of_le (a := x-y) (b := y) h
  unfold radius
  omega

def extent (x : Site N) := univ.sup fun a => radius (x a)

omit [NeZero N] in
theorem component (x : Site N) (a : Fin 4) : radius (x a) ≤ extent x :=
  le_sup (f := fun i => radius (x i)) (mem_univ a)

theorem extend (x : Site N) (y z : Site N)
    (hy : ∀ i, y i = x i ∨ y i = x i + 1)
    (hz : ∀ i, z i = x i ∨ z i = x i + 1) : extent y ≤ extent z + 1 := by
  apply Finset.sup_le_iff.mpr
  intro a _
  have b := component z a
  have t := radius_step (x a)
  rcases hy a with p|p <;> rcases hz a with q|q <;> rw [p] <;> rw [q] at b <;> omega

omit [NeZero N] in
private theorem forward (x : Site N) (a i : Fin 4) :
    (x + Pi.single a 1 : Site N) i = x i ∨ (x + Pi.single a 1 : Site N) i = x i + 1 := by
  by_cases e : i = a <;> simp [e]

def box (N : ℕ) [NeZero N] : Depth N where
  r := extent
  stable x := by
    apply le_antisymm
    · exact Finset.sup_le_iff.mpr fun a _ => component x (axis a)
    · apply Finset.sup_le_iff.mpr
      intro a _
      simpa only [mirror,twice] using component (mirror x) (axis a)
  origin := by simp [extent,radius]
  near x a := ⟨extend x _ _ (forward x a) (fun _ => Or.inl rfl),
    extend x _ _ (fun _ => Or.inl rfl) (forward x a)⟩
  face x a b := extend x _ _ (forward x a) (forward x b)

def index (k : ℕ) : ℕ := 2^(k+7)
variable (c : Cutoff)

def shell (k : ℕ) := c.L^c.K * index k

theorem start : 2 < shell c 0 := by
  have a : 0 < c.L^c.K := pow_pos (NeZero.pos _) _
  unfold shell index
  norm_num
  omega

theorem growing : StrictMono (shell c) := by
  apply strictMono_nat_of_lt_succ
  intro k
  apply Nat.mul_lt_mul_of_pos_left _ (pow_pos (NeZero.pos c.L) c.K)
  change 2^(k+7) < 2^(k+7+1)
  rw [pow_succ 2 (k+7)]
  have : 0 < (2:ℕ)^(k+7) := by positivity
  omega

def room (k : ℕ) := 5 * index k + 5 ≤ c.L^c.m

theorem separate (k : ℕ) (ok : room c k) :
    2 * shell c k ≤ radius (site c 1 (index k) 0) := by
  let v := c.L^c.K * (5 * index k + 5)
  have t : 2 * v ≤ periodN c := by
    unfold periodN siteCount
    rw [pow_add, Nat.mul_comm (c.L^c.m)]
    exact Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ ok)
  have e : site c 1 (index k) 0 = (v : ZMod (periodN c)) := by
    unfold site v
    simp only [Matrix.cons_val_zero]
    push_cast
    ring
  have b := NeZero.pos (periodN c)
  rw [e,radius,ZMod.val_natCast,Nat.mod_eq_of_lt (show v < periodN c by omega),
    min_eq_left (show v ≤ periodN c - v by omega)]
  unfold shell v
  rw [← Nat.mul_assoc, Nat.mul_comm 2, Nat.mul_assoc]
  exact Nat.mul_le_mul_left _ (by omega)

def envelope (G : GaugeModel) (k : ℕ) :=
  bound (box (periodN c)) c.beta (shell c) G k

theorem box_pair {G : GaugeModel} [SecondCountableTopology G.Carrier]
    (ct : Continuous G.normalizedRealTrace) (symm : SymmTrace G) (k : ℕ) (ok : room c k) :
    |pair G c.beta (site c 1 (index k))| ≤ envelope c G k := by
  let y := site c 1 (index k)
  have sep : 2 * shell c k ≤ radius (y 0) := separate c k ok
  apply bound_pair _ _ ct symm _ (start c) (growing c)
  · have a := (start c).trans_le ((growing c).monotone (Nat.zero_le k))
    exact (show shell c k + 2 ≤ radius (y 0) by omega).trans (component y 0)
  · intro x hx
    have l : radius (x 0) ≤ shell c k := (component x 0).trans hx.le
    have b := radius_sub (x 0) ((-y+x) 0)
    rw [show x 0 - (-y+x) 0 = y 0 by simp only [Pi.add_apply,Pi.neg_apply]; abel] at b
    exact (show shell c k ≤ radius ((-y+x) 0) by omega).trans (component _ _)

#print axioms box
#print axioms separate
#print axioms box_pair
end ObliqueWilson.Fold
