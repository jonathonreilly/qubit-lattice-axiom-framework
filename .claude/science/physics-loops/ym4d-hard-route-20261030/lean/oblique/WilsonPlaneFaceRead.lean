import WilsonPlaneDebit

/-! A single fixed expression reads each weighted difference,
including the zero used for padding. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

variable {N : ℕ} {S : Finset (Link N)}

local instance invSU : ContinuousInv SU := inferInstanceAs (ContinuousInv G.Carrier)

def evalFour : C((SU × SU) × (SU × SU),ℝ) :=
  ⟨fun z => 1 - τ (z.1.1 * z.1.2 * (z.2.1)⁻¹ * (z.2.2)⁻¹),
    continuous_const.sub ((show Continuous τ from ct).comp (by fun_prop))⟩

def plaquette : Reader ℝ :=
  ((single.pair single).pair (single.pair single)).post evalFour

def evalDiff : C(Set.Icc (0:ℝ) 1 × (ℝ × ℝ),ℝ) :=
  ⟨fun z => z.1.val * (z.2.1 - z.2.2),by fun_prop⟩

def diff : Reader ℝ :=
  ((parameter (Set.Icc (0:ℝ) 1)).pair (plaquette.pair plaquette.turn)).post evalDiff

theorem see (p : Face N) (a :
    let (y,c,d) := p.val
    (y,c) ∈ S ∧ (y+Pi.single c 1,d) ∈ S ∧ (y+Pi.single d 1,c) ∈ S ∧ (y,d) ∈ S) :
    plaquette.uses S (fun U => YangMills.Wilson.energy G U p) := by
  obtain ⟨⟨y,c,d⟩,_⟩ := p
  have k := Reader.uses.post evalFour (((slot a.1).pair (slot a.2.1)).pair
    ((slot a.2.2.1).pair (slot a.2.2.2)))
  refine Eq.mp (congrArg (fun v => plaquette.uses S v) ?_) k
  funext U
  rfl

theorem zero_diff (S : Finset (Link N)) : diff.uses S (fun _ => 0) := by
  have a : single.uses S (fun _ => 1) := ⟨(),fun _ _ => 1,fun _ => Or.inl ⟨1,fun _ => rfl⟩,fun _ => rfl⟩
  let z : Set.Icc (0:ℝ) 1 := ⟨0,le_rfl,zero_le_one⟩
  let f := fun _ : Field G N => evalFour ((1,1),(1,1))
  have p : plaquette.uses S f := Reader.uses.post evalFour ((a.pair a).pair (a.pair a))
  have b := p.turn 1 0
  have c : (fun _ : Field G N => (0:ℝ)) = fun U => z.val * (f U - f (changeLinks 1 0 U)) := by
    ext U
    exact (zero_mul _).symm
  rw [c]
  exact Reader.uses.post evalDiff ((preset S z).pair (p.pair b))

variable [NeZero N]
open Split

theorem see_effect (L : Slab N) (x : Site N) (i : Fin 4) (r : SU) (p : Face N)
    (a : plaquette.uses S (fun U => YangMills.Wilson.energy G U p)) :
    diff.uses S (effect L x (i:=i) r p) := by
  let z : Set.Icc (0:ℝ) 1 := ⟨fraction L.depth true p,by
    unfold fraction
    split_ifs <;> norm_num⟩
  exact Reader.uses.post evalDiff ((preset S z).pair (a.pair (a.turn (Temporal.leg i r) x)))

#print axioms see
#print axioms zero_diff
#print axioms see_effect
end ObliqueWilson.Time.Cylinder
