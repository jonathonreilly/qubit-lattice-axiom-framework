import WilsonPlaneBundle

/-! Precompose with a site rotation, or expose a selected link as
a free argument. All copies of a repeated slot must be replaced. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

variable {N : ℕ} {Z W : Type} [TopologicalSpace Z] [TopologicalSpace W]
  {R : Reader Z} {T : Reader W} {S : Finset (Link N)} {f : Field G N → Z}
  {g : Field G N → W}

def Reader.turn (R : Reader Z) : Reader Z where
  I := R.I
  P := R.P × (R.I → SU)
  expr := ⟨fun z => R.expr (z.1.1,fun i => z.1.2 i * z.2 i),by fun_prop⟩

theorem Reader.uses.turn (r : Fin 4 → G.Carrier) (x : Site N) (h : R.uses S f) :
    R.turn.uses S (fun U => f (changeLinks r x U)) := by
  obtain ⟨p,u,rw,e⟩ := h
  have a (i) : ∃ c : SU, ∀ U, u i (changeLinks r x U) = c * u i U := by
    rcases rw i with ⟨v,d⟩|⟨⟨y,j⟩,_,d⟩
    · exact ⟨1,by simp [d]⟩
    refine ⟨if y=x then r j else 1,fun U => ?_⟩
    rw [d,d]
    change (if y=x then r j * U y j else U y j) = (if y=x then r j else (1 : G.Carrier)) * U y j
    split <;> simp
  choose c k using a
  refine ⟨(p,c),u,rw,fun U => ?_⟩
  refine (e _).trans (congrArg (fun w => R.expr (p,w)) (funext fun i => k i U))

def replace (x : Link N) (U : Field G N) (v : SU) : Field G N :=
  fun y i => if (y,i)=x then v else U y i

def selectAll (b : Bool) (x y : SU) := if b then x else y

theorem choose_cont : Continuous (fun a : Bool × SU × SU => selectAll a.1 a.2.1 a.2.2) := by
  have c := (continuous_bool_rng true).mp (continuous_fst (X:=Bool) (Y:=SU × SU))
  unfold selectAll
  refine Continuous.if ?_ (by fun_prop) (by fun_prop)
  intro z hz
  exact False.elim (by change z ∈ frontier (Prod.fst ⁻¹' {true}) at hz; simp [c.frontier_eq] at hz)

def Reader.openAt (R : Reader ℝ) : Reader C(SU,ℝ) where
  I := R.I
  P := R.P × (R.I → Bool)
  expr := ContinuousMap.curry ⟨fun z => R.expr (z.1.1.1,
    fun i => selectAll (z.1.1.2 i) z.2 (z.1.2 i)),by
      apply R.expr.continuous.comp
      apply Continuous.prodMk
      · fun_prop
      apply continuous_pi
      intro i
      exact choose_cont.comp (f:=fun z : ((R.P × (R.I → Bool)) × (R.I → SU)) × SU =>
        (z.1.1.2 i,z.2,z.1.2 i)) (by fun_prop)⟩

#print axioms Reader.uses.turn
#print axioms choose_cont
end ObliqueWilson.Time.Cylinder
