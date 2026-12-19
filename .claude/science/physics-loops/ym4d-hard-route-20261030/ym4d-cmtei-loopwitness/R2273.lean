/- Finite geometry and arithmetic used in FINISH row 2273.
   Source note: .claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-loopwitness-astra62.md
   Lean core only. Analytic comparisons and passage to the Wilson law are hand proofs. -/

namespace Row2273

abbrev Vertex := Nat × Nat × Nat × Nat

def evenBelow (i : Nat) : Nat := i / 2 * 2

def anchor (v : Vertex) : Vertex :=
  (evenBelow v.1, evenBelow v.2.1, evenBelow v.2.2.1, evenBelow v.2.2.2)

/-- Directions from the all-even anchor to the vertex in the shared tree. -/
def outward (v : Vertex) : List Nat :=
  let coords := [(4, v.2.2.2), (3, v.2.2.1), (2, v.2.1), (1, v.1)]
  (coords.filter fun q => q.2 % 2 == 1).map Prod.fst

theorem stacked_paths :
    anchor (3,2,0,0) = (2,2,0,0) ∧ anchor (3,3,0,0) = (2,2,0,0) ∧
    anchor (3,2,0,1) = (2,2,0,0) ∧ anchor (3,3,0,1) = (2,2,0,0) ∧
    outward (3,2,0,0) = [1] ∧ outward (3,3,0,0) = [2,1] ∧
    outward (3,2,0,1) = [4,1] ∧ outward (3,3,0,1) = [4,2,1] := by decide
#print axioms stacked_paths

theorem nested_paths :
    anchor (5,4,0,4) = (4,4,0,4) ∧ anchor (5,5,0,4) = (4,4,0,4) ∧
    anchor (3,2,0,2) = (2,2,0,2) ∧ anchor (3,3,0,2) = (2,2,0,2) ∧
    outward (5,4,0,4) = [1] ∧ outward (5,5,0,4) = [2,1] ∧
    outward (3,2,0,2) = [1] ∧ outward (3,3,0,2) = [2,1] := by decide
#print axioms nested_paths

/-- A coordinate displacement is encoded by 0 (unchanged), 1 or 2 (the two signs). -/
def displacementSupports : List Nat :=
  (List.range 3).flatMap fun a =>
    (List.range 3).flatMap fun b =>
      (List.range 3).flatMap fun c =>
        (List.range 3).map fun d => ([a,b,c,d].filter fun i => i != 0).length

theorem cell_degrees :
    (displacementSupports.filter fun n => 0 < n).length = 80 ∧
    (displacementSupports.filter fun n => 0 < n && n ≤ 3).length = 64 := by decide
#print axioms cell_degrees

/-- Laurent coefficient of (2 - z - z⁻¹)^n, obtained by one multiplication. -/
def coefficient : Nat → Int → Int
  | 0, j => if j = 0 then 1 else 0
  | n + 1, j => 2 * coefficient n j - coefficient n (j-1) - coefficient n (j+1)

theorem fourier_moments :
    coefficient 0 0 = 1 ∧ coefficient 1 0 = 2 ∧
    coefficient 2 0 = 6 ∧ coefficient 3 0 = 20 := by decide
#print axioms fourier_moments

theorem stacked_jensen_weights :
    2 + 2 = 4 ∧ 2 * 6 + 4 * (2 * 2) = 28 ∧
    (28 / 4 + 2)^2 = 81 ∧ 8 * 7 * 891 = 56 * 11 * 81 := by decide
#print axioms stacked_jensen_weights

theorem nested_jensen_weights :
    4 - 2 = 2 ∧ 4 * 2 - 6 = 2 ∧ 4 * 6 - 20 = 4 ∧
    2 * (2 * 2) = 8 ∧
    2 * (4 * 2) + 2 * (2 * 2) + (2 + 2) * 8 = 56 ∧
    8^2 * 7 = 8 * 56 ∧ 8 * 2 = 4^2 := by decide
#print axioms nested_jensen_weights

theorem deletion_constants :
    100 * 49 = 98 * 50 ∧ 49 * 94 = 98 * 47 ∧ 50 + 1 ≤ 94 := by decide
#print axioms deletion_constants

theorem local_constant :
    3 * (50 * 94 * 10000) + 4 * (3300 * 94 * 10000) + 4 * (3300 * 50 * 10000)
        ≤ 1235 * (3300 * 50 * 94) ∧
    10000000 ≤ (10000 - 1235) * 1141 := by decide
#print axioms local_constant

theorem witness_thresholds :
    16 * 1141 = 18256 ∧ 2 * 314 = 628 ∧
    18256 * 10000 < 56 * 1000 * 3300 ∧
    852 * 60 < 314 * 163 := by decide
#print axioms witness_thresholds

/-- After centering, the marked deletion bound also yields the sharper coefficient.
    Compare 1 - (1/3300 + 2/50 + 2/94) with 469/500. Bound exp(469/500)
    from below by its terms through degree five, clearing 120 * 500^5. -/
theorem centered_coefficient :
    3300 * 50 * 94 * 500 ≥
        (50 * 94 + 2 * 3300 * 94 + 2 * 3300 * 50) * 500 + 469 * 3300 * 50 * 94 ∧
    1567 * (120 * 500^5 + 120 * 469 * 500^4 + 60 * 469^2 * 500^3 +
            20 * 469^3 * 500^2 + 5 * 469^4 * 500 + 469^5) >
        4000 * 120 * 500^5 := by decide
#print axioms centered_coefficient

theorem expectation_budgets :
    56 * 1000 * 6500 > 60 * 891 * 6500 + 18256 * 891 ∧
    3000^2 > (35 * 32)^2 * 7 ∧ 628 * 1000 < 100 * 6500 := by decide
#print axioms expectation_budgets

theorem box_and_seam_constants :
    4 * 4^2 = 64 ∧ 2 * 6 = 12 ∧ 24 * 64 = 1536 ∧
    3 * 64 = 2 * 96 ∧ 3 * 4 * 64 = 768 ∧ 48 * 4^2 = 768 ∧
    1 + 4^2 = 17 ∧ 3 * 2 * 12 * 17 = 1224 := by decide
#print axioms box_and_seam_constants

/-- Budget for the Haar-cap entropy estimate and the word Taylor estimates.
    At 8η ≤ 1/4 both exponential-series factors are bounded by 4/3.
    For η ≤ 1 the cosine remainder is at most 4^4 η^3 / 24. -/
theorem chart_constants :
    4^2 = 2 * 8 ∧ 6 * 8 = 48 ∧ 3 * 4 = 2 * 6 ∧
    4 * 8^2 ≤ 3 * 200 ∧ 24 * (4 * 200) + 4^4 ≤ 24 * 2000 ∧
    6 * 2000 = 12000 ∧ 4 * 2 = 8 ∧ 2 * 200 = 400 := by decide
#print axioms chart_constants

end Row2273
