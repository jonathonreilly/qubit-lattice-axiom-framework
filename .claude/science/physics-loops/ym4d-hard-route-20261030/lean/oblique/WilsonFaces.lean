import WilsonExchange

/-!
The mixed second difference of the actual Wilson action vanishes for
two distinct nested cuts, even when the cuts are adjacent.
-/
noncomputable section
open YangMills.Wilson
namespace ObliqueWilson.Fold

variable {G : GaugeModel} {N : ℕ}

def SymmTrace (G : GaugeModel) :=
  ∀ g : G.Carrier, G.normalizedRealTrace g⁻¹ = G.normalizedRealTrace g

theorem su_symm (r : ℕ) (hr : 2 ≤ r) : SymmTrace (specialUnitary r hr) := by
  intro g
  change Matrix.specialUnitaryGroup (Fin r) ℂ at g
  change ((g : Matrix (Fin r) (Fin r) ℂ).conjTranspose.trace).re / (r:ℝ) =
    ((g : Matrix (Fin r) (Fin r) ℂ).trace).re / (r:ℝ)
  rw [Matrix.trace_conjTranspose]
  rfl

private theorem ordered (a b : Fin 4) (h : a < b) :
    min (axis a) (axis b) < max (axis a) (axis b) := by
  have t := axis.injective.ne h.ne
  rcases t.lt_or_gt with l|l
  · rwa [min_eq_left l.le,max_eq_right l.le]
  · rwa [min_eq_right l.le,max_eq_left l.le]

def reflectFace (p : Face N) : Face N :=
  ⟨(mirror p.val.1, min (axis p.val.2.1) (axis p.val.2.2),
    max (axis p.val.2.1) (axis p.val.2.2)), ordered _ _ p.property⟩

@[simp] theorem reflect_twice (p : Face N) : reflectFace (reflectFace p) = p := by
  obtain ⟨⟨x,a,b⟩,h⟩ := p
  change a < b at h
  apply Subtype.ext
  rcases le_total (axis a) (axis b) with ha|ha
  · simp [reflectFace,min_eq_left ha,max_eq_right ha,min_eq_left h.le,max_eq_right h.le]
  · simp [reflectFace,min_eq_right ha,max_eq_left ha,min_eq_right h.le,max_eq_left h.le]

theorem energy_turn (symm : SymmTrace G) (U : Field G N) (p : Face N) :
    energy G (turn U) p = energy G U (reflectFace p) := by
  obtain ⟨⟨x,a,b⟩,h⟩ := p
  rcases le_total (axis a) (axis b) with ha|ha
  · simp [energy,turn,reflectFace,min_eq_left ha,max_eq_right ha]
  · simp only [reflectFace,energy,turn,mirror_step,mirror_add,min_eq_right ha,max_eq_left ha]
    rw [← symm]
    simp only [mul_inv_rev,inv_inv,mul_assoc]

def block (U : Field G N) (p : Face N) := energy G U p + energy G (turn U) p

theorem action_block [NeZero N] (symm : SymmTrace G) (U : Field G N) :
    (∑ p : Face N, block U p) = action G U + action G U := by
  let e : Equiv.Perm (Face N) := ⟨reflectFace, reflectFace, reflect_twice, reflect_twice⟩
  unfold block
  simp_rw [energy_turn symm]
  rw [Finset.sum_add_distrib]
  exact congrArg (fun z => action G U + z) (Equiv.sum_comp e (energy G U))

variable (d : Depth N)

theorem flip_comm (i j : ℕ) (U : Field G N) :
    flip d i (flip d j U) = flip d j (flip d i U) := by
  funext x a
  by_cases h : d.r x ≤ i <;> by_cases k : d.r x ≤ j <;>
    simp [flip,turn,d.stable,h,k]

def uniform (i : ℕ) (p : Face N) : Prop :=
  let (x,a,b) := p.val
  (d.r x ≤ i ∧ d.r (x+Pi.single a 1) ≤ i ∧ d.r (x+Pi.single b 1) ≤ i) ∨
  (i < d.r x ∧ i < d.r (x+Pi.single a 1) ∧ i < d.r (x+Pi.single b 1))

theorem uniform_or {i j : ℕ} (h : i ≠ j) (p : Face N) :
    uniform d i p ∨ uniform d j p := by
  obtain ⟨⟨x,a,b⟩,hab⟩ := p
  have ha := d.near x a
  have hb := d.near x b
  have ab := d.face x a b
  have ba := d.face x b a
  dsimp only [uniform]
  omega

theorem block_uniform (i : ℕ) (p : Face N) (h : uniform d i p) (U : Field G N) :
    block (flip d i U) p = block U p := by
  obtain ⟨⟨x,a,b⟩,hab⟩ := p
  rcases h with ⟨hx,ha,hb⟩|⟨hx,ha,hb⟩
  · simp only [block,energy,turn,flip,d.stable,mirror_mirror,twice,hx,ha,hb,↓reduceIte]
    exact add_comm _ _
  · simp only [block,energy,turn,flip,d.stable,not_le.mpr hx,not_le.mpr ha,not_le.mpr hb,↓reduceIte]

theorem flat [NeZero N] (symm : SymmTrace G) {i j : ℕ} (h : i ≠ j) (U : Field G N) :
    action G (flip d i (flip d j U)) + action G U =
      action G (flip d i U) + action G (flip d j U) := by
  have loc (p : Face N) : block (flip d i (flip d j U)) p + block U p =
      block (flip d i U) p + block (flip d j U) p := by
    rcases uniform_or d h p with hi|hj
    · rw [block_uniform d _ _ hi,block_uniform d _ _ hi,add_comm]
    · rw [flip_comm,block_uniform d _ _ hj,block_uniform d _ _ hj]
  have tot := Finset.sum_congr (show (Finset.univ : Finset (Face N)) = Finset.univ from rfl) (fun p _ => loc p)
  simp only [Finset.sum_add_distrib,action_block symm] at tot
  linarith

#print axioms su_symm
#print axioms flat
end ObliqueWilson.Fold
