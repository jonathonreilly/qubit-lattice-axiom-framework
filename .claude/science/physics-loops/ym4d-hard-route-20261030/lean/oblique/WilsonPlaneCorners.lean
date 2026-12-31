import WilsonPlaneMatch

/-! Read the four corner average at a site of a fixed strip.
The two spatial axes precede the time direction in the index order. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

variable {N : ℕ} [NeZero N] {t : ℕ}

def stripLinks (N : ℕ) [NeZero N] (t : ℕ) :=
  univ.filter (fun x : Link N => 5 ≤ (x.1 2).val ∧ (x.1 2).val ≤ t)

theorem at_link (x : Site N) (i : Fin 4) (p : 5 ≤ (x 2).val) (q : (x 2).val ≤ t) :
    (x,i) ∈ stripLinks N t := mem_filter.mpr ⟨mem_univ _,p,q⟩

theorem at_face (x : Site N) (a b : Fin 4) (h : a < b) (fit : t < N)
    (p : 5 ≤ (x 2).val) (q : (x 2).val < t) :
    plaquette.uses (stripLinks N t)
      (fun U => YangMills.Wilson.energy G U ⟨(x,a,b),h⟩) := by
  have k (i j : Fin 4) : (x+Pi.single i 1,j) ∈ stripLinks N t := by
    have z := step_time x (by omega) i
    exact at_link _ _ (by omega) (by omega)
  exact see _ ⟨at_link x a p q.le,k a b,k b a,at_link x b p q.le⟩

def averageFour : C((ℝ × ℝ) × (ℝ × ℝ),ℝ) :=
  ⟨fun z => (z.1.1 + z.1.2 + z.2.1 + z.2.2) / 4,by fun_prop⟩

def corn := ((plaquette.pair plaquette).pair (plaquette.pair plaquette)).post averageFour

theorem corner_read (x : Site N) (a b : Fin 4) (h : a < b) (n : 2 ≠ a) (fit : t < N)
    (p : 6 ≤ (x 2).val) (q : (x 2).val < t) :
    corn.uses (stripLinks N t) (atCorner G x a b h) := by
  have u : ((x - Pi.single a 1 : Site N) 2).val = (x 2).val := by simp [n]
  have v (y : Site N) (e : (y 2).val = (x 2).val) :
      5 ≤ ((y-Pi.single b 1 : Site N) 2).val ∧ ((y-Pi.single b 1 : Site N) 2).val < t := by
    by_cases j : 2=b
    · subst b
      rw [Pi.sub_apply,Pi.single_eq_same,
        show y 2 - 1 = (((y 2).val - 1 : ℕ) : ZMod N) by rw [Nat.cast_sub (by omega : 1 ≤ (y 2).val)]; simp,
        ZMod.val_natCast,Nat.mod_eq_of_lt (by omega : (y 2).val - 1 < N)]
      omega
    simp [j,e]
    omega
  have c := v x rfl
  have d := v _ u
  exact Reader.uses.post averageFour (((at_face x a b h fit (by omega) q).pair
    (at_face _ a b h fit (by rw [u]; omega) (by rw [u]; omega))).pair
    ((at_face _ a b h fit c.1 c.2).pair (at_face _ a b h fit d.1 d.2)))

#print axioms at_face
#print axioms corner_read
end ObliqueWilson.Time.Cylinder
