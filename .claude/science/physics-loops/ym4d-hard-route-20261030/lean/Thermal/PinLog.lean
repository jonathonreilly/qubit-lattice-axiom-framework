import Thermal.PinRatio

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {β : ℝ} {o : Fin (N 0)} {r d : ℕ} {E : Finset (Site N)}
variable {f g : Config N → ℝ} {ι : Type} [Fintype ι]
variable {F G : ι → Config N → ℝ} {R S : Site N → Prop}

theorem pin_conditional [Nonempty ι] {U : Config N} {b : ℝ}
    (h : pinUpper β E o r d U b R S)
    (hf : ∀ i, pinTest R (F i)) (hg : ∀ i, pinTest S (G i)) :
    let D := pinPair (fun i => bulkMean β E o r d (F i)) G
    bulkMean β E o r d (fun X => Real.log (pinPair F G X) - Real.log (D X)) U ≤ b := by
  let P := bulkMean β E o r d
  let D := pinPair (fun i => P (F i)) G
  let Y := pinPair F G
  have cy : Continuous Y := pin_pair_cont (fun i => (hf i).1) (fun i => (hg i).1)
  have py : ∀ X, 0 < Y X := pin_pair_pos (fun i => (hf i).2.1) (fun i => (hg i).2.1)
  have cd : Continuous D := pin_pair_cont (fun i => bulk_cont β E o r d (hf i).1)
    (fun i => (hg i).1)
  have pd : ∀ X, 0 < D X := pin_pair_pos (fun i => pin_positive β E o r d (hf i).1 (hf i).2.1)
    (fun i => (hg i).2.1)
  let W := pinPair (fun i _ => P (F i) U) G
  have cw : Continuous W := pin_pair_cont (fun _ => continuous_const) (fun i => (hg i).1)
  have pw : ∀ X, 0 < W X := pin_pair_pos (fun i _ => pin_positive β E o r d (hf i).1 (hf i).2.1 U)
    (fun i => (hg i).2.1)
  have h₁ : P (fun X => Y X / W X) U ≤ Real.exp b := pin_normalize h hf hg
  have h₂ : P (fun X => Y X / D X) U ≤ Real.exp b := by
    refine le_trans (pin_order β E o r d (cy.div cd fun X => (pd X).ne')
      (cy.div cw fun X => (pw X).ne') U ?_) h₁
    intro V hv
    have hd : D V = W V := by
      simp only [D,W,pinPair,P,fun i => bulk_pins β (F i) hv]
    rw [Pi.div_apply,Pi.div_apply,hd]
  have hl := pin_log (cy.div cd fun X => (pd X).ne') (fun X => div_pos (py X) (pd X)) h₂
  simp only [Pi.div_apply,Real.log_div (py _).ne' (pd _).ne'] at hl
  exact hl

theorem pin_wilson_sub (β : ℝ) (cf : Continuous f) (cg : Continuous g) :
    wilsonMean β (fun X => f X - g X) = wilsonMean β f - wilsonMean β g := by
  unfold wilsonMean
  simp only [mul_sub]
  rw [← sub_div]
  congr 1
  exact integral_sub (ribbon_int ((ribbon_density_cont β).mul cf))
    (ribbon_int ((ribbon_density_cont β).mul cg))

#print axioms pin_conditional
#print axioms pin_wilson_sub
end
end GapChain.Thermal
