import Counts
namespace E85
open Walk45
set_option maxRecDepth 100000

-- A whole spatial slice at fixed time, with 160 bits per coefficient.
def spatialBits := 160*1024
def repeated := maskN spatialBits / maskN 160
def spatialShift (word : Nat) (jump : Int) := rot word spatialBits (160*imod jump 1024)

def ordinaryOK (n : Nat) (now prev older : Array Nat) : Prop :=
  now.size = 32 ∧ (now[0]! &&& maskN 160) = pathsO[n]! ∧
    (List.range 32).all (fun v =>
      let w := now[v]!
      let total := (List.range 6).foldl (fun s k =>
        let a := board[6*v+k]!
        s + spatialShift prev[a.rev/6]! (-a.jump)) 0
      w >>> spatialBits == 0 && (w &&& (repeated * (31 <<< 155))) == 0 &&
        (if n == 0 then w == (if v == 0 then 1 else 0)
         else w + (if n == 2 then 6 else 5)*older[v]! == total)) = true

end E85
