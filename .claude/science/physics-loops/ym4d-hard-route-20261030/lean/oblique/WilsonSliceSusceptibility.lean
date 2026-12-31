import WilsonSliceAffineLimit

/-!
Quadratic tests on translates of spatial and temporal plaquettes.
An average over a complete even sublattice will be used for each axis.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Columns
open Fold Wave Response
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

def bil (β : ℝ) (f : Obs G N) := test (law G N β) f
def Q (β : ℝ) (f : Obs G N) := bil β f f

theorem sym (f g : Obs G N) : bil β f g = bil β g f := symmetry _ _ _
theorem nonneg (f : Obs G N) : 0 ≤ Q β f := (Wave.square (law G N β)).pos f

theorem two (f g : Obs G N) : 2 * bil β f g ≤ Q β f + Q β g := by
  have a := nonneg β (f-g)
  unfold Q at *
  rw [map_sub,sym β (f-g) f,sym β (f-g) g,map_sub,map_sub,sym β g f] at a
  linarith

theorem scaleQ (c : ℝ) (f : Obs G N) : Q β (c • f) = c^2 * Q β f :=
  (Wave.square (law G N β)).scale c f

theorem bil_sum {ι : Type*} (s : Finset ι) (f : ι → Obs G N) (g : Obs G N) :
    bil β (∑ i ∈ s, f i) g = ∑ i ∈ s, bil β (f i) g := by
  rw [sym,map_sum]
  exact sum_congr rfl fun i _ => sym β _ _

def tr (x : Site N) : Module.End ℝ (Obs G N) where
  toFun f := ⟨fun U => f (move x U),f.continuous.comp (move_cont x)⟩
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

omit [NeZero N] in
theorem tr_zero (f : Obs G N) : tr 0 f = f := by
  ext U
  have e : move (0 : Site N) U = U := by funext x; simp [Fold.move]
  exact congrArg f e

omit [NeZero N] in
theorem tr_add (x y : Site N) (f : Obs G N) : tr (x+y) f = tr x (tr y f) := by
  ext U
  change f (move (x+y) U) = f (move y (move x U))
  apply congrArg f
  funext z
  exact congrArg U (add_assoc x y z)

theorem invariant (x : Site N) (f g : Obs G N) :
    bil β (tr x f) (tr x g) = bil β f g :=
  translate_int x ct β (fun U => g U * f U)

def slide (j : Fin 4) (r : ZMod N) := tr (Pi.single j r)
def cross (j : Fin 4) (f g : Obs G N) (r : ZMod N) :=
  bil β f (slide j r g)

omit [NeZero N] in
theorem slide_add (j : Fin 4) (r t : ZMod N) (f : Obs G N) :
    slide j (r+t) f = slide j r (slide j t f) := by
  rw [slide,Pi.single_add,tr_add]
  rfl

omit [NeZero N] in
theorem slide_zero (j : Fin 4) (f : Obs G N) : slide j 0 f = f := by
  rw [slide,Pi.single_zero,tr_zero]

theorem shift_pair (j : Fin 4) (r u : ZMod N) (f g : Obs G N) :
    bil β (slide j r f) (slide j (r+u) g) = cross β j f g u := by
  rw [slide_add]
  exact invariant β _ _ _

theorem contact (j : Fin 4) (r : ZMod N) (f g : Obs G N) :
    2 * cross β j f g r ≤ Q β f + Q β g := by
  have p : Q β (slide j r g) = Q β g := invariant β _ _ _
  exact (two β _ _).trans_eq (congrArg (Q β f + ·) p)

#print axioms two
#print axioms shift_pair
#print axioms contact

end ObliqueWilson.Time.Columns
