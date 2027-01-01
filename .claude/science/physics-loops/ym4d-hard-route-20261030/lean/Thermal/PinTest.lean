import Thermal.PinCalc

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {β : ℝ} {o : Fin (N 0)} {r d : ℕ} {E : Finset (Site N)}
variable {f g : Config N → ℝ} {ι : Type} [Fintype ι]
variable {F G : ι → Config N → ℝ} {R S : Site N → Prop}

def pinTest (R : Site N → Prop) (f : Config N → ℝ) :=
  Continuous f ∧ (∀ X, 0 < f X) ∧ bulkReads R f

def pinPair (F G : ι → Config N → ℝ) (X : Config N) := ∑ i, F i X * G i X

def pinScore (β : ℝ) (F G : ι → Config N → ℝ) :=
  wilsonMean β (fun X => Real.log (pinPair F G X)) -
    Real.log (∑ i, wilsonMean β (F i) * wilsonMean β (G i))

theorem pin_pair_comm (F G : ι → Config N → ℝ) :
    pinPair F G = pinPair G F := by
  funext X
  simp only [pinPair,mul_comm]

theorem pin_score_comm (β : ℝ) (F G : ι → Config N → ℝ) :
    pinScore β F G = pinScore β G F := by
  rw [pinScore,pinScore,pin_pair_comm F G]
  simp only [mul_comm]

theorem pin_pair_cont (cf : ∀ i, Continuous (F i)) (cg : ∀ i, Continuous (G i)) :
    Continuous (pinPair F G) :=
  continuous_finsetSum _ fun i _ => (cf i).mul (cg i)

theorem pin_pair_pos [Nonempty ι] (pf : ∀ i X, 0 < F i X) (pg : ∀ i X, 0 < G i X)
    (X : Config N) : 0 < pinPair F G X :=
  Finset.sum_pos (fun i _ => mul_pos (pf i X) (pg i X)) Finset.univ_nonempty

theorem pin_divide [Nonempty ι] (a : ι → ℝ) (ha : ∀ i, 0 < a i)
    (hg : ∀ i, pinTest S (G i)) (i : ι) :
    pinTest S (fun X => G i X / pinPair (fun j _ => a j) G X) := by
  have hc := pin_pair_cont (F := fun j _ => a j) (fun _ => continuous_const)
    (fun j => (hg j).1)
  have hp := pin_pair_pos (F := fun j _ => a j) (fun j _ => ha j) (fun j => (hg j).2.1)
  refine ⟨(hg i).1.div hc fun X => (hp X).ne',
    fun X => div_pos ((hg i).2.1 X) (hp X),?_⟩
  intro V W he
  simp only [pinPair,fun j => (hg j).2.2 V W he]

theorem pin_extend (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (hf : pinTest R f) (hs : ∀ x, ribbonHeight o x ≤ r+d → S x) :
    pinTest S (bulkMean β E o r d f) :=
  ⟨bulk_cont β E o r d hf.1,pin_positive β E o r d hf.1 hf.2.1,
    fun _ _ h => bulk_pins β f fun e he => h e (hs _ he.2.1)⟩

#print axioms pin_pair_comm
#print axioms pin_score_comm
#print axioms pin_pair_cont
#print axioms pin_pair_pos
#print axioms pin_divide
#print axioms pin_extend
end
end GapChain.Thermal
