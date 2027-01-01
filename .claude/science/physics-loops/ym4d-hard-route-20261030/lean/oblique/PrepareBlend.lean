import PrepareMinimum

/-! Bounds and localization pass to arbitrary finite midpoint
averages chosen from successive tails. -/
noncomputable section
open Filter Topology MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
open StressCharge.Wightman.Pulse
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E}
  {u V r : ℝ} {D : ℕ} {x w : H} {B : Op H}


variable {N : VacuumNet T}

variable (P : LocalFamily N E D) {y : ℕ → Fin 3 → Op H}

def LocalFamily.row (n : ℕ) (i : Fin 3) := P.op i n

def LocalFamily.Blend (y : ℕ → Fin 3 → Op H) : Prop := ∀ n, y n ∈ tailPool P.row n

variable {P}

theorem LocalFamily.Blend.preserve (k : P.Blend y)
    {L : (Fin 3 → Op H) → Prop} (c : ∀ a b, L a → L b → L (bisect a b))
    (h : ∀ᶠ n in atTop, L (P.row n)) : ∀ᶠ n in atTop, L (y n) := by
  obtain ⟨m,e⟩ := eventually_atTop.1 h
  filter_upwards [eventually_ge_atTop m] with n hn
  have a : ∀ x ∈ tailPool P.row m, L x := by
    intro x hx
    change Pool _ x at hx
    induction hx with
    | take b =>
      obtain ⟨l,f,rfl⟩ := b
      exact e _ f
    | pair _ _ u v => exact c _ _ u v
  exact a _ (tailPool.nest P.row hn (k n))

open ContinuousLinearMap

omit [CompleteSpace H] in
theorem herm_mid {A B : Op H} (a : Herm A) (b : Herm B) : Herm (bisect A B) := by
  intro x y
  simp only [bisect,smul_apply,add_apply,inner_smul_left,inner_smul_right,
    inner_add_left,inner_add_right,a x y,b x y,map_inv₀,map_ofNat]

omit [CompleteSpace H] in
theorem truncate_mid (A B : Op H) (E : FourBorelSet → BddOp H) (v : ℝ) :
    truncate E (bisect A B) v = bisect (truncate E A v) (truncate E B v) := by
  simp only [bisect,truncate,mul_smul_comm,smul_mul_assoc,mul_add,add_mul]

def LocalFamily.Blend.family (k : P.Blend y) : LocalFamily N.averages E D where
  op i n := y n i
  majorant := P.majorant
  nonneg := P.nonneg
  herm i n := by
    have g : Pool (P.row '' Set.Ici n) (y n) := k n
    generalize y n = z at g ⊢
    induction g with
    | take b =>
      obtain ⟨m,_,rfl⟩ := b
      exact P.herm i m
    | pair _ _ a b => exact herm_mid a b
  bound i n v hv := by
    have g : Pool (P.row '' Set.Ici n) (y n) := k n
    generalize y n = z at g ⊢
    induction g with
    | take b =>
      obtain ⟨m,_,rfl⟩ := b
      exact P.bound i m _ hv
    | @pair a b _ _ c d =>
      change ‖truncate E (bisect (a i) (b i)) v‖ ≤ _
      rw [truncate_mid]
      exact bisect_bound c d
  localize i r hr := by
    apply k.preserve (L:=fun z => Pool (N.ball r) (z i)) (fun _ _ a b => .pair a b)
    exact (P.localize i r hr).mono fun _ m => .take m

theorem LocalFamily.Blend.symmetric (k : P.Blend y) (r : P.Symmetry) :
    k.family.Symmetry := by
  intro i
  obtain ⟨U,h,c,e⟩ := r i
  refine ⟨U,h,c,k.preserve (L:=fun a => U (a 0 T.vacuum) = a i T.vacuum) ?_ e⟩
  intro a b x y
  simp only [bisect,Pi.smul_apply,Pi.add_apply,smul_apply,add_apply,map_smul,map_add,x,y]

#print axioms LocalFamily.Blend.preserve
#print axioms LocalFamily.Blend.family
#print axioms LocalFamily.Blend.symmetric
end StressCharge.Preparation
