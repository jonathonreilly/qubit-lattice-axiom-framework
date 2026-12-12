import Init

/-!
An integer certificate for a square of Wilson vertex sites (FINISH 1854).
The two planar directions have equal terminal weight. Each conditional strip
can pin its entry rung. See the accompanying note for gauge disintegration,
the conditional comparisons, the walk interpretation, and the boundary layer.

A packed natural number stores one coefficient for each axial residue, least
significant first. Multiplication convolves coefficients. The room check
below bounds every coefficient strictly below half the digit base, even after the
cross multiplications. The arithmetic uses definitional kernel reduction.
-/

namespace StrongEdge.BigBlock

set_option maxRecDepth 8192
set_option maxHeartbeats 0

def radix : Nat := (2^64)^6
def place (n : Nat) : Nat := radix^n
def ones (n : Nat) : Nat := (place n - 1) / (radix - 1)

structure Profile where
  far : Nat
  near : List Nat

/-- An even profile on a cycle. The middle interval takes the far value. -/
def lowDigits (xs : List Nat) : Nat :=
  xs.foldr (fun a s => a + radix*s) 0

def pack (n : Nat) (v : Profile) : Nat :=
  let k := v.near.length
  let middle := n + 1 - 2*k
  lowDigits v.near + v.far * ones middle * place k +
    lowDigits v.near.tail.reverse * place (n+1-k)

def shaped (n : Nat) (v : Profile) : Bool :=
  decide (0 < v.near.length ∧ 2*v.near.length ≤ n+1)

def profileMax (v : Profile) : Nat := v.near.foldl max v.far

structure Normal where
  same : Nat
  perp : Nat
  opp : Nat

/-- Labels 0,1,2,3 go round the four signed normal directions. -/
def Normal.atDir (v : Normal) (i : Nat) : Nat :=
  match i % 4 with
  | 0 => v.same
  | 2 => v.opp
  | _ => v.perp

def plusRung (v : Normal) (b : Nat) : Normal :=
  ⟨v.same + b, v.perp + b, v.opp + b⟩

def digit (v t : Nat) : Nat := (v / place t) % radix

def axial (n v : Nat) : Nat :=
  ((v*radix) % place n) + (v / place (n-1)) +
    (v / radix) + (v % radix) * place (n-1)

def neighbours (n : Nat) (v : Normal) (i : Nat) : Nat :=
  axial n (v.atDir i) + v.atDir (i+1) + v.atDir (i+3)

/-- Fold an ordinary product at the axial period. All coefficients are
nonnegative. The two halves occupy at most n digits each. -/
def foldCycle (n u : Nat) : Nat := u % place n + u / place n

def dirProduct (a b : Normal) (i : Nat) : Nat :=
  a.same * b.atDir i + a.perp * b.atDir (i+3) +
    a.opp * b.atDir (i+2) + a.perp * b.atDir (i+1)

/-- The local deviations from the far values fit in the short cycle.
The omitted positions add precisely the product of the two far values
per position and normal label. With equal periods the correction is zero. -/
def conv (n full : Nat) (a b farA farB : Normal) (i : Nat) : Nat :=
  foldCycle n (dirProduct a b i) + (full-n)*dirProduct farA farB i*ones n

def digitsLE : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | n+1, a, b => Nat.ble (a % radix) (b % radix) &&
      digitsLE n (a / radix) (b / radix)

def eachLE (n : Nat) (skipZero : Bool) (a b : Nat) : Bool :=
  if skipZero then digitsLE (n-1) (a/radix) (b/radix) else digitsLE n a b

structure Data where
  period : Nat
  scale : Nat
  hs : Profile
  hp : Profile
  ho : Profile
  rung : Profile
  zs : Profile
  zp : Profile
  zo : Profile

def inputs (d : Data) : List Profile :=
  [d.hs,d.hp,d.ho,d.rung,d.zs,d.zp,d.zo]

def short (d : Data) : Nat := min d.period 192

def front (d : Data) : Normal :=
  ⟨pack (short d) d.hs, pack (short d) d.hp, pack (short d) d.ho⟩

def farFront (d : Data) : Normal := ⟨d.hs.far, d.hp.far, d.ho.far⟩

def rootTable (d : Data) : Normal :=
  ⟨pack (short d) d.zs, pack (short d) d.zp, pack (short d) d.zo⟩

def farRoot (d : Data) : Normal := ⟨d.zs.far, d.zp.far, d.zo.far⟩

def rungTable (d : Data) : Nat := pack (short d) d.rung

def roomOK (d : Data) (p q : Nat) : Bool :=
  let m := (inputs d).foldl (fun u v => max u (profileMax v)) d.scale
  decide (2 < short d ∧ 0 < d.scale ∧ 0 < q ∧
    (p + 4*q + 1) * (32*d.period+64) * (m+1)^2 < radix/2) &&
  (inputs d).all (shaped (short d)) &&
  ((short d == d.period) || (inputs d).all (fun v => decide (4*v.near.length < short d))) &&
  (digit (rungTable d) 0 == 0) && (digit (rootTable d).same 0 == 0)

def frontSlope (d : Data) (i : Nat) : Nat :=
  let h := front d
  let b := rungTable d
  let delta := if i == 0 then d.scale else 0
  d.scale * (delta + neighbours (short d) h i + b) +
    conv (short d) d.period h (plusRung h b) (farFront d) (plusRung (farFront d) d.rung.far) i

def rungSlope (d : Data) : Nat :=
  let h := front d
  axial (short d) (rungTable d) + h.same + 2*h.perp + h.opp

def rootSlope (d : Data) (i : Nat) : Nat :=
  let z := rootTable d
  d.scale * neighbours (short d) z i +
    2 * conv (short d) d.period z (plusRung (front d) (rungTable d))
      (farRoot d) (plusRung (farFront d) d.rung.far) i

/-- Upper and lower tests use the same integer operators. -/
def compareRows (n : Nat) (upper skipFirst : Bool) (slopeSide valueSide : Nat) : Bool :=
  if upper then eachLE n skipFirst slopeSide valueSide
  else eachLE n skipFirst valueSide slopeSide

def frontOK (d : Data) (up : Bool) (p q i : Nat) : Bool :=
  compareRows (short d) up false (p * frontSlope d i)
    (4*q*d.scale * (front d).atDir i)

def rungOK (d : Data) (up : Bool) (p q : Nat) : Bool :=
  compareRows (short d) up true (p * rungSlope d) (4*q * rungTable d)

def rootOK (d : Data) (up : Bool) (p q i : Nat) : Bool :=
  compareRows (short d) up (i == 0)
    (4*q*d.scale^2 * ones (short d) + p * rootSlope d i)
    (4*q*d.scale * (rootTable d).atDir i)

/-- The digit sum equals the residue when its total is smaller than radix-1. -/
def mass (v : Nat) : Nat := v % (radix-1)

def normalMass (d : Data) : Nat :=
  let h := front d
  mass h.same + 2*mass h.perp + mass h.opp +
    (d.period-short d)*(d.hs.far+2*d.hp.far+d.ho.far)

def rungMass (d : Data) : Nat := mass (rungTable d) + (d.period-short d)*d.rung.far
def corner (d : Data) : Nat := digit (rootTable d).perp 0
def bridge (d : Data) : Nat := digit (rootTable d).same 1

def bulkNum (d : Data) (p : Nat) : Nat :=
  p * (2 * corner d * (d.scale + normalMass d) + 8 * bridge d * rungMass d)
def bulkDen (d : Data) (q : Nat) : Nat :=
  4*q*d.scale*(d.scale - normalMass d)

def side : Nat := 2^72
def lengthCut : Nat := 2048
def layer : Nat := lengthCut+2
def errDen : Nat := 2^44 * side
def errNum : Nat := 28*side + 4096*layer*2^44

def totalsOK (d : Data) : Bool :=
  decide (normalMass d < d.scale ∧ 0 < corner d ∧
    corner d ≤ 2*bridge d ∧ 2*bridge d ≤ 3*corner d)

def upperStrict (d : Data) (p q : Nat) : Prop :=
  bulkNum d p * errDen + bulkDen d q * errNum < bulkDen d q * errDen

def lowerStrict (d : Data) (p q : Nat) : Prop :=
  bulkDen d q * (errDen+errNum) < bulkNum d p * errDen


def upperData : Data := {
  period := 2048
  scale := 100000000000000000000
  hs := ⟨5,
    [13895906746952781880, 2145030266606364085, 391756124599791237, 85836478598811910,
     21983844674825750, 6292079519056026, 1935535896971102, 623796701333659,
     207501851414783, 70624722589681, 24464555624475, 8595064486966,
     3055121716359, 1096694990936, 397018446105, 144782869236,
     53138661448, 19613956013, 7276268303, 2711510478,
     1014558630, 381011589, 143565151, 54260425,
     20565057, 7814331, 2976341, 1136126,
     434566, 166538, 63937, 24589,
     9473, 3657, 1415, 550,
     216, 87, 37, 18,
     10, 7, 6]⟩
  hp := ⟨5,
    [2106647003836509289, 734377682271531454, 217921915986833225, 63778228531932793,
     19104133084261510, 5905883892501962, 1882439225697080, 616330232789984,
     206430616648163, 70468290942832, 24441357718741, 8591578188715,
     3054591704536, 1096613608176, 397005841599, 144780902364,
     53138352510, 19613907208, 7276260554, 2711509242,
     1014558432, 381011557, 143565146, 54260424,
     20565057, 7814331, 2976341, 1136126,
     434566, 166538, 63937, 24589,
     9473, 3657, 1415, 550,
     216, 87, 37, 18,
     10, 7, 6]⟩
  ho := ⟨5,
    [676757978609693231, 397017126564255439, 156493983277739634, 53618741903395120,
     17497205570911675, 5657222163590330, 1844349473812397, 610516474812991,
     205542994445258, 70332426409825, 24420481320218, 8588355799490,
     3054091891818, 1096535702119, 396993639592, 144778982329,
     53138049048, 19613859046, 7276252880, 2711508015,
     1014558235, 381011525, 143565141, 54260423,
     20565057, 7814331, 2976341, 1136126,
     434566, 166538, 63937, 24589,
     9473, 3657, 1415, 550,
     216, 87, 37, 18,
     10, 7, 6]⟩
  rung := ⟨5,
    [0, 528267032211699106, 197451756668426662, 60569375102126474,
     18041304211266969, 5461047295517270, 1701149223880695, 545799080392706,
     179794577568950, 60565447132934, 20785139199143, 7244340882670,
     2557791572207, 913013896512, 328956335527, 119477906449,
     43698954281, 16081110588, 5949958259, 2212108172,
     825990668, 309623793, 116472727, 43954849,
     16636491, 6313698, 2402041, 915947,
     350011, 134015, 51409, 19757,
     7607, 2935, 1136, 442,
     174, 71, 31, 16,
     9, 7, 6]⟩
  zs := ⟨245453966294771589503,
    [0, 206826158675659730994, 238258133612596571868, 243823447343147218770,
     245013593010463811086, 245319362846563145975, 245409619314267589151, 245438707012521645246,
     245448577168980917559, 245452030577898687192, 245453262644609445614, 245453708173865758688,
     245453870913553000630, 245453930834171730119, 245453953042608558084, 245453961319819929004,
     245453964419704473716, 245453965585555955656, 245453966025671846913, 245453966192374719535,
     245453966255707007994, 245453966279833213534, 245453966289046780829, 245453966292573322585,
     245453966293925930571, 245453966294445717864, 245453966294645818067, 245453966294722976239,
     245453966294752773697, 245453966294764297476, 245453966294768760086, 245453966294770490401,
     245453966294771162095, 245453966294771423129, 245453966294771524679, 245453966294771564224,
     245453966294771579636, 245453966294771585648, 245453966294771587994, 245453966294771588910,
     245453966294771589270, 245453966294771589411, 245453966294771589467, 245453966294771589490,
     245453966294771589499, 245453966294771589502]⟩
  zp := ⟨245453966294771589503,
    [206295993660201348465, 232290971063486707106, 241545710773813092239, 244266561042976021463,
     245075720752662406910, 245328380427275633710, 245410967102108484623, 245438913374803210891,
     245448609386803266067, 245452035686549071205, 245453263464704119711, 245453708306807273640,
     245453870935271479040, 245453930837741982433, 245453953043198420589, 245453961319917784349,
     245453964419720762537, 245453965585558674748, 245453966025672301898, 245453966192374795823,
     245453966255707020808, 245453966279833215690, 245453966289046781192, 245453966292573322646,
     245453966293925930581, 245453966294445717866, 245453966294645818068, 245453966294722976239,
     245453966294752773697, 245453966294764297476, 245453966294768760086, 245453966294770490401,
     245453966294771162095, 245453966294771423129, 245453966294771524679, 245453966294771564224,
     245453966294771579636, 245453966294771585648, 245453966294771587994, 245453966294771588910,
     245453966294771589270, 245453966294771589411, 245453966294771589467, 245453966294771589490,
     245453966294771589499, 245453966294771589502]⟩
  zo := ⟨245453966294771589503,
    [232139966736801913439, 238647208619443231563, 242767314583329981633, 244481901091489346061,
     245112284277800325160, 245334482769185120178, 245411977789309224010, 245439080287030145199,
     245448636940567627377, 245452040239010698346, 245453264217990457678, 245453708431674778807,
     245453870956009155353, 245453930841192570918, 245453953043773629268, 245453961320013839522,
     245453964419736829610, 245453965585561366460, 245453966025672753496, 245453966192374871692,
     245453966255707033570, 245453966279833217839, 245453966289046781554, 245453966292573322707,
     245453966293925930591, 245453966294445717868, 245453966294645818068, 245453966294722976239,
     245453966294752773697, 245453966294764297476, 245453966294768760086, 245453966294770490401,
     245453966294771162095, 245453966294771423129, 245453966294771524679, 245453966294771564224,
     245453966294771579636, 245453966294771585648, 245453966294771587994, 245453966294771588910,
     245453966294771589270, 245453966294771589411, 245453966294771589467, 245453966294771589490,
     245453966294771589499, 245453966294771589502]⟩
}

def lowerData : Data := {
  period := 32
  scale := 1000000000000000000
  hs := ⟨1062773227,
    [138959067470241330, 21450302666319848, 3917561246083081, 858364786018922,
     219838446763117, 62920795205827, 19355359000949, 6237967092041,
     2075018720013, 706247768582, 244646991926, 85954454996,
     30561362752, 10994065014, 4042947143, 1643968251]⟩
  hp := ⟨1062767048,
    [21066470038609380, 7343776822857448, 2179219159931874, 637782285346372,
     191041330856845, 59058838940183, 18824392288192, 6163302406602,
     2064306372346, 704683452114, 244415012869, 85919592013,
     30556062632, 10993251174, 4042821020, 1643948094]⟩
  ho := ⟨1062760979,
    [6767579786224097, 3970171265743592, 1564939832830860, 536187419058881,
     174972055722939, 56572221650992, 18443494769332, 6105164826830,
     2055430150317, 703324806784, 244206248884, 85887368121,
     30551064503, 10992472101, 4042698923, 1643928412]⟩
  rung := ⟨873979083,
    [0, 5282670322225846, 1974517566742298, 605693751046332,
     180413042125289, 54610472967769, 17011492264120, 5457990867551,
     1797945942238, 605654910947, 207852556744, 72446505073,
     25586175630, 9152260046, 3349062936, 1355590168]⟩
  zs := ⟨2454539625468315653,
    [0, 2068261586772283257, 2382581336145965683, 2438234473452684207,
     2450135930126146733, 2453193628486991628, 2454096193163322096, 2454387070143884491,
     2454485771703288496, 2454520305778943798, 2454532626410787449, 2454537081611215505,
     2454538708766826111, 2454539307339690617, 2454539527757030209, 2454539606127985021]⟩
  zp := ⟨2454539625468641429,
    [2062959936617580917, 2322909710653591156, 2415457107758679828, 2442665610451068881,
     2450757207548149594, 2453283804294119464, 2454109671041731570, 2454389133766700238,
     2454486093881511997, 2454520356865447641, 2454532634611734194, 2454537082940630676,
     2454538708984011023, 2454539307375393903, 2454539527762933384, 2454539606128990765]⟩
  zo := ⟨2454539625468962771,
    [2321399667386701746, 2386472086214197275, 2427673145854105521, 2444819010936257890,
     2451122842799540091, 2453344827713216533, 2454119777913739382, 2454390802888969659,
     2454486369419155624, 2454520402390063915, 2454532642144597577, 2454537084189305749,
     2454538709191387914, 2454539307409900547, 2454539527768689987, 2454539606129978234]⟩
}

def barrierData : Data := { lowerData with
  hs := ⟨1062773235,
    [138959067470241335, 21450302666319855, 3917561246083089, 858364786018930,
     219838446763125, 62920795205835, 19355359000957, 6237967092049,
     2075018720021, 706247768590, 244646991934, 85954455004,
     30561362760, 10994065022, 4042947150, 1643968258]⟩
  hp := ⟨1062767056,
    [21066470038609386, 7343776822857456, 2179219159931882, 637782285346380,
     191041330856853, 59058838940190, 18824392288199, 6163302406609,
     2064306372354, 704683452122, 244415012877, 85919592021,
     30556062640, 10993251182, 4042821028, 1643948102]⟩
  ho := ⟨1062760987,
    [6767579786224103, 3970171265743599, 1564939832830867, 536187419058889,
     174972055722947, 56572221650999, 18443494769339, 6105164826837,
     2055430150324, 703324806792, 244206248892, 85887368128,
     30551064511, 10992472109, 4042698931, 1643928420]⟩
  rung := ⟨873979091,
    [0, 5282670322225853, 1974517566742305, 605693751046339,
     180413042125297, 54610472967776, 17011492264127, 5457990867559,
     1797945942246, 605654910955, 207852556752, 72446505081,
     25586175638, 9152260054, 3349062944, 1355590176]⟩
}

def edgeNum : Nat := 29090793258785186118200000000000000000000
def edgeDen : Nat := 57935406997525775571031979165207758882207
def hiNum : Nat := 125531150839
def hiDen : Nat := 250000000000

def oppositeNum (d : Data) : Nat := 4*d.scale*(digit (rootTable d).opp 24 - d.scale)
def oppositeDen (d : Data) : Nat := digit (rootSlope d 2) 24
def rawNum : Nat := oppositeNum upperData
def rawDen : Nat := oppositeDen upperData
def divisor : Nat := Nat.gcd rawNum rawDen

/-- Check all opposite-normal root rows except residue 24. That one is
checked separately, in reduced form, by OppositeRows.at24. -/
def oppositeRest (d : Data) (p q : Nat) : Bool :=
  let n := short d
  let a := 4*q*d.scale^2 * ones n + p * rootSlope d 2
  let b := 4*q*d.scale * (rootTable d).opp
  digitsLE 24 a b && digitsLE (n-25) (a / place 25) (b / place 25)

structure OppositeRows (d : Data) (p q : Nat) : Prop where
  inRange : 24 < short d
  rest : oppositeRest d p q = true
  intercept : d.scale ≤ digit (rootTable d).opp 24
  positive : 0 < Nat.gcd (oppositeNum d) (oppositeDen d)
  at24 :
    (oppositeDen d / Nat.gcd (oppositeNum d) (oppositeDen d))*p ≤
    (oppositeNum d / Nat.gcd (oppositeNum d) (oppositeDen d))*q

structure FrontChecks (d : Data) (up : Bool) (p q : Nat) : Prop where
  room : roomOK d p q = true
  same : frontOK d up p q 0 = true
  perp : frontOK d up p q 1 = true
  opposite : frontOK d up p q 2 = true
  rung : rungOK d up p q = true

structure RootChecks (d : Data) (up : Bool) (p q : Nat) : Prop where
  same : rootOK d up p q 0 = true
  perp : rootOK d up p q 1 = true
  opposite : if up then OppositeRows d p q else rootOK d false p q 2 = true
  masses : totalsOK d = true

/-- Exact fraction slacks for the elementary certificate at x=39/323.
The ordered numerators use denominators 8075, 1615, 2608225, 1,
1615, 2608225, 1700 and 274550 in the note. -/
def handChecks : Bool :=
  let n := 39
  let d := 323
  -- The constants A,P,r,U,V,T,W are scaled here by 100.
  let a := 420
  let p := 800
  let r := 40
  let u := 460
  let v := 560
  let t := 48
  let w := 475
  decide (
    100*d*(a-100) ≥ n*((400+r)*a+100*p) ∧
    d*(p-400) ≥ n*(4*a+2*p) ∧
    100*d^2*r ≥ 100^2*d*n+n^2*(400+r)*a ∧
    100*d*(u-100-t) = n*((400+r)*u+100*v) ∧
    d*(v-200) ≥ n*(4*u+2*v) ∧
    100*d^2*t ≥ 100*d*n*(100+t)+n^2*(400+r)*u ∧
    100*d*(w-100-2*t) ≥ n*(400+2*r)*w ∧
    2*n*(100*d*(100+2*t)+n*(300+2*r)*w)*274550 =
      (274550-107)*100^2*d^2)

/-- Lower front values on the five axial sections from -2 through 2. -/
def handLocal (t : Nat) : Normal :=
  match t with
  | 0 => ⟨6871,1007,300⟩
  | 1 => ⟨1019,321,157⟩
  | 2 => ⟨160,77,49⟩
  | _ => ⟨0,0,0⟩

def handRung (t : Nat) : Nat :=
  match t with
  | 1 => 236
  | 2 => 74
  | _ => 0

def handLocalOK : Bool :=
  (List.range 3).all fun t =>
    let prev := if t == 0 then 1 else t-1
    let h := handLocal t
    let g := handRung t
    let normals := (List.range 3).all fun i =>
      let nb := (handLocal prev).atDir i + (handLocal (t+1)).atDir i +
        h.atDir (i+1) + h.atDir (i+3)
      let source := if (t == 0) && (i == 0) then 64*50000 else 0
      decide (504*h.atDir i ≤ source+65*nb+64*g)
    normals && ((t == 0) || decide (8*g ≤
      handRung prev + handRung (t+1) + h.same + 2*h.perp + h.opp))

/-- Scalar checks for the hand certificate above one half. n/d is beta/4,
and a,b,r,t have scale s. The last comparison includes the open-square loss. -/
def handMassChecks : Bool :=
  let n : Nat := 2933300000
  let d : Nat := 23458086661
  let s : Nat := 100000
  let a := 29333
  let b := 1671
  let r := 19314
  let t := 92000
  decide (
    4*n = 11733200000 ∧ d ≤ 8*n ∧ 5000*(4*n) ≤ 2511*d ∧
    r = 2*((handLocal 0).same+2*(handLocal 0).perp+(handLocal 0).opp+2*handRung 1) ∧
    a*s*d = n*(s^2+4*a*s+4*b*s+a*(a+4*b)) ∧
    n*(2*b+a-r) ≤ b*d ∧
    (s^2+t^2)*n*(d-2*n) + 4*n^2*(s+t)*(t-r) < (d-4*n)*t*s*(d-2*n) ∧
    (handLocal 0).perp ≤ (handLocal 1).same+handRung 1 ∧
    2693*(8*50000-2*(handLocal 0).same) < 20000*(50000+2*(handLocal 0).perp) ∧
    1488*20000^5 < 10000*(2693*20000^4+5*2693^3*20000^2+44*2693^5) ∧
    (s-a)^2 = 2*a*85120+174969 ∧ (s-a)^2 = 4993824889 ∧
    46*22+2 ≤ 1024 ∧
    (28*2^40+4096*1026*2^22)*4993824889 < 174969*2^22*2^40)

/-- Pointwise comparison of the two child tables used in the lower test. -/
def orderedFront : Bool :=
  eachLE (short lowerData) false (front lowerData).same (front barrierData).same &&
  eachLE (short lowerData) false (front lowerData).perp (front barrierData).perp &&
  eachLE (short lowerData) false (front lowerData).opp (front barrierData).opp &&
  eachLE (short lowerData) false (rungTable lowerData) (rungTable barrierData)

def smallBarrier : Bool :=
  decide (5*normalMass barrierData < 2*barrierData.scale ∧
    10*rungMass barrierData < barrierData.scale ∧ 125*hiNum < 63*hiDen)

structure FiniteBudget : Prop where
  cutoff : 46*44+2 ≤ lengthCut
  tail : 2*2511^46 < 2550^46
  size : 2*layer+4 < side
  errSmall : errNum < errDen

theorem finiteBudget : FiniteBudget where
  cutoff := by decide +kernel
  tail := by decide +kernel
  size := by decide +kernel
  errSmall := by decide +kernel

theorem handEdge : handChecks = true := by decide +kernel

theorem handMassEdge : handLocalOK = true ∧ handMassChecks = true := by decide +kernel

private theorem upperFront : FrontChecks upperData true edgeNum edgeDen where
  room := by decide +kernel
  same := by decide +kernel
  perp := by decide +kernel
  opposite := by decide +kernel
  rung := by decide +kernel

private theorem upperRoot : RootChecks upperData true edgeNum edgeDen where
  same := by decide +kernel
  perp := by decide +kernel
  opposite := by
    change OppositeRows upperData edgeNum edgeDen
    exact ⟨by decide +kernel, by decide +kernel, by decide +kernel,
      by decide +kernel, by decide +kernel⟩
  masses := by decide +kernel

theorem limitingValues :
    rawNum / divisor = edgeNum ∧ rawDen / divisor = edgeDen ∧
      0 < divisor ∧ rawNum = divisor*edgeNum ∧ rawDen = divisor*edgeDen := by
  decide +kernel

structure IntegerCertificate (p q : Nat) : Prop where
  frontRows : FrontChecks upperData true p q
  rootRows : RootChecks upperData true p q
  denominator : 0 < q
  betaCap : 5000*p ≤ 2511*q
  actualPeriod : upperData.period = lengthCut
  finiteBudgetOK : FiniteBudget
  strict : upperStrict upperData p q

theorem bigBlock_edge : IntegerCertificate edgeNum edgeDen where
  frontRows := upperFront
  rootRows := upperRoot
  denominator := by decide +kernel
  betaCap := by decide +kernel
  actualPeriod := rfl
  finiteBudgetOK := finiteBudget
  strict := by unfold upperStrict; decide +kernel

theorem bigBlock_fixed_max {p q : Nat} (hc : IntegerCertificate p q) :
    edgeDen*p ≤ edgeNum*q := by
  have rows : OppositeRows upperData p q := hc.rootRows.opposite
  have h : (rawDen / divisor)*p ≤ (rawNum / divisor)*q := rows.at24
  simpa only [limitingValues.1, limitingValues.2.1] using h

private theorem lowerFront : FrontChecks lowerData false hiNum hiDen where
  room := by decide +kernel
  same := by decide +kernel
  perp := by decide +kernel
  opposite := by decide +kernel
  rung := by decide +kernel

private theorem lowerRoot : RootChecks lowerData false hiNum hiDen where
  same := by decide +kernel
  perp := by decide +kernel
  opposite := by
    change rootOK lowerData false hiNum hiDen 2 = true
    decide +kernel
  masses := by decide +kernel

private theorem barrierFront : FrontChecks barrierData true hiNum hiDen where
  room := by decide +kernel
  same := by decide +kernel
  perp := by decide +kernel
  opposite := by decide +kernel
  rung := by decide +kernel

structure Obstruction : Prop where
  lowerFrontRows : FrontChecks lowerData false hiNum hiDen
  lowerRootRows : RootChecks lowerData false hiNum hiDen
  barrierRows : FrontChecks barrierData true hiNum hiDen
  matchingPeriod : lowerData.period = barrierData.period
  matchingScale : lowerData.scale = barrierData.scale
  ordered : orderedFront = true
  small : smallBarrier = true
  betaCap : 5000*hiNum ≤ 2511*hiDen
  bulkBelowTwo : bulkNum lowerData hiNum < 2*bulkDen lowerData hiDen
  strict : lowerStrict lowerData hiNum hiDen
  bracket : edgeNum*hiDen < hiNum*edgeDen ∧
    10^12 * (hiNum*edgeDen - edgeNum*hiDen) < 2*edgeDen*hiDen

theorem bigBlock_policy_ceiling : Obstruction where
  lowerFrontRows := lowerFront
  lowerRootRows := lowerRoot
  barrierRows := barrierFront
  matchingPeriod := rfl
  matchingScale := rfl
  ordered := by decide +kernel
  small := by decide +kernel
  betaCap := by decide +kernel
  bulkBelowTwo := by decide +kernel
  strict := by unfold lowerStrict; decide +kernel
  bracket := by decide +kernel

end StrongEdge.BigBlock

#print axioms StrongEdge.BigBlock.handEdge
#print axioms StrongEdge.BigBlock.handMassEdge
#print axioms StrongEdge.BigBlock.bigBlock_edge
#print axioms StrongEdge.BigBlock.bigBlock_fixed_max
#print axioms StrongEdge.BigBlock.bigBlock_policy_ceiling
