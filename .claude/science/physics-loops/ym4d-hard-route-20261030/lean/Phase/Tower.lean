import Branch
import Balance
import Disjoint

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

def Slot : ℕ → Type
  | 0 => Unit
  | n+1 => Bool × Slot n

instance slotFintype : ∀ n, Fintype (Slot n)
  | 0 => inferInstanceAs (Fintype Unit)
  | n+1 => by
    letI : Fintype (Slot n) := slotFintype n
    exact inferInstanceAs (Fintype (Bool × Slot n))

def degree : (n : ℕ) → Slot n → ℕ
  | 0 => fun _ => 0
  | n+1 => raise (degree n)

def blank : (n : ℕ) → Slot n
  | 0 => ()
  | n+1 => (false,blank n)

def tower (X : PositiveSpan) (a : ℕ → ℕ) : (n : ℕ) → Slot n → PositiveSpan
  | 0 => fun _ => emptyTest
  | n+1 => extendFamily (tower X a n) X (a n)

theorem slot_size (n : ℕ) : Fintype.card (Slot n) = 2^n := by
  induction n with
  | zero => exact Fintype.card_unit
  | succ n ih =>
    change Fintype.card (Bool × Slot n) = _
    rw [Fintype.card_prod,Fintype.card_bool,ih,pow_succ']

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}
    {r : ℝ} {X : PositiveSpan}

theorem start_block (hr : HasReconstruction σ p) (r : ℝ) :
    BlockBound σ (fun _ : Unit => emptyTest) () r := by
  constructor
  · intro z hz
    have hx : z () ≠ 0 := fun hh => hz (funext fun i => by cases i; exact hh)
    have he : posClass σ p emptyTest = vacuum σ p := rfl
    simp only [blockEnergy,mixTest,Fintype.sum_unique,energy,pairing hr,orbit,
      Nat.cast_zero,(dynamics hr).zero,map_smul,he,norm_smul,(dynamics hr).unit,mul_one]
    exact pow_pos (norm_pos_iff.mpr hx) _
  exact fun z ho hz => (hz (funext fun i => by cases i; exact ho)).elim

def ComparableAt {I : Type*} [Fintype I] (σ : TupleFunctional) (X : PositiveSpan)
    (k : ℕ) (d : I → ℕ) (F : I → PositiveSpan) :=
  MarginOn σ X k d F 2 (-1) ∧ MarginOn σ X k d F (-1) 2

theorem base_compare (hr : HasReconstruction σ p) (X : PositiveSpan) (k : ℕ) :
    ComparableAt σ X k (fun _ : Unit => 0) (fun _ => emptyTest) := by
  have he : posClass σ p emptyTest = vacuum σ p := rfl
  constructor <;> intro z hz <;>
    have hx : z () ≠ 0 := fun hh => hz (funext fun i => by cases i; exact hh)
  all_goals
    simp only [balance,coeffWeight,blockEnergy,mixTest,Fintype.sum_unique,pow_zero,energy,
      pairing hr,orbit,map_smul,he,(dynamics hr).fixed,norm_smul,(dynamics hr).unit,mul_one]
    linarith only [pow_pos (norm_pos_iff.mpr hx) 2]

theorem infinite_products {S : CumulantFamily} {A : DecompositionData} {C : SystemsWithFiveBounds.LimitConstants}
    {b : ∀ x, IsPosSemidef (reflectionForm (A.comp x))}
    (ha : A.IsCanonical (centredOf S)) (hr : ∀ x, HasReconstruction (A.comp x) (b x))
    (hc : ∀ x, SystemsWithFiveBounds.InverseSquareClustering C (A.comp x))
    (hX : ∀ x, ⟪vacuum (A.comp x) (b x),posClass (A.comp x) (b x) X⟫_ℂ = 0)
    (hp : ∀ x, 0 < energy (A.comp x) X 0)
    (hp' : ∀ x, 0 < energy (A.comp x) X 1)
    (he : ∀ x, energy (A.comp x) X 1 < r * energy (A.comp x) X 0) :
    ∃ a : ℕ → ℕ, StrictMono a ∧ (∀ n, FitsAt (tower X a n) X (a n)) ∧
      ∀ n x, BlockBound (A.comp x) (tower X a n) (blank n) r ∧
      ComparableAt (A.comp x) X 0 (degree n) (tower X a n) ∧
      ComparableAt (A.comp x) X 1 (degree n) (tower X a n) := by
  let P (n : ℕ) := {F : Slot n → PositiveSpan // ∀ x, BlockBound (A.comp x) F (blank n) r ∧
    ComparableAt (A.comp x) X 0 (degree n) F ∧ ComparableAt (A.comp x) X 1 (degree n) F} × ℕ
  have := ha.isProb
  have ht : ∀ᵐ _ ∂A.law, True := Eventually.of_forall (fun _ => trivial)
  obtain ⟨x₀,_⟩ := ht.exists
  have step (n : ℕ) (u : P n) : ∃ w : P (n+1),
      u.2 < w.2 ∧ FitsAt u.1.val X w.2 ∧ w.1.val = extendFamily u.1.val X w.2 := by
    have hb := u.1.property
    have h₁ := branch ha hr hc hX hp he (fun x => (hb x).1)
    have h₂ := next_margin ha hr hc hX hp (fun x => (hb x).2.1.1)
    have h₃ := next_margin ha hr hc hX hp (fun x => (hb x).2.1.2)
    have h₄ := next_margin ha hr hc hX hp' (fun x => (hb x).2.2.1)
    have h₅ := next_margin ha hr hc hX hp' (fun x => (hb x).2.2.2)
    have h₀ := fits_eventually (hc x₀) u.1.val X
    obtain ⟨m,hm,g₀,g₁,g₂,g₃,g₄,g₅⟩ := ((eventually_gt_atTop u.2).and
      (h₀.and (h₁.and (h₂.and (h₃.and (h₄.and h₅)))))).exists
    exact ⟨(⟨extendFamily u.1.val X m,fun x =>
      ⟨g₁ x,⟨g₂ x,g₃ x⟩,g₄ x,g₅ x⟩⟩,m),hm,g₀,rfl⟩
  let b : (n : ℕ) → P n := Nat.rec (motive := P)
    (⟨fun _ => emptyTest,fun x => ⟨start_block (hr x) r,
      base_compare (hr x) X 0,base_compare (hr x) X 1⟩⟩,0) (fun n u => (step n u).choose)
  have hb (n) : (b n).2 < (b (n+1)).2 ∧ FitsAt (b n).1.val X (b (n+1)).2 ∧
      (b (n+1)).1.val = extendFamily (b n).1.val X (b (n+1)).2 := (step n (b n)).choose_spec
  let a (n) := (b (n+1)).2
  have eq (n) : tower X a n = (b n).1.val := by
    induction n with
    | zero => rfl
    | succ n ih => exact (congrArg (fun f => extendFamily f X (a n)) ih).trans (hb n).2.2.symm
  refine ⟨a,strictMono_nat_of_lt_succ (fun n => (hb (n+1)).1),fun n => ?_,fun n => ?_⟩
  · rw [eq]
    exact (hb n).2.1
  rw [eq]
  exact (b n).1.property

#print axioms slot_size
#print axioms start_block
#print axioms base_compare
#print axioms infinite_products
end
end Phase
