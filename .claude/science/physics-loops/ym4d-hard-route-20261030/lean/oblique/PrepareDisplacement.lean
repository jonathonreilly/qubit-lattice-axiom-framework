import PrepareLinear

/-! The scalar target is the square of one spatial displacement.
If the compressed field vanishes, every finite reading vanishes,
forcing time invariance on the band by boosts. -/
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
variable {hE} {N : VacuumNet T} (S : ShortDistance hE N D)
variable {v : ℝ} {y : ℕ → Fin 3 → Op H}

def delta (T : HermitianScalarTheory H) (E : FourBorelSet → BddOp H) (v : ℝ) (x : H) :=
  act T (Wightman.space 1) (E (low v) x) - E (low v) x

/-- At fixed v, the finite spatial and time samples are independent
of the test vector and of the approximation index. The two limits
are in the indicated order. -/
def ShortDistance.Translations : Prop :=
  ∀ v, 0 < v → ∃ (G : ℕ → Sample) (Y : Set H), Dense Y ∧ ∀ x ∈ Y, ∃ z : ℕ → ℂ,
    (∀ k, Tendsto (fun m => (G k).read T x (S.cut v m)) atTop (𝓝 (z k))) ∧
    Tendsto z atTop (𝓝 ((‖delta T E v x‖^2 : ℝ) : ℂ))

variable {S}

theorem ShortDistance.Averaged.period (k : S.Averaged F) (d : S.Translations)
    (hv : 0 < v) (zero : F.N v = 0) (x : H) : delta T E v x = 0 := by
  obtain ⟨G,Y,dense,g⟩ := d v hv
  have h : F.field v = 0 := norm_eq_zero.mp zero
  have c : Continuous (delta T E v) := by unfold delta; fun_prop
  refine closure_minimal ?_ (isClosed_eq c continuous_const) (dense x)
  intro y hy
  obtain ⟨z,l,t⟩ := g y hy
  have e (j) : 0 = z j := by
    have p := k.linear hv _ ((G j).cont T y) ((G j).mid T y) (l j)
    rw [h] at p
    simpa [Sample.read,move] using p
  have a := tendsto_nhds_unique t (tendsto_const_nhds (x:=(0:ℂ)) |>.congr'
    (Eventually.of_forall e))
  simpa using a

theorem ShortDistance.Averaged.exclusion (k : S.Averaged F) (d : S.Translations)
    (hv : 0 < v) (zero : F.N v = 0) : E (Wightman.band v) = 0 := by
  ext x
  have sub : (Wightman.band v).1 ⊆ (low v).1 := by
    intro p hp
    change 0 < p 0 ∧ p 0 < v at hp
    exact show |p 0| ≤ v by rw [abs_of_pos hp.1]; exact hp.2.le
  have h := k.period d hv zero (E (Wightman.band v) x)
  rw [delta,subproject hE sub] at h
  have a := period_time one_pos (sub_eq_zero.mp h) (1/v)
  have q := subproject hE (B:=Wightman.band v) (C:=Wightman.band v) (Set.Subset.refl _) x
  apply q.symm.trans
  apply (project_iff hE (Wightman.band v) _).mpr
  filter_upwards [(clock_iff hE _ _).mp a] with p e
  exact fun hp => phase_ne_one hp e

#print axioms ShortDistance.Averaged.period
#print axioms ShortDistance.Averaged.exclusion
end StressCharge.Preparation
