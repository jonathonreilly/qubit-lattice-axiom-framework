namespace R2456.CubeSectors
set_option maxHeartbeats 0
set_option maxRecDepth 100000
-- Link (x,i) in the binary cell has bit i zero at x.
def axes := List.range 4
def cell := List.range 16
def bit (x i : Nat) := x / (2^i) % 2
def move (x i : Nat) := x ^^^ (2^i)
def a (x : Nat) := if bit x 1 == bit x 2 then 0 else 3
def b (x : Nat) := if bit x 0 == bit x 3 then 1 else 2
def red (x i : Nat) := i == a x || i == b x
def link (x i : Nat) := 4*(if bit x i == 0 then x else move x i)+i
def mate (x : Nat) := move (move x (a x)) (b x)
def sector (x : Nat) := [1,2,3,6,9,12,13,14].contains x

def colour (x i : Nat) := axes.foldl (fun k j =>
 if bit x j == 0 then k else k ^^^ [0,2,3,1][i ^^^ j]!) i
def colourRule := cell.all fun x => axes.all fun i =>
 (red x i == decide (colour x i < 2)) && (red x i == red (move x i) i) &&
 ((sector x == sector (move x i)) == !red x i)
def onCube := cell.all fun x =>
 (sector x != sector (mate x)) && (a x ^^^ 3 == a (mate x)) &&
 (b x ^^^ 3 == b (mate x)) &&
 (cell.countP (fun u => mate u == x) == 1)
theorem axesRule : colourRule = true ∧ onCube = true := by decide +kernel
#print axioms axesRule
def blueWord (s : Bool) := cell.foldl (fun w x =>
 if sector x == s then axes.foldl (fun u i =>
  if !red x i && bit x i == 0 then u + 2^(link x i) else u) w else w) (0:Nat)
def orbit (s : Bool) : List Nat := if s then [1,9,13,12,14,6,2,3] else [0,8,10,11,15,7,5,4]
def ring (s : Bool) :=
 let t := orbit s
 (t.length == 8) && t.all (fun x => sector x == s) &&
 cell.all (fun x => t.count x == if sector x == s then 1 else 0) &&
 (List.range 8).all (fun j =>
   let u := t[j]!
   let v := t[(j+1)%8]!
   axes.any fun i => !red u i && move u i == v)
theorem rings : ring true = true ∧ ring false = true := by decide +kernel
#print axioms rings

def sides (x i j : Nat) := [link (move x j) i,link x j,link (move x i) j]
def selected (u : Nat) := red (u/4) (u%4)
def exits (u : Nat) := (axes.filter (fun j => j != u%4)).map fun j =>
 let t := sides (u/4) (u%4) j
 let v := (t.filter selected).head!
 let w := (t.filter (fun r => !selected r)).foldl (fun z r => z + 2^r) 0
 let x := u/4
 let y := move x (u%4)
 let cen := if v%4 == u%4 then 16 else if red x j then x else y
 (v,w,cen)
def faces := cell.all fun x => axes.all fun i =>
 if red x i && bit x i == 0 then
  axes.all fun j => i == j || (sides x i j).countP selected == 1
 else true
theorem plaquettes : faces = true := by decide +kernel
#print axioms plaquettes
-- Reverse list of visited vertices and reverse list of turn centers, 16 for parallel.
def ends (n : Nat) (u p m : Nat) (cs : List Nat) : List (Nat × List Nat) :=
 match n with
 | 0 => if u == 0 && p != 64 then [(m,cs)] else []
 | n+1 => (exits u).flatMap (fun (v,w,c) =>
  if v == p then [] else ends n v u (m ^^^ w) (c::cs))
def returns := (exits 0).flatMap (fun (u,w,c) =>
 ((ends 5 u 0 w [c]).filter (fun z =>
   -- at the final turn use the last arc type to forbid the reciprocal of the first
   z.2.head! != c)))
def good (z : Nat × List Nat) :=
 let (m,cs) := z
 m == 0 || [false,true].any fun s =>
  m == blueWord s && ((List.range 6).all fun k =>
   (List.range 3).any fun l =>
    let u := cs[(k+l)%6]!
    u < 16 && sector (mate u) == s)
def counts :=
 (returns.length,(returns.countP (fun z => z.1 == 0)),
   (returns.countP (fun z => z.1 == blueWord true)),(returns.countP (fun z => z.1 == blueWord false)))
theorem switches : counts = (18,6,6,6) ∧ returns.all good = true := by decide +kernel
#print axioms switches

end R2456.CubeSectors
