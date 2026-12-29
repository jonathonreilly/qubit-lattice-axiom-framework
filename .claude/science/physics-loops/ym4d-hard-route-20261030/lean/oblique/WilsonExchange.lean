import WilsonMarks

/-!
Axis exchange at a set of link origins. The field has periodic
boundary conditions throughout. We assume only invariance of the
real character under inversion for the geometric identities.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Fold

variable {G : GaugeModel} {N : ℕ}

def axis : Equiv.Perm (Fin 4) := Equiv.swap 0 1
def mirror (x : Site N) : Site N := fun a => x (axis a)

@[simp] theorem twice (a : Fin 4) : axis (axis a) = a := Equiv.swap_apply_self _ _ _
@[simp] theorem mirror_mirror (x : Site N) : mirror (mirror x) = x := by
  ext a
  simp only [mirror, twice]

@[simp] theorem mirror_add (x y : Site N) : mirror (x+y) = mirror x + mirror y := rfl
@[simp] theorem mirror_sub (x y : Site N) : mirror (x-y) = mirror x - mirror y := rfl
@[simp] theorem mirror_zero : mirror (0 : Site N) = 0 := rfl
@[simp] theorem mirror_step (a : Fin 4) :
    mirror (Pi.single a 1 : Site N) = Pi.single (axis a) 1 := by
  funext b
  have eq : axis b = a ↔ b = axis a := by rw [← axis.injective.eq_iff (a := b) (b := axis a),twice]
  simp [mirror,Pi.single_apply,eq]

structure Depth (N : ℕ) where
  r : Site N → ℕ
  stable : ∀ x, r (mirror x) = r x
  origin : r 0 = 0
  near : ∀ (x : Site N) (a : Fin 4), r (x + Pi.single a 1) ≤ r x + 1 ∧ r x ≤ r (x + Pi.single a 1) + 1
  face : ∀ (x : Site N) (a b : Fin 4), r (x + Pi.single a 1) ≤ r (x + Pi.single b 1) + 1

variable (d : Depth N) (i : ℕ)

def turn (U : Field G N) : Field G N := fun x a => U (mirror x) (axis a)
def flip (U : Field G N) : Field G N :=
  fun x => if d.r x ≤ i then turn U x else U x

@[simp] theorem turn_turn (U : Field G N) : turn (turn U) = U := by
  funext x a
  simp [turn]

@[simp] theorem flip_flip (U : Field G N) : flip d i (flip d i U) = U := by
  funext x a
  by_cases h : d.r x ≤ i <;> simp [flip, turn, d.stable, h]

theorem flip_cont : Continuous (flip (G := G) d i) := by
  apply continuous_pi
  intro x
  apply continuous_pi
  intro a
  by_cases h : d.r x ≤ i <;> simp only [flip,h,↓reduceIte,turn] <;> fun_prop

def base (G : GaugeModel) (N : ℕ) [NeZero N] : Measure (Field G N) :=
  Measure.pi fun _ : Site N => Measure.pi fun _ : Fin 4 => haar G

instance base_prob (G : GaugeModel) (N : ℕ) [NeZero N] :
    IsProbabilityMeasure (base G N) := by
  have : IsProbabilityMeasure (haar G) := ⟨Measure.haarMeasure_self⟩
  unfold base
  infer_instance

private def onSites : Equiv.Perm (Site N) :=
  let f := fun x => if d.r x ≤ i then mirror x else x
  have inv : Function.Involutive f := by
    intro x
    by_cases h : d.r x ≤ i <;> simp [f,h,d.stable]
  ⟨f,f,inv,inv⟩

private def onDirs (x : Site N) : Equiv.Perm (Fin 4) :=
  if d.r x ≤ i then axis else Equiv.refl _

variable [NeZero N]

theorem flip_pres : MeasurePreserving (flip (G := G) d i) (base G N) (base G N) := by
  have : IsProbabilityMeasure (haar G) := ⟨Measure.haarMeasure_self⟩
  let ν := Measure.pi fun _ : Fin 4 => haar G
  let f := fun (x : Site N) (v : Fin 4 → G.Carrier) (a : Fin 4) => v (onDirs d i x a)
  have hp (x : Site N) : MeasurePreserving (f x) ν ν := by
    exact measurePreserving_arrowCongr' (fun _ => haar G) (fun _ => haar G)
      (onDirs d i x).symm (MeasurableEquiv.refl _) (fun _ => MeasurePreserving.id _)
  have : IsProbabilityMeasure ν := by unfold ν; infer_instance
  have hs : MeasurePreserving (fun U : Field G N => fun x => U (onSites d i x))
      (base G N) (base G N) :=
    measurePreserving_arrowCongr' (fun _ => ν) (fun _ => ν)
      (onSites d i).symm (MeasurableEquiv.refl _) (fun _ => MeasurePreserving.id _)
  have he : flip (G := G) d i =
      (fun (v : Field G N) x => f x (v x)) ∘ (fun U x => U (onSites d i x)) := by
    funext U x a
    by_cases h : d.r x ≤ i <;> simp [flip,f,onSites,onDirs,turn,h]
  rw [he]
  exact (measurePreserving_pi (fun _ => ν) (fun _ => ν) hp).comp hs

#print axioms flip_pres
end ObliqueWilson.Fold
