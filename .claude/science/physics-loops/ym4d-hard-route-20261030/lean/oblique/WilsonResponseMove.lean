import WilsonResponseVariance

/-!
A change of density acting on an arbitrary exterior test. Its
second moment costs the same constant as for the constant test.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ) (d : Step) (p : Face N)
attribute [local instance] countable prob

def outside (p : Face N) (g : Obs G N) : Prop :=
  ∀ U V, Local.agreeOff p.val.1 U V → g U = g V

def pull (s : Bool) (f : Obs G N) : Obs G N :=
  ⟨fun U => f (turn d p 0 s s U),f.continuous.comp (turn_cont d p 0 s s)⟩

omit [NeZero N] in
theorem pull_out (s : Bool) {g : Obs G N} (h : outside p g) : pull d p s g = g := by
  ext U
  exact (h _ _ (unchanged d p 0 s s U)).symm

def transport (s : Bool) (g : Obs G N) : Obs G N :=
  ⟨fun U => weight β (turn d p 0 (!s) (!s) U) / weight β U * g U,
    (((weight_cont ct β).comp (turn_cont _ _ _ _ _)).div
      (weight_cont ct β) (fun _ => (Real.exp_pos _).ne')).mul g.continuous⟩

theorem adjoint (s : Bool) {g : Obs G N} (h : outside p g) (f : Obs G N) :
    test (law G N β) (transport β d p s g) f = test (law G N β) g (pull d p s f) := by
  change (∫ U, f U * transport β d p s g U ∂law G N β) =
    ∫ U, pull d p s f U * g U ∂law G N β
  rw [law_int ct,law_int ct,← haar_twist d p 0 s s
    (fun U => weight β U * (f U * transport β d p s g U))]
  refine congrArg (fun r : ℝ => r / ∫ U, weight β U ∂base G N) ?_
  apply integral_congr_ae
  filter_upwards with U
  have v : g (turn d p 0 s s U) = g U := (h _ _ (unchanged d p 0 s s U)).symm
  simp only [transport,pull,ContinuousMap.coe_mk,cancel,v]
  have hp : 0 < weight β (turn d p 0 s s U) := Real.exp_pos _
  field_simp

theorem second (hn : 2 ≤ N) (s : Bool) {g : Obs G N} (h : outside p g) :
    test (law G N β) (transport β d p s g) (transport β d p s g) ≤
      price β d * test (law G N β) g g := by
  let μ := law G N β
  let r := transport β d p s g
  have v : test μ r g = test μ g g := by rw [adjoint β d p s h,pull_out d p s h]
  have u : test μ g (pull d p s r) ≤ price β d * test μ r g := by
    change (∫ U, pull d p s r U * g U ∂μ) ≤ price β d * ∫ U, g U * r U ∂μ
    rw [← integral_const_mul]
    apply integral_mono (mul_int μ _ _) ((mul_int μ _ _).const_mul _)
    intro U
    have w := density β d p 0 s s hn U
    have hp : 0 < weight β U := Real.exp_pos _
    have k : weight β U / weight β (turn d p 0 s s U) ≤
        price β d * (weight β (turn d p 0 (!s) (!s) U) / weight β U) := by
      rwa [← mul_div_assoc,le_div_iff₀ hp,mul_comm _ (weight β U)]
    have e : g (turn d p 0 s s U) = g U := (h _ _ (unchanged d p 0 s s U)).symm
    change pull d p s r U * g U ≤ price β d * (g U * r U)
    simp only [pull,r,transport,ContinuousMap.coe_mk,cancel,e]
    linarith only [mul_le_mul_of_nonneg_right k (sq_nonneg (g U))]
  rw [adjoint β d p s h]
  exact u.trans_eq (by rw [v])

theorem remote (s : Bool) (q : Face N) (far : q.val.1 ∉ Local.nbr p.val.1)
    {g : Obs G N} (h : outside q g) : outside q (transport β d p s g) := by
  intro U V eq
  simp only [transport,ContinuousMap.coe_mk,ratio,h U V eq]
  apply congrArg (· * g V)
  apply congrArg Real.exp
  apply congrArg (β * ·)
  apply sum_congr rfl
  intro a ha
  have m (x) (hx : x ∈ Local.dst a.val.1) : U x = V x :=
    eq x (fun k => far (k ▸ mem_biUnion.mpr ⟨a.val.1,(mem_filter.mp ha).2,hx⟩))
  rw [Local.read_face a m,Local.read_face a (U := turn d p 0 (!s) (!s) U)
    (V := turn d p 0 (!s) (!s) V) (by
      intro x hx
      funext i
      exact congrArg (fun w : Fin 4 → SU => moves d p 0 (!s) (!s) x i * w i) (m x hx))]

#print axioms adjoint
#print axioms second
#print axioms remote
end ObliqueWilson.Response
