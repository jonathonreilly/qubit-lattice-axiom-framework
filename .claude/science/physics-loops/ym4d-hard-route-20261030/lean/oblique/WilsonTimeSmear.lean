import WilsonTimeAnnulus

/-!
Moving the permutations into the test gives a single smooth
compactly supported test on a single component of the field.
-/
noncomputable section
open MeasureTheory Finset
open scoped ContDiff
namespace ObliqueWilson.Time.Angular

def turn (i : Fin 3) : X ≃ᵐ X :=
  MeasurableEquiv.arrowCongr' (perm i).symm (MeasurableEquiv.refl ℝ)

theorem keep (i : Fin 3) : MeasurePreserving (turn i) volume volume :=
  measurePreserving_arrowCongr' (fun _ => volume) (fun _ => volume)
    (perm i).symm (MeasurableEquiv.refl ℝ) (fun _ => MeasurePreserving.id _)

theorem same (i : Fin 3) (x : X) : S (turn i x) = S x :=
  Equiv.sum_comp (perm i) (fun j => x j^2)

theorem regular (e : Equiv.Perm (Fin 4)) :
    ContDiff ℝ ∞ (fun x : X => fun j => x (e j)) := by fun_prop

def homeo (i : Fin 3) : X ≃ₜ X :=
  ⟨(turn i).toEquiv,(regular (perm i)).continuous,(regular (perm i).symm).continuous⟩

variable (L : Window)
def piece (i : Fin 3) (x : X) := test L i ((turn i).symm x)
def smear (x : X) := ∑ i, piece L i x

theorem smooth_piece (i : Fin 3) : Test (piece L i) := by
  obtain ⟨a,b,h⟩ := admissible L i
  refine ⟨a.comp (regular (perm i).symm),b.comp_homeomorph (homeo i).symm,?_⟩
  intro x e
  have r := h ((turn i).symm x) e
  rwa [← same i,MeasurableEquiv.apply_symm_apply] at r

theorem smooth_smear : Test (smear L) := by
  refine ⟨ContDiff.sum fun i _ => (smooth_piece L i).1,?_,?_⟩
  · have v := ((smooth_piece L 0).2.1.add (smooth_piece L 1).2.1).add
      (smooth_piece L 2).2.1
    unfold smear
    simpa only [Fin.sum_univ_three,Pi.add_def] using v
  intro x hx
  obtain ⟨i,_,h⟩ := exists_ne_zero_of_sum_ne_zero hx
  exact (smooth_piece L i).2.2 x h

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

def field (k : ℕ) (x : X) := F (p.u (radius k x)) x 0

theorem identity (k : ℕ) (i : Fin 3) (x : X) :
    piece L i (turn i x) * field p k (turn i x) = sample p L k i x := by
  rw [piece,MeasurableEquiv.symm_apply_apply,field,sample,F,radius,same]
  rfl

def Defined (k : ℕ) := ∀ i, Integrable (fun x => piece L i x * field p k x)

theorem integrate {k : ℕ} (h : Defined L p k) :
    SummableAt p L k ∧ (∫ x, smear L x * field p k x) = value p L k := by
  constructor
  · intro i
    have e := (keep i).integrable_comp_of_integrable (h i)
    simpa only [Function.comp_def,identity] using e
  simp only [smear,sum_mul]
  rw [integral_finsetSum _ (fun i _ => h i)]
  refine sum_congr rfl fun i _ => ?_
  rw [← (keep i).integral_comp']
  simp_rw [identity]

#print axioms keep
#print axioms smooth_smear
#print axioms identity
#print axioms integrate
end ObliqueWilson.Time.Angular
