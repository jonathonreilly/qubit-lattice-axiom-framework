import GapChain.Stage3b

/-!
Row 2201. Private instantiation at the mesh where each bump samples one site.
Both fields use all four corners of each geometric plane. A zero coefficient
removes an unused plane. The scalar identity coefficient implements centring.
The physically positive word starts at layer 1, the reflected word at -7.
-/

set_option autoImplicit false
set_option Elab.async false
noncomputable section

open scoped BigOperators Topology
open YangMills YangMills.Construction TransferOperators InfiniteLattice
open TheStatementsProvedTogether
open GapChain.Stage3 GapChain.Stage3b

namespace GapChain.CmteStress

abbrev Leaf := Wilson.Plane × Bool × Bool
abbrev Label := Option Leaf
abbrev Window (n : spatialAxis → ℕ) := (RectSlice n × RectSlice n) × RectGauges n

/-- The two flags select the lower corner relative to the insertion at the origin. -/
def square (q : Leaf) : ElementaryPlaquette 1 :=
  let i := q.1.val.1
  let j := q.1.val.2
  let y : LatticePoint 1 :=
    (0 - (if q.2.1 then axisStep 1 i else 0)) - (if q.2.2 then axisStep 1 j else 0)
  CutoffLattice.face y i j q.1.property

def windowIn (n : spatialAxis → ℕ) : Bool → C(Window n, Window n)
  | false => ContinuousMap.id _
  | true => ⟨fun z => ((z.1.2, z.1.1), fun x => (z.2 x)⁻¹), by fun_prop⟩

/-- z c stores the time link starting at c and the spatial slice at c+1. -/
def reflectJoint (Γ : CubicPeriodSublattice) (E : Fin Γ.side ≃ ZMod Γ.side)
    (z : JointSlice (fun _ => Γ.side) (Fin Γ.side)) :
    JointSlice (fun _ => Γ.side) (Fin Γ.side) := fun c =>
  ((fun x => ((z (E.symm (-2 - E c))).1 x)⁻¹), (z (E.symm (-3 - E c))).2)

/-- The input and output endpoints are swapped in the reflected leaf. The face
is real, so taking the conjugate of its real part changes nothing. -/
def mark (Γ : CubicPeriodSublattice) (rev : Bool) : Label → LayerMark (fun _ => Γ.side)
  | none => 1
  | some q =>
    let F := (faceEnergy_translated_layerMark Γ (square q)).choose
    let W := windowIn (fun _ => Γ.side) rev
    ⟨fun z => ((F (W z)).re : ℂ),
      Complex.continuous_ofReal.comp (Complex.continuous_re.comp (F.continuous.comp W.continuous))⟩

theorem mark_blind (Γ : CubicPeriodSublattice) (rev : Bool) (j : Label) :
    CentreBlind (mark Γ rev j) := by
  cases j with
  | none => intro e u v g; rfl
  | some q =>
    have hb := (faceEnergy_translated_layerMark Γ (square q)).choose_spec.1
    cases rev with
    | false =>
      intro e u v g
      exact congrArg (fun w : ℂ => (w.re : ℂ)) (hb e u v g)
    | true =>
      intro e u v g
      exact congrArg (fun w : ℂ => (w.re : ℂ)) (hb e v u (fun x => (g x)⁻¹))
#print axioms mark_blind

theorem mark_real (Γ : CubicPeriodSublattice) (rev : Bool) (j : Label)
    (z : Window (fun _ => Γ.side)) :
    (((mark Γ rev j z).re : ℂ)) = mark Γ rev j z := by
  cases j <;> rfl
#print axioms mark_real

/-- Connect an actual translated plaquette to the forward mark in the physical chart. -/
theorem mark_read (Γ : CubicPeriodSublattice) (q : Leaf) (k : ℤ) (z : ReleasePairs Γ) :
    (faceEnergy (Γ.lattice.lift (fieldOfPairs Γ z))
      (CutoffLattice.translateFace (square q) (k • axisStep 1 TimeAxis.timeIdx)) : ℂ) =
    mark Γ false (some q)
      (physicalWindow Γ z (Γ.levelClass (level TimeAxis.timeIdx (square q).corner + k))) := by
  exact congrArg (fun w : ℂ => (w.re : ℂ))
    ((faceEnergy_translated_layerMark Γ (square q)).choose_spec.2.2 k z)
#print axioms mark_read

/-- Inverse holonomy after moving the reflected base from the upper slice to the lower. -/
theorem reflected_loop {G : Type*} [Group G] (u k₁ v k₀ : G) :
    v * k₁⁻¹ * u⁻¹ * k₀ = k₀⁻¹ * (u * k₁ * v⁻¹ * k₀⁻¹)⁻¹ * k₀ := by
  group
#print axioms reflected_loop

/-- Positive slots 0 and 1 have lower times t-1 and t. Reflection exchanges
the two. For a spatial plaquette the reflected mark reads the upper endpoint. -/
def slot (rev : Bool) : Label → Fin 2
  | none => 0
  | some q =>
    if q.1.val.2 = TimeAxis.timeIdx ∧ q.2.2 = true then
      if rev then 1 else 0
    else
      if rev then 0 else 1

def oneSite (Γ : CubicPeriodSublattice) (rev : Bool) :
    WordFamily (fun _ => Γ.side) Γ.side Label 2 where
  mark j t := if t = ((slot rev j).val : ZMod Γ.side) then mark Γ rev j else 1
  blind j t := by
    by_cases h : t = ((slot rev j).val : ZMod Γ.side)
    · simpa only [if_pos h] using mark_blind Γ rev j
    · rw [if_neg h]
      intro e u v g
      rfl
  support j t hout := if_neg (fun h => hout ⟨slot rev j, h.symm⟩)

theorem single_real (Γ : CubicPeriodSublattice) (rev : Bool) (j : Label)
    (t : ZMod Γ.side) (z : Window (fun _ => Γ.side)) :
    ((((oneSite Γ rev).mark j t z).re : ℂ)) = (oneSite Γ rev).mark j t z := by
  by_cases h : t = ((slot rev j).val : ZMod Γ.side)
  · simpa only [oneSite, if_pos h] using mark_real Γ rev j z
  · simp [oneSite, h]
#print axioms single_real

def scalarCoeff (m zS : ℝ) : Label → ℝ
  | none => -(zS * m)
  | some _ => zS / 4

def tensorCoeff (zD : ℝ) : Label → ℝ
  | none => 0
  | some q =>
    let i := q.1.val.1
    let j := q.1.val.2
    let d : ℝ := (if i = 0 ∨ j = 0 then 1 else 0) - (if i = 1 ∨ j = 1 then 1 else 0)
    zD * d / 4

def readSite (Γ : CubicPeriodSublattice) (rev : Bool) (x : Label → ℝ) (s : ZMod Γ.side)
    (z : JointSlice (fun _ => Γ.side) (Fin Γ.side)) : ℝ :=
  ∑ j, x j * ∏ t : Fin Γ.side,
    (((oneSite Γ rev).mark j ((t.val : ZMod Γ.side) - s))
      (((z ((finRotate Γ.side).symm t)).2, (z t).2), (z t).1)).re

theorem readSite_coe (Γ : CubicPeriodSublattice) (rev : Bool) (x : Label → ℝ)
    (s : ZMod Γ.side) (z : JointSlice (fun _ => Γ.side) (Fin Γ.side)) :
    (readSite Γ rev x s z : ℂ) = (oneSite Γ rev).value (fun j => (x j : ℂ)) s z := by
  simp only [readSite, WordFamily.value, jointMark, Complex.ofReal_sum,
    Complex.ofReal_mul, Complex.ofReal_prod, single_real]
#print axioms readSite_coe

def pairFamily (Γ : CubicPeriodSublattice) (rev : Bool) :
    WordFamily (fun _ => Γ.side) Γ.side (Label × Label) 5 :=
  (oneSite Γ rev).separated (oneSite Γ rev) 1

def pairCoeff (x y : Label → ℝ) (j : Label × Label) : ℂ := (x j.1 : ℂ) * (y j.2 : ℂ)

def readPair (Γ : CubicPeriodSublattice) (rev : Bool) (x y : Label → ℝ)
    (s : ZMod Γ.side) (z : JointSlice (fun _ => Γ.side) (Fin Γ.side)) : ℝ :=
  readSite Γ rev x s z * readSite Γ rev y (s + ((2+1 : ℕ) : ZMod Γ.side)) z

theorem readPair_coe (Γ : CubicPeriodSublattice) (rev : Bool) (x y : Label → ℝ)
    (s : ZMod Γ.side) (z : JointSlice (fun _ => Γ.side) (Fin Γ.side)) :
    (readPair Γ rev x y s z : ℂ) = (pairFamily Γ rev).value (pairCoeff x y) s z := by
  rw [readPair, Complex.ofReal_mul, readSite_coe, readSite_coe]
  exact (WordFamily.separated_value (oneSite Γ rev) (oneSite Γ rev)
    (fun j => (x j : ℂ)) (fun j => (y j : ℂ)) s 1 z).symm
#print axioms readPair_coe

theorem pair_cost (Γ : CubicPeriodSublattice) (rev : Bool) (x y : Label → ℝ)
    (fit : 5 ≤ Γ.side) :
    (pairFamily Γ rev).cost (pairCoeff x y) =
      (oneSite Γ rev).cost (fun j => (x j : ℂ)) * (oneSite Γ rev).cost (fun j => (y j : ℂ)) :=
  WordFamily.separated_cost (oneSite Γ rev) (oneSite Γ rev)
    (fun j => (x j : ℂ)) (fun j => (y j : ℂ)) 1 fit
#print axioms pair_cost

/-- The additional physical chart identification, stated separately from the
covariance theorem below. The note gives its link-by-link proof. -/
def PhysicalMirrorIdentity (Γ : CubicPeriodSublattice) : Prop :=
  ∀ (E : Fin Γ.side ≃ ZMod Γ.side),
    (∀ t, E (finRotate _ t) = E t + 1) → (∀ t, E t = (t.val : ZMod Γ.side)) →
    ∀ (m zS zD : ℝ) (z : JointSlice (fun _ => Γ.side) (Fin Γ.side)),
      readPair Γ true (tensorCoeff zD) (scalarCoeff m zS) (-7) z =
      readPair Γ false (scalarCoeff m zS) (tensorCoeff zD) 1 (reflectJoint Γ E z)

/-- G reads the reflected tensor then the reflected scalar. P reads the scalar
then the tensor. The explicit source term s+(5+3) is the physical layer 1. -/
theorem mixed_reflected_covariance {β : ℝ} (hβ : 0 < β) (Γ : CubicPeriodSublattice)
    (m zS zD : ℝ) {r : ℝ} (hr : 0 < r) (gap : (r : EReal) ≤ (spectrum hβ Γ).gap)
    (size : 62 ≤ Γ.side) (small : (spectrum hβ Γ).thermal (Γ.side / 2) ≤ 1) :
    let x := scalarCoeff m zS
    let y := tensorCoeff zD
    let s : ZMod Γ.side := -7
    let G := readPair Γ true y x s
    let P := readPair Γ false x y (s + ((5+3 : ℕ) : ZMod Γ.side))
    let K := (pairFamily Γ true).cost (pairCoeff y x)
    let M := (pairFamily Γ false).cost (pairCoeff x y)
    ‖periodicMean Γ β (fun z => G z * P z) - periodicMean Γ β G * periodicMean Γ β P‖ ≤
      K*M*(2*Real.exp (-r*(3 : ℕ))) + covarianceError K M 5 5 3 r *
        Real.sqrt (1/(Γ.side : ℝ) + (spectrum hβ Γ).thermal (Γ.side/2)) := by
  let x := scalarCoeff m zS
  let y := tensorCoeff zD
  let s : ZMod Γ.side := -7
  exact separated_periodic_covariance hβ Γ (pairFamily Γ true) (pairFamily Γ false)
    (pairCoeff y x) (pairCoeff x y) s 3
    (readPair Γ true y x s) (readPair Γ false x y (s + ((5+3 : ℕ) : ZMod Γ.side)))
    (readPair_coe Γ true y x s) (readPair_coe Γ false x y _) le_rfl le_rfl hr gap size small
#print axioms mixed_reflected_covariance

end GapChain.CmteStress
