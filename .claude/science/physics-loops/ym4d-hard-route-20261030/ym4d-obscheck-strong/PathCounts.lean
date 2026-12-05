import Init

/- Row 2031. Supply graph coefficients to ym4d-strong-planar/PathFloor.lean.
   Model and bounds: strong-planar-check-opus/obstruction_0p5466.py.
   A coefficient with index k counts paths of k edges (k+1 visited spins). -/
namespace PathCounts
set_option Elab.async false
set_option maxHeartbeats 0
set_option maxRecDepth 100000

inductive Graph where
  | cylinder
  | child
  | root

-- Store section t as t+7. Codes 5*(t+7)+i, i=0,...,3, are normals.
-- The last code in each section is its rung. The six-step search from
-- t=0,...,6 can only reach -6,...,12, hence codes 5,...,99.
def site (sectionId angle : Nat) := 5*sectionId + angle
def source : Nat := site 7 0
def isRung (v : Nat) : Bool := v % 5 == 4

def cylinderNeighbors (v : Nat) : List Nat :=
  let s := v / 5
  let i := v % 5
  [v-5, v+5, site s ((i+3)%4), site s ((i+1)%4)]

def neighbors (g : Graph) (v : Nat) : List Nat :=
  match g with
  | .cylinder => cylinderNeighbors v
  | .root => (cylinderNeighbors v).filter (fun w => w != source)
  | .child =>
    let s := v / 5
    let pin := site 7 4
    if isRung v then
      [site s 0, site s 1, site s 2, site s 3, v-5, v+5].filter (fun w => w != pin)
    else if s == 7 then cylinderNeighbors v
    else site s 4 :: cylinderNeighbors v

-- Digit k of a sum counts length k. At most 6^k walks start at a vertex.
def base : Nat := 65536
theorem pathDigitsFit : (6 : Nat)^6 < base := by decide +kernel

-- Each prefix is itself one path. Extend it only to previously unvisited sites.
def visit {α : Type} (g : Graph) (record : α → Nat → Nat → α) :
    Nat → Nat → List Nat → Nat → α → α
  | 0, v, _, weight, acc => record acc v weight
  | k+1, v, seen, weight, acc =>
    let history := v :: seen
    (neighbors g v).foldl (fun state w =>
      if history.contains w then state
      else visit g record k w history (base*weight) state) (record acc v weight)

-- One endpoint uses seven 16-bit digits. At endpoint v, add the path's
-- length digit in the block that starts at bit 112*v.
def byEnd (g : Graph) : Nat :=
  visit g (fun a v weight => a + (weight <<< (112*v))) 6 source [] 1 0

def normalEnds := byEnd .cylinder
def childEnds := byEnd .child
def blockAt (hist v : Nat) := (hist >>> (112*v)) % (2^112)
def digit (packed k : Nat) := (packed >>> (16*k)) % base
def degrees := List.range 7

def countWhere (hist : Nat) (keep : Nat → Bool) : Nat :=
  (List.range 100).foldl (fun total v => if keep v then total + blockAt hist v else total) 0

def normalTotal := countWhere normalEnds (fun _ => true)
def offZero := countWhere normalEnds (fun v => v / 5 != 7)
def childNormal := countWhere childEnds (fun v => !(isRung v))
def childRung := countWhere childEnds isRung

-- For each length remove the worst single forbidden normal displacement.
-- The zero displacement is allowed and must keep its length-zero count.
def largestForbidden (hist k : Nat) : Nat :=
  (List.range 100).foldl (fun m v =>
    if v != source && !(isRung v) then max m (digit (blockAt hist v) k) else m) 0

def afterExclusion (hist total k : Nat) := digit total k - largestForbidden hist k

-- Reject any extra requested coefficients as well as any failed bound.
def dominates : List Nat → List Nat → Bool
  | [], [] => true
  | a :: as', b :: bs' => decide (a ≥ b) && dominates as' bs'
  | _, _ => false

theorem cylinderL0 :
    dominates (degrees.map (digit normalTotal)) [1,4,12,36,98,254,582] = true := by
  decide +kernel
theorem cylinderOffSection :
    dominates ((List.range 5).map (digit offZero)) [0,2,10,30,86] = true := by decide +kernel
theorem cylinderForbidden :
    dominates (degrees.map (afterExclusion normalEnds normalTotal)) [1,3,10,26,86,206,62] =
      true := by decide +kernel
-- PathFloor.counts also spends this displacement upper bound on a
-- secondary return and the improved length-six normal floor at the root.
theorem normalLoss :
    dominates [0,1,2,10,12,48,192] (degrees.map (largestForbidden normalEnds)) = true := by
  decide +kernel
theorem cylinderForbiddenImproved :
    dominates (degrees.map (afterExclusion normalEnds normalTotal)) [1,3,10,26,86,206,390] =
      true := by decide +kernel
theorem childL1 :
    dominates (degrees.map (digit childNormal)) [1,4,12,42,152,284,582] = true := by
  decide +kernel
theorem childB1 :
    dominates (degrees.map (digit childRung)) [0,0,2,12,42,128,322] = true := by
  decide +kernel
theorem childK1 :
    dominates (degrees.map (afterExclusion childEnds childNormal)) [1,3,10,31,116,221,390] =
      true := by decide +kernel

-- Reflections in t and angle fix the pin. A start at |t|>6 cannot reach it.
def rootStarts : List Nat :=
  ((List.range 7).flatMap (fun t => (List.range 3).map (site (7+t)))).filter (fun v => v != source)

def rootFloor : List Nat := [1,3,9,24,62,116,76]
def rootPass (v : Nat) : Bool :=
  let total := visit .root (fun (a : Nat) _ weight => a + weight) 6 v [] 1 0
  dominates (degrees.map (digit total)) rootFloor

theorem rootU1 : rootStarts.all rootPass = true := by decide +kernel
theorem rootU1Far : dominates (degrees.map (digit normalTotal)) rootFloor = true := by
  decide +kernel

#print axioms pathDigitsFit
#print axioms cylinderL0
#print axioms cylinderOffSection
#print axioms cylinderForbidden
#print axioms normalLoss
#print axioms cylinderForbiddenImproved
#print axioms childL1
#print axioms childB1
#print axioms childK1
#print axioms rootU1
#print axioms rootU1Far
end PathCounts
