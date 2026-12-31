import WilsonPlaneWitness

/-! The iterated moment limit suffices for the volume part of the
unchanged Wilson statement. The coupling, scaling, Euclidean,
phase and nontriviality requirements stay as hypotheses. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave
open YangMills Set
open scoped Topology

theorem of_iterated {G : GaugeModel} [SecondCountableTopology G.Carrier]
    (ct : Continuous G.normalizedRealTrace)
    (core : ∃ L₀ : ℕ, ∀ L : ℕ+, Odd (L:ℕ) → L₀ ≤ (L:ℕ) →
      ∃ (M : ℕ+) (δ : ℝ), 8 ≤ physicalSide L M ∧ 0 < δ ∧
        (∀ᶠ k : ℕ in atTop, ∀ g₀ ∈ Ioo (0:ℝ) δ,
          IsLeast (couplingsAt G L M k g₀) (bareCoupling G L M k g₀)) ∧
        ∀ g₀ ∈ Ioo (0:ℝ) δ, let g := fun k : ℕ => bareCoupling G L M k g₀
          ∃ (K : ℕ → ℕ+) (v : ℕ → ℕ → ℕ+) (S : WilsonOS.Family), StrictMono K ∧
            (∀ j, Tendsto (fun t => physicalSide L (v j t)) atTop atTop) ∧
            (∀ j, IsLeast (couplingsAt G L M (K j) g₀) (g (K j))) ∧
            Tendsto (fun j => g (K j)^2 * (K j:ℝ) * Real.log (L:ℝ)) atTop
              (𝓝 (24 * Real.pi^2 / (11 * G.adjointCasimir))) ∧
            iteratedMoments G L (fun j => K j) (fun j => (g (K j)^2)⁻¹) v S ∧
            WilsonOS.EuclideanAxioms S ∧ HasOSDecomposition S ∧
            (∃ f : Fin 2 → Point → ℝ, Separated f ∧ 0 < (S 2 (WilsonOS.tensor f)).re) ∧
            ∃ f : Fin 4 → Point → ℝ, Separated f ∧ 0 < connected S f) :
    ContinuumLimitFor G := by
  obtain ⟨L₀,h⟩ := core
  refine ⟨L₀,fun L odd large => ?_⟩
  obtain ⟨M,δ,side,small,roots,k⟩ := h L odd large
  refine ⟨M,δ,side,small,roots,fun g₀ hg => ?_⟩
  let g := fun r : ℕ => bareCoupling G L M r g₀
  obtain ⟨K,v,S,mono,grow,least,asympt,lim,rest⟩ := k g₀ hg
  obtain ⟨m,up,r⟩ := choose_diagonal ct L (fun j => K j)
    (fun j => (g (K j)^2)⁻¹) v grow S lim
  refine ⟨K,m,v,S,mono,up,grow,least,asympt,?_,rest⟩
  intro n f sep
  obtain ⟨z,x,y⟩ := lim n f sep
  exact ⟨z,x,y,r n f sep⟩

#print axioms of_iterated
end ObliqueWilson.Time.Smeared
