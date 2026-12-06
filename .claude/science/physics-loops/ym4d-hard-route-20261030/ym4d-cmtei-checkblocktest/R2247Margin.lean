/-! Row 2247. Cleared-denominator arithmetic for the Wilson staple test.
    The kernel estimates themselves are analytic. Uses Lean's core library. -/
namespace R2247

theorem twin_contradiction : 16 * 7^16 * 5042 < 1050 * 10^16 := by decide
#print axioms twin_contradiction

theorem balanced_variance : 15 * 24 - 64 ≥ 3 * 4 * 24 := by decide
#print axioms balanced_variance

theorem tolerance_budget : 2 * 128 = 256 ∧ 3 * 32 < 128 := by decide
#print axioms tolerance_budget

theorem propagated_budget : 64 * (3844 + 128) < 128 * 3844 ∧
    4 * 31^2 = 3844 := by decide
#print axioms propagated_budget

theorem sewing_denominator : 8 * 31^2 = 7688 := by decide
#print axioms sewing_denominator

theorem charged_margin : 10000 * (6000 + 7688 + 1) < 3 * (6000 * 7688) := by decide
#print axioms charged_margin

theorem four_shape_margin : 3 * 3000 < 10000 ∧
    2 * (8 + 4 + 2 + 1) * 3 * 1000 = 9 * 10000 := by decide
#print axioms four_shape_margin

theorem strong_prefactor : 3 * (3 * 2^3) = 8 * 9 := by decide
#print axioms strong_prefactor

theorem link_constants : 2 * (4 - 1) * 3 = 18 ∧ 2 * 18 = 36 ∧
    4 * 9 = 36 ∧ 9 - 1 = 8 ∧ 3 * 64 = 192 := by decide
#print axioms link_constants

theorem strong_initial_pair : 64 * 9 * 65^3 ≤ 2^31 := by decide
#print axioms strong_initial_pair

theorem strong_pair_step : 5^3 ≤ 2 * 4^3 := by decide
#print axioms strong_pair_step

theorem ordered_tail_budget : 2^16 = 65536 ∧ 3000 < 65536 := by decide
#print axioms ordered_tail_budget

/- The six-link witness. Record every traversed edge at its positively
   oriented base, then read the record again for the inverted walk. -/
private abbrev Vertex := Int × Int × Int
private abbrev Edge := Nat × Vertex

private inductive Step where
  | xp | xm | yp | ym | zp | zm

private def opposite : Step → Step
  | .xp => .xm
  | .xm => .xp
  | .yp => .ym
  | .ym => .yp
  | .zp => .zm
  | .zm => .zp

private def walk (p : Vertex) (s : Step) : Edge × Vertex :=
  let (x, y, z) := p
  match s with
  | .xp => ((1, p), (x + 1, y, z))
  | .xm => ((1, (x - 1, y, z)), (x - 1, y, z))
  | .yp => ((2, p), (x, y + 1, z))
  | .ym => ((2, (x, y - 1, z)), (x, y - 1, z))
  | .zp => ((3, p), (x, y, z + 1))
  | .zm => ((3, (x, y, z - 1)), (x, y, z - 1))

private def record (p : Vertex) : List Step → List Edge × Vertex
  | [] => ([], p)
  | s :: rest =>
    let (edge, next) := walk p s
    let (tail, last) := record next rest
    (edge :: tail, last)

private def chair : List Step := [.yp, .xp, .ym, .zp, .xm, .zm]

theorem chair_edges : record (0, 0, 0) chair =
    ([(2, 0, 0, 0), (1, 0, 1, 0), (2, 1, 0, 0),
      (3, 1, 0, 0), (1, 0, 0, 1), (3, 0, 0, 0)], (0, 0, 0)) := by decide
#print axioms chair_edges

theorem inverted_chair_edges : record (0, 0, 0) (chair.map opposite) =
    ([(2, 0, -1, 0), (1, -1, -1, 0), (2, -1, -1, 0),
      (3, -1, 0, -1), (1, -1, 0, -1), (3, 0, 0, -1)], (0, 0, 0)) := by decide
#print axioms inverted_chair_edges

end R2247
