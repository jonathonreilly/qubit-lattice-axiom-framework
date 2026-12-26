import Init

/-!
Exact integer certificate for the 3×3 vertex square in four dimensions.
Carbon, row 1845, supplied the forests, weights and event choices. Indices
are zero-based, in Carbon's lexicographic order of pairs of endpoints.

The public results are square3x3_417, square3x3_endpoint and
square3x3_maximal. The final theorem concerns these fixed data. The
analytic passage from the integer inequalities to the Wilson block
coefficient is Lemma 5.0 and row 1848. It is a separate hand argument.
-/

namespace StrongEdge.Square3x3

set_option maxRecDepth 8192
set_option maxHeartbeats 0

def blockCount : Nat := 60
def eventCount : Nat := 232
def forestCount : Nat := 122
def scale : Nat := 1000000
def maxNum : Nat := 23563772
def maxDen : Nat := 56507365

/-- Coordinates are digits x+2, y+2, z+2, t+2 in base eight.
Axis zero changes the last digit. The sites used in these finite
checks and their neighbours have digits from zero through six. An edge code is four times its lower site plus its axis. -/
def stride (d : Nat) : Nat := 8 ^ d

def edge (p d : Nat) : Nat := 4 * p + d

def squareSites : List Nat :=
  (List.range 3).flatMap fun x =>
    (List.range 3).map fun y => ((x + 2) * 8 + (y + 2)) * 64 + 18

def dirs : List Nat := [0, 1, 2, 3]

def star (p : Nat) : List Nat :=
  dirs.flatMap fun d => [edge p d, edge (p - stride d) d]

def inBlock (e : Nat) : Bool :=
  let p := e / 4
  squareSites.contains p || squareSites.contains (p + stride (e % 4))

/-- For each transverse axis, visit the positive and negative plaquette.
Emit the other three sides of each, once per incidence. -/
def coedges (e : Nat) : List Nat :=
  let p := e / 4
  let d := e % 4
  dirs.flatMap fun t =>
    if t == d then [] else
      let a := stride d
      let b := stride t
      let lo := p - b
      [edge (p + b) d, edge p t, edge (p + a) t,
       edge lo d, edge lo t, edge (lo + a) t]

def indexD {α : Type} (fallback : α) : List α → Nat → α
  | [], _ => fallback
  | x :: _, 0 => x
  | _ :: xs, k + 1 => indexD fallback xs k

/-- Pages keep both index traversals short during kernel reduction. -/
def pageAt {α : Type} (fallback : α) (pages : List (List α)) (i : Nat) : α :=
  indexD fallback (indexD [] pages (i / 16)) (i % 16)

structure BlockLink where
  code : Nat
  inside : List Nat
  outside : List Nat
  deriving Inhabited

structure EventLink where
  code : Nat
  inside : List Nat
  deriving Inhabited

-- Each row stores block or event indices in the order of coedges.

private def blockPages : List (List BlockLink) := [
  [
    ⟨2635, [6, 5, 7, 4, 1, 8, 3], [9, 6, 5, 4, 10, 7, 3, 2, 8, 1, 0]⟩,
    ⟨2891, [12, 11, 13, 10, 2, 14, 0, 8], [18, 15, 14, 13, 19, 16, 12, 11, 17, 8]⟩,
    ⟨3147, [18, 17, 19, 16, 20, 1, 14], [27, 24, 23, 22, 28, 25, 21, 20, 29, 26, 17]⟩,
    ⟨4426, [6, 5, 7, 4, 22, 9, 0], [37, 34, 33, 32, 38, 35, 31, 30, 36, 0, 1]⟩,
    ⟨4649, [6, 5, 10, 8, 3, 23, 9, 0], [44, 41, 40, 39, 42, 30, 31, 43, 2, 3]⟩,
    ⟨4676, [7, 4, 11, 8, 3, 24, 9, 0], [51, 45, 39, 40, 46, 32, 33, 47, 4, 5]⟩,
    ⟨4680, [7, 4, 12, 8, 3, 25, 9, 0], [52, 48, 41, 44, 49, 34, 37, 50, 6, 9]⟩,
    ⟨4681, [6, 5, 13, 8, 3, 26, 9, 0], [48, 52, 45, 51, 53, 35, 38, 54, 7, 10]⟩,
    ⟨4682, [6, 12, 5, 11, 7, 13, 4, 10, 27, 9, 15, 0, 1], [49, 46, 53, 42, 8]⟩,
    ⟨4683, [6, 25, 5, 24, 7, 26, 4, 23, 15, 8, 27, 3, 22], [50, 47, 54, 43, 36]⟩,
    ⟨4905, [12, 11, 16, 14, 4, 8, 29, 15, 1], [60, 57, 56, 55, 58, 42, 59, 11, 12]⟩,
    ⟨4932, [13, 10, 17, 14, 5, 8, 30, 15, 1], [67, 61, 55, 56, 62, 46, 63, 13, 14]⟩,
    ⟨4936, [13, 10, 18, 14, 6, 8, 31, 15, 1], [68, 64, 57, 60, 65, 49, 66, 15, 18]⟩,
    ⟨4937, [12, 11, 19, 14, 7, 8, 32, 15, 1], [64, 68, 61, 67, 69, 53, 70, 16, 19]⟩,
    ⟨4938, [12, 18, 11, 17, 13, 19, 10, 16, 33, 15, 21, 1, 2], [65, 62, 69, 58, 17]⟩,
    ⟨4939, [12, 31, 11, 30, 13, 32, 10, 29, 21, 14, 33, 9, 8, 27], [66, 63, 70, 59]⟩
  ],
  [
    ⟨5161, [18, 17, 20, 10, 14, 35, 21, 2], [76, 73, 72, 71, 87, 74, 58, 75, 20, 21]⟩,
    ⟨5188, [19, 16, 20, 11, 14, 36, 21, 2], [83, 77, 71, 72, 88, 78, 62, 79, 22, 23]⟩,
    ⟨5192, [19, 16, 20, 12, 14, 37, 21, 2], [84, 80, 73, 76, 89, 81, 65, 82, 24, 27]⟩,
    ⟨5193, [18, 17, 20, 13, 14, 38, 21, 2], [80, 84, 77, 83, 90, 85, 69, 86, 25, 28]⟩,
    ⟨5194, [18, 17, 19, 16, 39, 21, 2], [81, 89, 78, 88, 85, 90, 74, 87, 91, 26, 29]⟩,
    ⟨5195, [18, 37, 17, 36, 19, 38, 16, 35, 20, 39, 15, 14, 33], [82, 79, 86, 75, 91]⟩,
    ⟨6474, [25, 24, 26, 23, 41, 28, 3, 9], [99, 96, 95, 94, 100, 97, 93, 92, 98, 36]⟩,
    ⟨6697, [25, 24, 29, 27, 22, 42, 28, 4, 9], [106, 103, 102, 101, 104, 92, 93, 105, 43]⟩,
    ⟨6724, [26, 23, 30, 27, 22, 43, 28, 5, 9], [113, 107, 101, 102, 108, 94, 95, 109, 47]⟩,
    ⟨6728, [26, 23, 31, 27, 22, 44, 28, 6, 9], [114, 110, 103, 106, 111, 96, 99, 112, 50]⟩,
    ⟨6729, [25, 24, 32, 27, 22, 45, 28, 7, 9], [110, 114, 107, 113, 115, 97, 100, 116, 54]⟩,
    ⟨6730, [25, 31, 24, 30, 26, 32, 23, 29, 46, 28, 34, 8, 9, 15], [111, 108, 115, 104]⟩,
    ⟨6731, [25, 44, 24, 43, 26, 45, 23, 42, 34, 27, 46, 22, 41], [112, 109, 116, 105, 98]⟩,
    ⟨6953, [31, 30, 35, 33, 23, 27, 48, 34, 10, 15], [122, 119, 118, 117, 120, 104, 121, 59]⟩,
    ⟨6980, [32, 29, 36, 33, 24, 27, 49, 34, 11, 15], [129, 123, 117, 118, 124, 108, 125, 63]⟩,
    ⟨6984, [32, 29, 37, 33, 25, 27, 50, 34, 12, 15], [130, 126, 119, 122, 127, 111, 128, 66]⟩
  ],
  [
    ⟨6985, [31, 30, 38, 33, 26, 27, 51, 34, 13, 15], [126, 130, 123, 129, 131, 115, 132, 70]⟩,
    ⟨6986, [31, 37, 30, 36, 32, 38, 29, 35, 52, 34, 40, 14, 15, 21], [127, 124, 131, 120]⟩,
    ⟨6987, [31, 50, 30, 49, 32, 51, 29, 48, 40, 33, 52, 28, 27, 46], [128, 125, 132, 121]⟩,
    ⟨7209, [37, 36, 39, 29, 33, 54, 40, 16, 21], [138, 135, 134, 133, 149, 136, 120, 137, 75]⟩,
    ⟨7236, [38, 35, 39, 30, 33, 55, 40, 17, 21], [145, 139, 133, 134, 150, 140, 124, 141, 79]⟩,
    ⟨7240, [38, 35, 39, 31, 33, 56, 40, 18, 21], [146, 142, 135, 138, 151, 143, 127, 144, 82]⟩,
    ⟨7241, [37, 36, 39, 32, 33, 57, 40, 19, 21], [142, 146, 139, 145, 152, 147, 131, 148, 86]⟩,
    ⟨7242, [37, 36, 38, 35, 58, 40, 20, 21], [143, 151, 140, 150, 147, 152, 136, 149, 153, 91]⟩,
    ⟨7243, [37, 56, 36, 55, 38, 57, 35, 54, 39, 58, 34, 33, 52], [144, 141, 148, 137, 153]⟩,
    ⟨8522, [44, 43, 45, 42, 47, 22, 28], [161, 158, 157, 156, 162, 159, 155, 154, 216, 160, 98]⟩,
    ⟨8745, [44, 43, 48, 46, 41, 47, 23, 28], [168, 165, 164, 163, 166, 154, 155, 217, 167, 105]⟩,
    ⟨8772, [45, 42, 49, 46, 41, 47, 24, 28], [175, 169, 163, 164, 170, 156, 157, 218, 171, 109]⟩,
    ⟨8776, [45, 42, 50, 46, 41, 47, 25, 28], [176, 172, 165, 168, 173, 158, 161, 219, 174, 112]⟩,
    ⟨8777, [44, 43, 51, 46, 41, 47, 26, 28], [172, 176, 169, 175, 177, 159, 162, 220, 178, 116]⟩,
    ⟨8778, [44, 50, 43, 49, 45, 51, 42, 48, 47, 53, 27, 28, 34], [173, 170, 177, 166, 221]⟩,
    ⟨8779, [44, 43, 45, 42, 53, 46, 41], [174, 219, 171, 218, 178, 220, 167, 217, 221, 160, 216]⟩
  ],
  [
    ⟨9001, [50, 49, 54, 52, 42, 46, 53, 29, 34], [184, 181, 180, 179, 182, 166, 222, 183, 121]⟩,
    ⟨9028, [51, 48, 55, 52, 43, 46, 53, 30, 34], [191, 185, 179, 180, 186, 170, 223, 187, 125]⟩,
    ⟨9032, [51, 48, 56, 52, 44, 46, 53, 31, 34], [192, 188, 181, 184, 189, 173, 224, 190, 128]⟩,
    ⟨9033, [50, 49, 57, 52, 45, 46, 53, 32, 34], [188, 192, 185, 191, 193, 177, 225, 194, 132]⟩,
    ⟨9034, [50, 56, 49, 55, 51, 57, 48, 54, 53, 59, 33, 34, 40], [189, 186, 193, 182, 226]⟩,
    ⟨9035, [50, 49, 51, 48, 59, 52, 47, 46], [190, 224, 187, 223, 194, 225, 183, 222, 226, 221]⟩,
    ⟨9257, [56, 55, 58, 48, 52, 59, 35, 40], [200, 197, 196, 195, 211, 198, 182, 227, 199, 137]⟩,
    ⟨9284, [57, 54, 58, 49, 52, 59, 36, 40], [207, 201, 195, 196, 212, 202, 186, 228, 203, 141]⟩,
    ⟨9288, [57, 54, 58, 50, 52, 59, 37, 40], [208, 204, 197, 200, 213, 205, 189, 229, 206, 144]⟩,
    ⟨9289, [56, 55, 58, 51, 52, 59, 38, 40], [204, 208, 201, 207, 214, 209, 193, 230, 210, 148]⟩,
    ⟨9290, [56, 55, 57, 54, 59, 39, 40], [205, 213, 202, 212, 209, 214, 198, 211, 231, 215, 153]⟩,
    ⟨9291, [56, 55, 57, 54, 58, 53, 52], [206, 229, 203, 228, 210, 230, 199, 227, 215, 231, 226]⟩
  ]
]

private def eventPages : List (List EventLink) := [
  [
    ⟨2378, [3, 0]⟩,
    ⟨2379, [0, 3]⟩,
    ⟨2601, [4, 0]⟩,
    ⟨2603, [0, 4]⟩,
    ⟨2628, [5, 0]⟩,
    ⟨2631, [0, 5]⟩,
    ⟨2632, [6, 0]⟩,
    ⟨2633, [7, 0]⟩,
    ⟨2634, [8, 0, 1]⟩,
    ⟨2639, [0, 6]⟩,
    ⟨2667, [0, 7]⟩,
    ⟨2857, [10, 1]⟩,
    ⟨2859, [1, 10]⟩,
    ⟨2884, [11, 1]⟩,
    ⟨2887, [1, 11]⟩,
    ⟨2888, [12, 1]⟩
  ],
  [
    ⟨2889, [13, 1]⟩,
    ⟨2890, [14, 1, 2]⟩,
    ⟨2895, [1, 12]⟩,
    ⟨2923, [1, 13]⟩,
    ⟨3113, [16, 2]⟩,
    ⟨3115, [2, 16]⟩,
    ⟨3140, [17, 2]⟩,
    ⟨3143, [2, 17]⟩,
    ⟨3144, [18, 2]⟩,
    ⟨3145, [19, 2]⟩,
    ⟨3146, [20, 2]⟩,
    ⟨3151, [2, 18]⟩,
    ⟨3179, [2, 19]⟩,
    ⟨3403, [2, 20]⟩,
    ⟨4393, [4, 3]⟩,
    ⟨4394, [3, 4]⟩
  ],
  [
    ⟨4420, [5, 3]⟩,
    ⟨4422, [3, 5]⟩,
    ⟨4424, [6, 3]⟩,
    ⟨4425, [7, 3]⟩,
    ⟨4427, [9, 3, 22]⟩,
    ⟨4430, [3, 6]⟩,
    ⟨4458, [3, 7]⟩,
    ⟨4644, [5, 4]⟩,
    ⟨4645, [4, 5]⟩,
    ⟨4648, [6, 4]⟩,
    ⟨4650, [8, 4, 10]⟩,
    ⟨4651, [9, 4, 23]⟩,
    ⟨4653, [4, 6]⟩,
    ⟨4677, [7, 5]⟩,
    ⟨4678, [8, 5, 11]⟩,
    ⟨4679, [9, 5, 24]⟩
  ],
  [
    ⟨4685, [7, 6]⟩,
    ⟨4686, [8, 6, 12]⟩,
    ⟨4687, [9, 6, 25]⟩,
    ⟨4708, [5, 7]⟩,
    ⟨4712, [6, 7]⟩,
    ⟨4714, [8, 7, 13]⟩,
    ⟨4715, [9, 7, 26]⟩,
    ⟨4900, [11, 10]⟩,
    ⟨4901, [10, 11]⟩,
    ⟨4904, [12, 10]⟩,
    ⟨4906, [14, 10, 16]⟩,
    ⟨4907, [15, 10, 29]⟩,
    ⟨4909, [10, 12]⟩,
    ⟨4933, [13, 11]⟩,
    ⟨4934, [14, 11, 17]⟩,
    ⟨4935, [15, 11, 30]⟩
  ],
  [
    ⟨4941, [13, 12]⟩,
    ⟨4942, [14, 12, 18]⟩,
    ⟨4943, [15, 12, 31]⟩,
    ⟨4964, [11, 13]⟩,
    ⟨4968, [12, 13]⟩,
    ⟨4970, [14, 13, 19]⟩,
    ⟨4971, [15, 13, 32]⟩,
    ⟨5156, [17, 16]⟩,
    ⟨5157, [16, 17]⟩,
    ⟨5160, [18, 16]⟩,
    ⟨5162, [20, 16]⟩,
    ⟨5163, [21, 16, 35]⟩,
    ⟨5165, [16, 18]⟩,
    ⟨5189, [19, 17]⟩,
    ⟨5190, [20, 17]⟩,
    ⟨5191, [21, 17, 36]⟩
  ],
  [
    ⟨5197, [19, 18]⟩,
    ⟨5198, [20, 18]⟩,
    ⟨5199, [21, 18, 37]⟩,
    ⟨5220, [17, 19]⟩,
    ⟨5224, [18, 19]⟩,
    ⟨5226, [20, 19]⟩,
    ⟨5227, [21, 19, 38]⟩,
    ⟨5417, [16, 20]⟩,
    ⟨5444, [17, 20]⟩,
    ⟨5448, [18, 20]⟩,
    ⟨5449, [19, 20]⟩,
    ⟨5451, [21, 20, 39]⟩,
    ⟨6441, [23, 22]⟩,
    ⟨6442, [22, 23]⟩,
    ⟨6468, [24, 22]⟩,
    ⟨6470, [22, 24]⟩
  ],
  [
    ⟨6472, [25, 22]⟩,
    ⟨6473, [26, 22]⟩,
    ⟨6475, [28, 22, 41]⟩,
    ⟨6478, [22, 25]⟩,
    ⟨6506, [22, 26]⟩,
    ⟨6692, [24, 23]⟩,
    ⟨6693, [23, 24]⟩,
    ⟨6696, [25, 23]⟩,
    ⟨6698, [27, 23, 29]⟩,
    ⟨6699, [28, 23, 42]⟩,
    ⟨6701, [23, 25]⟩,
    ⟨6725, [26, 24]⟩,
    ⟨6726, [27, 24, 30]⟩,
    ⟨6727, [28, 24, 43]⟩,
    ⟨6733, [26, 25]⟩,
    ⟨6734, [27, 25, 31]⟩
  ],
  [
    ⟨6735, [28, 25, 44]⟩,
    ⟨6756, [24, 26]⟩,
    ⟨6760, [25, 26]⟩,
    ⟨6762, [27, 26, 32]⟩,
    ⟨6763, [28, 26, 45]⟩,
    ⟨6948, [30, 29]⟩,
    ⟨6949, [29, 30]⟩,
    ⟨6952, [31, 29]⟩,
    ⟨6954, [33, 29, 35]⟩,
    ⟨6955, [34, 29, 48]⟩,
    ⟨6957, [29, 31]⟩,
    ⟨6981, [32, 30]⟩,
    ⟨6982, [33, 30, 36]⟩,
    ⟨6983, [34, 30, 49]⟩,
    ⟨6989, [32, 31]⟩,
    ⟨6990, [33, 31, 37]⟩
  ],
  [
    ⟨6991, [34, 31, 50]⟩,
    ⟨7012, [30, 32]⟩,
    ⟨7016, [31, 32]⟩,
    ⟨7018, [33, 32, 38]⟩,
    ⟨7019, [34, 32, 51]⟩,
    ⟨7204, [36, 35]⟩,
    ⟨7205, [35, 36]⟩,
    ⟨7208, [37, 35]⟩,
    ⟨7210, [39, 35]⟩,
    ⟨7211, [40, 35, 54]⟩,
    ⟨7213, [35, 37]⟩,
    ⟨7237, [38, 36]⟩,
    ⟨7238, [39, 36]⟩,
    ⟨7239, [40, 36, 55]⟩,
    ⟨7245, [38, 37]⟩,
    ⟨7246, [39, 37]⟩
  ],
  [
    ⟨7247, [40, 37, 56]⟩,
    ⟨7268, [36, 38]⟩,
    ⟨7272, [37, 38]⟩,
    ⟨7274, [39, 38]⟩,
    ⟨7275, [40, 38, 57]⟩,
    ⟨7465, [35, 39]⟩,
    ⟨7492, [36, 39]⟩,
    ⟨7496, [37, 39]⟩,
    ⟨7497, [38, 39]⟩,
    ⟨7499, [40, 39, 58]⟩,
    ⟨8489, [42, 41]⟩,
    ⟨8490, [41, 42]⟩,
    ⟨8516, [43, 41]⟩,
    ⟨8518, [41, 43]⟩,
    ⟨8520, [44, 41]⟩,
    ⟨8521, [45, 41]⟩
  ],
  [
    ⟨8523, [47, 41]⟩,
    ⟨8526, [41, 44]⟩,
    ⟨8554, [41, 45]⟩,
    ⟨8740, [43, 42]⟩,
    ⟨8741, [42, 43]⟩,
    ⟨8744, [44, 42]⟩,
    ⟨8746, [46, 42, 48]⟩,
    ⟨8747, [47, 42]⟩,
    ⟨8749, [42, 44]⟩,
    ⟨8773, [45, 43]⟩,
    ⟨8774, [46, 43, 49]⟩,
    ⟨8775, [47, 43]⟩,
    ⟨8781, [45, 44]⟩,
    ⟨8782, [46, 44, 50]⟩,
    ⟨8783, [47, 44]⟩,
    ⟨8804, [43, 45]⟩
  ],
  [
    ⟨8808, [44, 45]⟩,
    ⟨8810, [46, 45, 51]⟩,
    ⟨8811, [47, 45]⟩,
    ⟨8996, [49, 48]⟩,
    ⟨8997, [48, 49]⟩,
    ⟨9000, [50, 48]⟩,
    ⟨9002, [52, 48, 54]⟩,
    ⟨9003, [53, 48]⟩,
    ⟨9005, [48, 50]⟩,
    ⟨9029, [51, 49]⟩,
    ⟨9030, [52, 49, 55]⟩,
    ⟨9031, [53, 49]⟩,
    ⟨9037, [51, 50]⟩,
    ⟨9038, [52, 50, 56]⟩,
    ⟨9039, [53, 50]⟩,
    ⟨9060, [49, 51]⟩
  ],
  [
    ⟨9064, [50, 51]⟩,
    ⟨9066, [52, 51, 57]⟩,
    ⟨9067, [53, 51]⟩,
    ⟨9252, [55, 54]⟩,
    ⟨9253, [54, 55]⟩,
    ⟨9256, [56, 54]⟩,
    ⟨9258, [58, 54]⟩,
    ⟨9259, [59, 54]⟩,
    ⟨9261, [54, 56]⟩,
    ⟨9285, [57, 55]⟩,
    ⟨9286, [58, 55]⟩,
    ⟨9287, [59, 55]⟩,
    ⟨9293, [57, 56]⟩,
    ⟨9294, [58, 56]⟩,
    ⟨9295, [59, 56]⟩,
    ⟨9316, [55, 57]⟩
  ],
  [
    ⟨9320, [56, 57]⟩,
    ⟨9322, [58, 57]⟩,
    ⟨9323, [59, 57]⟩,
    ⟨9513, [54, 58]⟩,
    ⟨9540, [55, 58]⟩,
    ⟨9544, [56, 58]⟩,
    ⟨9545, [57, 58]⟩,
    ⟨9547, [59, 58]⟩,
    ⟨10570, [41, 47]⟩,
    ⟨10793, [42, 47]⟩,
    ⟨10820, [43, 47]⟩,
    ⟨10824, [44, 47]⟩,
    ⟨10825, [45, 47]⟩,
    ⟨10826, [46, 47, 53]⟩,
    ⟨11049, [48, 53]⟩,
    ⟨11076, [49, 53]⟩
  ],
  [
    ⟨11080, [50, 53]⟩,
    ⟨11081, [51, 53]⟩,
    ⟨11082, [52, 53, 59]⟩,
    ⟨11305, [54, 59]⟩,
    ⟨11332, [55, 59]⟩,
    ⟨11336, [56, 59]⟩,
    ⟨11337, [57, 59]⟩,
    ⟨11338, [58, 59]⟩
  ]
]

def blockLink (i : Nat) : BlockLink := pageAt default blockPages i
def eventLink (j : Nat) : EventLink := pageAt default eventPages j

def below (i n : Nat) : Bool := Nat.ble (i + 1) n

def coversSquare : Bool :=
  let codes := (List.range blockCount).map fun i => (blockLink i).code
  squareSites.all fun p => (star p).all fun e => codes.contains e

def blockOK (i : Nat) : Bool :=
  let b := blockLink i
  let neighbours := coedges b.code
  inBlock b.code &&
    (i == 0 || below (blockLink (i - 1)).code b.code) &&
    b.inside.all (fun r => below r blockCount) &&
    b.outside.all (fun j => below j eventCount) &&
    (b.inside.map (fun r => (blockLink r).code) == neighbours.filter inBlock) &&
    (b.outside.map (fun j => (eventLink j).code) == neighbours.filter (fun e => !(inBlock e)))

def eventOK (j : Nat) : Bool :=
  let e := eventLink j
  !(inBlock e.code) && !(e.inside.isEmpty) &&
    (j == 0 || below (eventLink (j - 1)).code e.code) &&
    e.inside.all (fun i => below i blockCount) &&
    (e.inside.map (fun i => (blockLink i).code) == (coedges e.code).filter inBlock)

/-- A finite conjunction in descending index order. Prefix proofs can
be reused by name without reducing any earlier row again. -/
def AllBelow (P : Nat → Prop) : Nat → Prop
  | 0 => True
  | n + 1 => P n ∧ AllBelow P n

private theorem fromBelow {P : Nat → Prop} (n : Nat) :
    AllBelow P n → ∀ i : Nat, i < n → P i := by
  induction n with
  | zero =>
    intro _ i hi
    exact (Nat.not_lt_zero i hi).elim
  | succ n ih =>
    intro hs i hi
    rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with hlt | rfl
    · exact ih hs.2 i hlt
    · exact hs.1

structure Geometry : Prop where
  covers : coversSquare = true
  blockRows : ∀ i, i < blockCount → blockOK i = true
  eventRows : ∀ j, j < eventCount → eventOK j = true

private theorem blockPrefix008 : AllBelow (fun i => blockOK i = true) 8 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, True.intro⟩
private theorem blockPrefix016 : AllBelow (fun i => blockOK i = true) 16 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, blockPrefix008⟩
private theorem blockPrefix024 : AllBelow (fun i => blockOK i = true) 24 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, blockPrefix016⟩
private theorem blockPrefix032 : AllBelow (fun i => blockOK i = true) 32 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, blockPrefix024⟩
private theorem blockPrefix040 : AllBelow (fun i => blockOK i = true) 40 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, blockPrefix032⟩
private theorem blockPrefix048 : AllBelow (fun i => blockOK i = true) 48 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, blockPrefix040⟩
private theorem blockPrefix056 : AllBelow (fun i => blockOK i = true) 56 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, blockPrefix048⟩
private theorem blockPrefix060 : AllBelow (fun i => blockOK i = true) 60 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, blockPrefix056⟩

private theorem eventPrefix008 : AllBelow (fun j => eventOK j = true) 8 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, True.intro⟩
private theorem eventPrefix016 : AllBelow (fun j => eventOK j = true) 16 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix008⟩
private theorem eventPrefix024 : AllBelow (fun j => eventOK j = true) 24 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix016⟩
private theorem eventPrefix032 : AllBelow (fun j => eventOK j = true) 32 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix024⟩
private theorem eventPrefix040 : AllBelow (fun j => eventOK j = true) 40 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix032⟩
private theorem eventPrefix048 : AllBelow (fun j => eventOK j = true) 48 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix040⟩
private theorem eventPrefix056 : AllBelow (fun j => eventOK j = true) 56 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix048⟩
private theorem eventPrefix064 : AllBelow (fun j => eventOK j = true) 64 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix056⟩
private theorem eventPrefix072 : AllBelow (fun j => eventOK j = true) 72 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix064⟩
private theorem eventPrefix080 : AllBelow (fun j => eventOK j = true) 80 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix072⟩
private theorem eventPrefix088 : AllBelow (fun j => eventOK j = true) 88 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix080⟩
private theorem eventPrefix096 : AllBelow (fun j => eventOK j = true) 96 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix088⟩
private theorem eventPrefix104 : AllBelow (fun j => eventOK j = true) 104 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix096⟩
private theorem eventPrefix112 : AllBelow (fun j => eventOK j = true) 112 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix104⟩
private theorem eventPrefix120 : AllBelow (fun j => eventOK j = true) 120 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix112⟩
private theorem eventPrefix128 : AllBelow (fun j => eventOK j = true) 128 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix120⟩
private theorem eventPrefix136 : AllBelow (fun j => eventOK j = true) 136 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix128⟩
private theorem eventPrefix144 : AllBelow (fun j => eventOK j = true) 144 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix136⟩
private theorem eventPrefix152 : AllBelow (fun j => eventOK j = true) 152 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix144⟩
private theorem eventPrefix160 : AllBelow (fun j => eventOK j = true) 160 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix152⟩
private theorem eventPrefix168 : AllBelow (fun j => eventOK j = true) 168 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix160⟩
private theorem eventPrefix176 : AllBelow (fun j => eventOK j = true) 176 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix168⟩
private theorem eventPrefix184 : AllBelow (fun j => eventOK j = true) 184 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix176⟩
private theorem eventPrefix192 : AllBelow (fun j => eventOK j = true) 192 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix184⟩
private theorem eventPrefix200 : AllBelow (fun j => eventOK j = true) 200 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix192⟩
private theorem eventPrefix208 : AllBelow (fun j => eventOK j = true) 208 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix200⟩
private theorem eventPrefix216 : AllBelow (fun j => eventOK j = true) 216 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix208⟩
private theorem eventPrefix224 : AllBelow (fun j => eventOK j = true) 224 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix216⟩
private theorem eventPrefix232 : AllBelow (fun j => eventOK j = true) 232 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, eventPrefix224⟩

theorem geometryChecked : Geometry where
  covers := by decide +kernel
  blockRows := fromBelow blockCount blockPrefix060
  eventRows := fromBelow eventCount eventPrefix232

structure Witness where
  forest : List Nat
  weights : List Nat
  deriving Inhabited

/-- The unseen sites start as the nine square vertices. Each selected
edge attaches one unseen endpoint to an exterior or previously reached
site. A completed run gives a forest rooted at exterior vertices. -/
def grow : List Nat → List Nat → Bool
  | [], unseen => unseen.isEmpty
  | i :: rest, unseen =>
    if below i blockCount then
      let e := (blockLink i).code
      let u := e / 4
      let v := u + stride (e % 4)
      if unseen.contains u then
        if unseen.contains v then false else grow rest (unseen.erase u)
      else if unseen.contains v then grow rest (unseen.erase v)
      else false
    else false

-- Carbon's W is zero on the selected edges. Only their ordering changes.

private def w000 : Witness where
  forest := [0, 8, 9, 14, 27, 28, 33, 34, 52]
  weights := [
    0, 2932503, 3603461, 2319245, 2455111, 2455111, 2455111, 2455111, 0, 0,
    3733315, 3733315, 3733315, 3733315, 0, 4930859, 4393065, 4393065, 4393065, 4393065,
    4468006, 6611552, 2833708, 2994633, 2994633, 2994633, 2994633, 0, 0, 4040198,
    4040198, 4040198, 4040198, 0, 0, 5344438, 5344438, 5344438, 5344438, 5478488,
    6084897, 3291269, 3814403, 3814403, 3814403, 3814403, 5116232, 3886802, 4078447, 4078447,
    4078447, 4078447, 0, 4025554, 4375710, 4375710, 4375710, 4375710, 4416429, 3704798
  ]

private def w001 : Witness where
  forest := [1, 8, 9, 14, 27, 28, 33, 34, 40]
  weights := [
    2442450, 0, 3047855, 2718989, 2779245, 2779245, 2779245, 2779245, 0, 0,
    3268612, 3268612, 3268612, 3268612, 0, 4595927, 3917031, 3917031, 3917031, 3917031,
    3975091, 5692964, 2929188, 3078079, 3078079, 3078079, 3078079, 0, 0, 3931355,
    3931355, 3931355, 3931355, 0, 0, 4162049, 4162049, 4162049, 4162049, 4128621,
    0, 3473613, 4137185, 4137185, 4137185, 4137185, 5866408, 4249294, 5150653, 5150653,
    5150653, 5150653, 5961782, 5279051, 4336852, 4336852, 4336852, 4336852, 3694027, 4365477
  ]

private def w002 : Witness where
  forest := [2, 14, 8, 9, 15, 28, 33, 34, 40]
  weights := [
    2763873, 2509512, 0, 2836579, 2893268, 2893268, 2893268, 2893268, 0, 0,
    2928844, 2928844, 2928844, 2928844, 0, 0, 3210850, 3210850, 3210850, 3210850,
    3230625, 4709462, 3279642, 3844530, 3844530, 3844530, 3844530, 4974760, 0, 4030301,
    4030301, 4030301, 4030301, 0, 0, 3916082, 3916082, 3916082, 3916082, 3843537,
    0, 3651889, 4418148, 4418148, 4418148, 4418148, 6627393, 4485067, 5342335, 5342335,
    5342335, 5342335, 6069336, 5477549, 4345215, 4345215, 4345215, 4345215, 3671237, 4398494
  ]

private def w003 : Witness where
  forest := [2, 14, 8, 21, 33, 27, 34, 40, 46]
  weights := [
    3603461, 2932503, 0, 4468006, 4393065, 4393065, 4393065, 4393065, 0, 6611552,
    3733315, 3733315, 3733315, 3733315, 0, 4930859, 2455111, 2455111, 2455111, 2455111,
    2319245, 0, 5478488, 5344438, 5344438, 5344438, 5344438, 0, 6084897, 4040198,
    4040198, 4040198, 4040198, 0, 0, 2994633, 2994633, 2994633, 2994633, 2833708,
    0, 4416429, 4375710, 4375710, 4375710, 4375710, 0, 3704798, 4078447, 4078447,
    4078447, 4078447, 5116232, 4025554, 3814403, 3814403, 3814403, 3814403, 3291269, 3886802
  ]

private def w004 : Witness where
  forest := [4, 8, 9, 14, 15, 28, 33, 34, 40]
  weights := [
    2337747, 2800866, 3280233, 2371802, 0, 2472166, 2472166, 2714625, 0, 0,
    2718359, 2963217, 2963217, 3011237, 0, 0, 3778399, 3802879, 3802879, 3809984,
    3877249, 5104775, 3161583, 3488765, 3733624, 3733624, 3781643, 4899898, 0, 3976876,
    4025835, 4025835, 4040046, 0, 0, 4064457, 4071788, 4071788, 4074555, 4019884,
    0, 3624674, 4366959, 4391439, 4391439, 4398545, 6602364, 4466279, 5331533, 5338864,
    5338864, 5341631, 6080013, 5473774, 4371281, 4372728, 4372728, 4373387, 3702615, 4413875
  ]

private def w005 : Witness where
  forest := [4, 8, 9, 14, 27, 28, 33, 34, 40]
  weights := [
    2365599, 3111981, 3439146, 2339660, 0, 2468355, 2468355, 2710440, 0, 0,
    3418048, 3662529, 3662529, 3710474, 0, 4776345, 4029280, 4053722, 4053722, 4060817,
    4087082, 5802789, 2837229, 2761746, 3006227, 3006227, 3054172, 0, 0, 3951561,
    4000444, 4000444, 4014634, 0, 0, 4202853, 4210173, 4210173, 4212935, 4172337,
    0, 3454782, 4097515, 4121957, 4121957, 4129052, 5860604, 4238881, 5151970, 5159290,
    5159290, 5162052, 5970245, 5282050, 4346018, 4347462, 4347462, 4348120, 3703608, 4372013
  ]

private def w006 : Witness where
  forest := [4, 8, 9, 14, 27, 28, 33, 34, 52]
  weights := [
    2371802, 3161583, 3624674, 2337747, 0, 2472166, 2472166, 2714625, 0, 0,
    3488765, 3733624, 3733624, 3781643, 0, 4899898, 4366959, 4391439, 4391439, 4398545,
    4466279, 6602364, 2800866, 2718359, 2963217, 2963217, 3011237, 0, 0, 3976876,
    4025835, 4025835, 4040046, 0, 0, 5331533, 5338864, 5338864, 5341631, 5473774,
    6080013, 3280233, 3778399, 3802879, 3802879, 3809984, 5104775, 3877249, 4064457, 4071788,
    4071788, 4074555, 0, 4019884, 4371281, 4372728, 4372728, 4373387, 4413875, 3702615
  ]

private def w007 : Witness where
  forest := [5, 8, 9, 14, 15, 28, 33, 34, 40]
  weights := [
    2337747, 2800866, 3280233, 2371802, 2472166, 0, 2714625, 2472166, 0, 0,
    2963217, 2718359, 3011237, 2963217, 0, 0, 3802879, 3778399, 3809984, 3802879,
    3877249, 5104775, 3161583, 3733624, 3488765, 3781643, 3733624, 4899898, 0, 4025835,
    3976876, 4040046, 4025835, 0, 0, 4071788, 4064457, 4074555, 4071788, 4019884,
    0, 3624674, 4391439, 4366959, 4398545, 4391439, 6602364, 4466279, 5338864, 5331533,
    5341631, 5338864, 6080013, 5473774, 4372728, 4371281, 4373387, 4372728, 3702615, 4413875
  ]

private def w008 : Witness where
  forest := [5, 8, 9, 14, 27, 28, 33, 34, 40]
  weights := [
    2365599, 3111981, 3439146, 2339660, 2468355, 0, 2710440, 2468355, 0, 0,
    3662529, 3418048, 3710474, 3662529, 0, 4776345, 4053722, 4029280, 4060817, 4053722,
    4087082, 5802789, 2837229, 3006227, 2761746, 3054172, 3006227, 0, 0, 4000444,
    3951561, 4014634, 4000444, 0, 0, 4210173, 4202853, 4212935, 4210173, 4172337,
    0, 3454782, 4121957, 4097515, 4129052, 4121957, 5860604, 4238881, 5159290, 5151970,
    5162052, 5159290, 5970245, 5282050, 4347462, 4346018, 4348120, 4347462, 3703608, 4372013
  ]

private def w009 : Witness where
  forest := [5, 8, 9, 14, 27, 28, 33, 34, 52]
  weights := [
    2371802, 3161583, 3624674, 2337747, 2472166, 0, 2714625, 2472166, 0, 0,
    3733624, 3488765, 3781643, 3733624, 0, 4899898, 4391439, 4366959, 4398545, 4391439,
    4466279, 6602364, 2800866, 2963217, 2718359, 3011237, 2963217, 0, 0, 4025835,
    3976876, 4040046, 4025835, 0, 0, 5338864, 5331533, 5341631, 5338864, 5473774,
    6080013, 3280233, 3802879, 3778399, 3809984, 3802879, 5104775, 3877249, 4071788, 4064457,
    4074555, 4071788, 0, 4019884, 4372728, 4371281, 4373387, 4372728, 4413875, 3702615
  ]

private def w010 : Witness where
  forest := [6, 8, 9, 14, 15, 28, 33, 34, 40]
  weights := [
    2337747, 2800866, 3280233, 2371802, 2472166, 2714625, 0, 2472166, 0, 0,
    2963217, 3011237, 2718359, 2963217, 0, 0, 3802879, 3809984, 3778399, 3802879,
    3877249, 5104775, 3161583, 3733624, 3781643, 3488765, 3733624, 4899898, 0, 4025835,
    4040046, 3976876, 4025835, 0, 0, 4071788, 4074555, 4064457, 4071788, 4019884,
    0, 3624674, 4391439, 4398545, 4366959, 4391439, 6602364, 4466279, 5338864, 5341631,
    5331533, 5338864, 6080013, 5473774, 4372728, 4373387, 4371281, 4372728, 3702615, 4413875
  ]

private def w011 : Witness where
  forest := [6, 8, 9, 14, 27, 28, 33, 34, 40]
  weights := [
    2365599, 3111981, 3439146, 2339660, 2468355, 2710440, 0, 2468355, 0, 0,
    3662529, 3710474, 3418048, 3662529, 0, 4776345, 4053722, 4060817, 4029280, 4053722,
    4087082, 5802789, 2837229, 3006227, 3054172, 2761746, 3006227, 0, 0, 4000444,
    4014634, 3951561, 4000444, 0, 0, 4210173, 4212935, 4202853, 4210173, 4172337,
    0, 3454782, 4121957, 4129052, 4097515, 4121957, 5860604, 4238881, 5159290, 5162052,
    5151970, 5159290, 5970245, 5282050, 4347462, 4348120, 4346018, 4347462, 3703608, 4372013
  ]

private def w012 : Witness where
  forest := [6, 8, 9, 14, 27, 28, 33, 34, 52]
  weights := [
    2371802, 3161583, 3624674, 2337747, 2472166, 2714625, 0, 2472166, 0, 0,
    3733624, 3781643, 3488765, 3733624, 0, 4899898, 4391439, 4398545, 4366959, 4391439,
    4466279, 6602364, 2800866, 2963217, 3011237, 2718359, 2963217, 0, 0, 4025835,
    4040046, 3976876, 4025835, 0, 0, 5338864, 5341631, 5331533, 5338864, 5473774,
    6080013, 3280233, 3802879, 3809984, 3778399, 3802879, 5104775, 3877249, 4071788, 4074555,
    4064457, 4071788, 0, 4019884, 4372728, 4373387, 4371281, 4372728, 4413875, 3702615
  ]

private def w013 : Witness where
  forest := [7, 8, 9, 14, 15, 28, 33, 34, 40]
  weights := [
    2337747, 2800866, 3280233, 2371802, 2714625, 2472166, 2472166, 0, 0, 0,
    3011237, 2963217, 2963217, 2718359, 0, 0, 3809984, 3802879, 3802879, 3778399,
    3877249, 5104775, 3161583, 3781643, 3733624, 3733624, 3488765, 4899898, 0, 4040046,
    4025835, 4025835, 3976876, 0, 0, 4074555, 4071788, 4071788, 4064457, 4019884,
    0, 3624674, 4398545, 4391439, 4391439, 4366959, 6602364, 4466279, 5341631, 5338864,
    5338864, 5331533, 6080013, 5473774, 4373387, 4372728, 4372728, 4371281, 3702615, 4413875
  ]

private def w014 : Witness where
  forest := [7, 8, 9, 14, 27, 28, 33, 34, 52]
  weights := [
    2371802, 3161583, 3624674, 2337747, 2714625, 2472166, 2472166, 0, 0, 0,
    3781643, 3733624, 3733624, 3488765, 0, 4899898, 4398545, 4391439, 4391439, 4366959,
    4466279, 6602364, 2800866, 3011237, 2963217, 2963217, 2718359, 0, 0, 4040046,
    4025835, 4025835, 3976876, 0, 0, 5341631, 5338864, 5338864, 5331533, 5473774,
    6080013, 3280233, 3809984, 3802879, 3802879, 3778399, 5104775, 3877249, 4074555, 4071788,
    4071788, 4064457, 0, 4019884, 4373387, 4372728, 4372728, 4371281, 4413875, 3702615
  ]

private def w015 : Witness where
  forest := [10, 8, 9, 14, 15, 21, 28, 34, 40]
  weights := [
    2704626, 2419660, 2704626, 2792221, 2577247, 2836931, 2836931, 2887858, 0, 0,
    0, 2647812, 2647812, 2912487, 0, 0, 2577247, 2836931, 2836931, 2887858,
    2792221, 0, 3347498, 3958275, 4010198, 4010198, 4025270, 5366114, 0, 4532397,
    4799856, 4799856, 4853717, 5366114, 0, 3958275, 4010198, 4010198, 4025270, 3347498,
    0, 3721323, 4532602, 4540377, 4540377, 4543312, 6890943, 4599166, 5634933, 5662429,
    5662429, 5670663, 6890943, 5754963, 4532602, 4540377, 4540377, 4543312, 3721323, 4599166
  ]

private def w016 : Witness where
  forest := [10, 8, 9, 14, 27, 28, 33, 34, 52]
  weights := [
    2685642, 2680156, 3452894, 2703857, 2443957, 2759623, 2759623, 2821528, 0, 0,
    0, 3218616, 3218616, 3540349, 0, 4272042, 3883501, 4199167, 4199167, 4261072,
    4305420, 6348585, 2873101, 2941680, 3004797, 3004797, 3023118, 0, 0, 3504756,
    3829873, 3829873, 3895345, 0, 0, 5153763, 5216880, 5216880, 5235201, 5361803,
    5990638, 3288664, 3793340, 3802790, 3802790, 3806357, 5084736, 3874755, 3998727, 4032150,
    4032150, 4042160, 0, 3996425, 4320726, 4330177, 4330177, 4333744, 4371995, 3677528
  ]

private def w017 : Witness where
  forest := [11, 8, 9, 14, 15, 21, 28, 34, 40]
  weights := [
    2704626, 2419660, 2704626, 2792221, 2836931, 2577247, 2887858, 2836931, 0, 0,
    2647812, 0, 2912487, 2647812, 0, 0, 2836931, 2577247, 2887858, 2836931,
    2792221, 0, 3347498, 4010198, 3958275, 4025270, 4010198, 5366114, 0, 4799856,
    4532397, 4853717, 4799856, 5366114, 0, 4010198, 3958275, 4025270, 4010198, 3347498,
    0, 3721323, 4540377, 4532602, 4543312, 4540377, 6890943, 4599166, 5662429, 5634933,
    5670663, 5662429, 6890943, 5754963, 4540377, 4532602, 4543312, 4540377, 3721323, 4599166
  ]

private def w018 : Witness where
  forest := [11, 8, 9, 14, 27, 28, 33, 34, 52]
  weights := [
    2685642, 2680156, 3452894, 2703857, 2759623, 2443957, 2821528, 2759623, 0, 0,
    3218616, 0, 3540349, 3218616, 0, 4272042, 4199167, 3883501, 4261072, 4199167,
    4305420, 6348585, 2873101, 3004797, 2941680, 3023118, 3004797, 0, 0, 3829873,
    3504756, 3895345, 3829873, 0, 0, 5216880, 5153763, 5235201, 5216880, 5361803,
    5990638, 3288664, 3802790, 3793340, 3806357, 3802790, 5084736, 3874755, 4032150, 3998727,
    4042160, 4032150, 0, 3996425, 4330177, 4320726, 4333744, 4330177, 4371995, 3677528
  ]

private def w019 : Witness where
  forest := [12, 8, 9, 14, 15, 21, 28, 34, 40]
  weights := [
    2704626, 2419660, 2704626, 2792221, 2836931, 2887858, 2577247, 2836931, 0, 0,
    2647812, 2912487, 0, 2647812, 0, 0, 2836931, 2887858, 2577247, 2836931,
    2792221, 0, 3347498, 4010198, 4025270, 3958275, 4010198, 5366114, 0, 4799856,
    4853717, 4532397, 4799856, 5366114, 0, 4010198, 4025270, 3958275, 4010198, 3347498,
    0, 3721323, 4540377, 4543312, 4532602, 4540377, 6890943, 4599166, 5662429, 5670663,
    5634933, 5662429, 6890943, 5754963, 4540377, 4543312, 4532602, 4540377, 3721323, 4599166
  ]

private def w020 : Witness where
  forest := [12, 8, 9, 14, 27, 28, 33, 34, 52]
  weights := [
    2685642, 2680156, 3452894, 2703857, 2759623, 2821528, 2443957, 2759623, 0, 0,
    3218616, 3540349, 0, 3218616, 0, 4272042, 4199167, 4261072, 3883501, 4199167,
    4305420, 6348585, 2873101, 3004797, 3023118, 2941680, 3004797, 0, 0, 3829873,
    3895345, 3504756, 3829873, 0, 0, 5216880, 5235201, 5153763, 5216880, 5361803,
    5990638, 3288664, 3802790, 3806357, 3793340, 3802790, 5084736, 3874755, 4032150, 4042160,
    3998727, 4032150, 0, 3996425, 4330177, 4333744, 4320726, 4330177, 4371995, 3677528
  ]

private def w021 : Witness where
  forest := [13, 8, 9, 14, 15, 21, 28, 34, 40]
  weights := [
    2704626, 2419660, 2704626, 2792221, 2887858, 2836931, 2836931, 2577247, 0, 0,
    2912487, 2647812, 2647812, 0, 0, 0, 2887858, 2836931, 2836931, 2577247,
    2792221, 0, 3347498, 4025270, 4010198, 4010198, 3958275, 5366114, 0, 4853717,
    4799856, 4799856, 4532397, 5366114, 0, 4025270, 4010198, 4010198, 3958275, 3347498,
    0, 3721323, 4543312, 4540377, 4540377, 4532602, 6890943, 4599166, 5670663, 5662429,
    5662429, 5634933, 6890943, 5754963, 4543312, 4540377, 4540377, 4532602, 3721323, 4599166
  ]

private def w022 : Witness where
  forest := [13, 8, 9, 14, 27, 28, 33, 34, 52]
  weights := [
    2685642, 2680156, 3452894, 2703857, 2821528, 2759623, 2759623, 2443957, 0, 0,
    3540349, 3218616, 3218616, 0, 0, 4272042, 4261072, 4199167, 4199167, 3883501,
    4305420, 6348585, 2873101, 3023118, 3004797, 3004797, 2941680, 0, 0, 3895345,
    3829873, 3829873, 3504756, 0, 0, 5235201, 5216880, 5216880, 5153763, 5361803,
    5990638, 3288664, 3806357, 3802790, 3802790, 3793340, 5084736, 3874755, 4042160, 4032150,
    4032150, 3998727, 0, 3996425, 4333744, 4330177, 4330177, 4320726, 4371995, 3677528
  ]

private def w023 : Witness where
  forest := [16, 14, 8, 9, 15, 28, 33, 34, 40]
  weights := [
    2784186, 2748621, 2607430, 2833748, 2857749, 2888340, 2888340, 2897220, 0, 0,
    2600815, 2906806, 2906806, 2966814, 0, 0, 0, 3089379, 3089379, 3392371,
    3098763, 4256641, 3273591, 3824221, 3833382, 3833382, 3836840, 4948970, 0, 3935073,
    3996256, 3996256, 4014015, 0, 0, 3473518, 3779509, 3779509, 3839517, 3696337,
    0, 3646975, 4408219, 4410027, 4410027, 4410850, 6609902, 4477453, 5313665, 5322826,
    5322826, 5326283, 6039128, 5460383, 4279240, 4309831, 4309831, 4318711, 3636203, 4372885
  ]

private def w024 : Witness where
  forest := [17, 14, 8, 9, 15, 28, 33, 34, 40]
  weights := [
    2784186, 2748621, 2607430, 2833748, 2888340, 2857749, 2897220, 2888340, 0, 0,
    2906806, 2600815, 2966814, 2906806, 0, 0, 3089379, 0, 3392371, 3089379,
    3098763, 4256641, 3273591, 3833382, 3824221, 3836840, 3833382, 4948970, 0, 3996256,
    3935073, 4014015, 3996256, 0, 0, 3779509, 3473518, 3839517, 3779509, 3696337,
    0, 3646975, 4410027, 4408219, 4410850, 4410027, 6609902, 4477453, 5322826, 5313665,
    5326283, 5322826, 6039128, 5460383, 4309831, 4279240, 4318711, 4309831, 3636203, 4372885
  ]

private def w025 : Witness where
  forest := [18, 14, 8, 9, 15, 28, 33, 34, 40]
  weights := [
    2784186, 2748621, 2607430, 2833748, 2888340, 2897220, 2857749, 2888340, 0, 0,
    2906806, 2966814, 2600815, 2906806, 0, 0, 3089379, 3392371, 0, 3089379,
    3098763, 4256641, 3273591, 3833382, 3836840, 3824221, 3833382, 4948970, 0, 3996256,
    4014015, 3935073, 3996256, 0, 0, 3779509, 3839517, 3473518, 3779509, 3696337,
    0, 3646975, 4410027, 4410850, 4408219, 4410027, 6609902, 4477453, 5322826, 5326283,
    5313665, 5322826, 6039128, 5460383, 4309831, 4318711, 4279240, 4309831, 3636203, 4372885
  ]

private def w026 : Witness where
  forest := [19, 14, 8, 9, 15, 28, 33, 34, 40]
  weights := [
    2784186, 2748621, 2607430, 2833748, 2897220, 2888340, 2888340, 2857749, 0, 0,
    2966814, 2906806, 2906806, 2600815, 0, 0, 3392371, 3089379, 3089379, 0,
    3098763, 4256641, 3273591, 3836840, 3833382, 3833382, 3824221, 4948970, 0, 4014015,
    3996256, 3996256, 3935073, 0, 0, 3839517, 3779509, 3779509, 3473518, 3696337,
    0, 3646975, 4410850, 4410027, 4410027, 4408219, 6609902, 4477453, 5326283, 5322826,
    5322826, 5313665, 6039128, 5460383, 4318711, 4309831, 4309831, 4279240, 3636203, 4372885
  ]

private def w027 : Witness where
  forest := [29, 15, 8, 9, 14, 21, 28, 34, 40]
  weights := [
    2763171, 2737310, 2763171, 2805396, 2778080, 2856312, 2856312, 2879020, 0, 0,
    2461989, 2864962, 2864962, 2946112, 0, 0, 2778080, 2856312, 2856312, 2879020,
    2805396, 0, 3184573, 3312265, 3715238, 3715238, 3796388, 4497983, 0, 0,
    4030805, 4030805, 4441990, 4497983, 0, 3312265, 3715238, 3715238, 3796388, 3184573,
    0, 3610129, 4288408, 4366639, 4366639, 4389347, 6510582, 4441120, 4935622, 5338595,
    5338595, 5419746, 6510582, 5476124, 4288408, 4366639, 4366639, 4389347, 3610129, 4441120
  ]

private def w028 : Witness where
  forest := [30, 15, 8, 9, 14, 21, 28, 34, 40]
  weights := [
    2763171, 2737310, 2763171, 2805396, 2856312, 2778080, 2879020, 2856312, 0, 0,
    2864962, 2461989, 2946112, 2864962, 0, 0, 2856312, 2778080, 2879020, 2856312,
    2805396, 0, 3184573, 3715238, 3312265, 3796388, 3715238, 4497983, 0, 4030805,
    0, 4441990, 4030805, 4497983, 0, 3715238, 3312265, 3796388, 3715238, 3184573,
    0, 3610129, 4366639, 4288408, 4389347, 4366639, 6510582, 4441120, 5338595, 4935622,
    5419746, 5338595, 6510582, 5476124, 4366639, 4288408, 4389347, 4366639, 3610129, 4441120
  ]

private def w029 : Witness where
  forest := [31, 15, 8, 9, 14, 21, 28, 34, 40]
  weights := [
    2763171, 2737310, 2763171, 2805396, 2856312, 2879020, 2778080, 2856312, 0, 0,
    2864962, 2946112, 2461989, 2864962, 0, 0, 2856312, 2879020, 2778080, 2856312,
    2805396, 0, 3184573, 3715238, 3796388, 3312265, 3715238, 4497983, 0, 4030805,
    4441990, 0, 4030805, 4497983, 0, 3715238, 3796388, 3312265, 3715238, 3184573,
    0, 3610129, 4366639, 4389347, 4288408, 4366639, 6510582, 4441120, 5338595, 5419746,
    4935622, 5338595, 6510582, 5476124, 4366639, 4389347, 4288408, 4366639, 3610129, 4441120
  ]

private def w030 : Witness where
  forest := [32, 15, 8, 9, 14, 21, 28, 34, 40]
  weights := [
    2763171, 2737310, 2763171, 2805396, 2879020, 2856312, 2856312, 2778080, 0, 0,
    2946112, 2864962, 2864962, 2461989, 0, 0, 2879020, 2856312, 2856312, 2778080,
    2805396, 0, 3184573, 3796388, 3715238, 3715238, 3312265, 4497983, 0, 4441990,
    4030805, 4030805, 0, 4497983, 0, 3796388, 3715238, 3715238, 3312265, 3184573,
    0, 3610129, 4389347, 4366639, 4366639, 4288408, 6510582, 4441120, 5419746, 5338595,
    5338595, 4935622, 6510582, 5476124, 4389347, 4366639, 4366639, 4288408, 3610129, 4441120
  ]

private def w031 : Witness where
  forest := [22, 9, 8, 14, 15, 28, 33, 34, 52]
  weights := [
    2718989, 2929188, 3473613, 2442450, 2779245, 2779245, 2779245, 2779245, 0, 0,
    3078079, 3078079, 3078079, 3078079, 0, 0, 4137185, 4137185, 4137185, 4137185,
    4249294, 5866408, 0, 3268612, 3268612, 3268612, 3268612, 4595927, 0, 3931355,
    3931355, 3931355, 3931355, 0, 0, 5150653, 5150653, 5150653, 5150653, 5279051,
    5961782, 3047855, 3917031, 3917031, 3917031, 3917031, 5692964, 3975091, 4162049, 4162049,
    4162049, 4162049, 0, 4128621, 4336852, 4336852, 4336852, 4336852, 4365477, 3694027
  ]

private def w032 : Witness where
  forest := [23, 9, 8, 14, 15, 28, 33, 34, 40]
  weights := [
    2703857, 2873101, 3288664, 2685642, 2443957, 2759623, 2759623, 2821528, 0, 0,
    2941680, 3004797, 3004797, 3023118, 0, 0, 3793340, 3802790, 3802790, 3806357,
    3874755, 5084736, 2680156, 0, 3218616, 3218616, 3540349, 4272042, 0, 3504756,
    3829873, 3829873, 3895345, 0, 0, 3998727, 4032150, 4032150, 4042160, 3996425,
    0, 3452894, 3883501, 4199167, 4199167, 4261072, 6348585, 4305420, 5153763, 5216880,
    5216880, 5235201, 5990638, 5361803, 4320726, 4330177, 4330177, 4333744, 3677528, 4371995
  ]

private def w033 : Witness where
  forest := [24, 9, 8, 14, 15, 28, 33, 34, 40]
  weights := [
    2703857, 2873101, 3288664, 2685642, 2759623, 2443957, 2821528, 2759623, 0, 0,
    3004797, 2941680, 3023118, 3004797, 0, 0, 3802790, 3793340, 3806357, 3802790,
    3874755, 5084736, 2680156, 3218616, 0, 3540349, 3218616, 4272042, 0, 3829873,
    3504756, 3895345, 3829873, 0, 0, 4032150, 3998727, 4042160, 4032150, 3996425,
    0, 3452894, 4199167, 3883501, 4261072, 4199167, 6348585, 4305420, 5216880, 5153763,
    5235201, 5216880, 5990638, 5361803, 4330177, 4320726, 4333744, 4330177, 3677528, 4371995
  ]

private def w034 : Witness where
  forest := [25, 9, 8, 14, 15, 28, 33, 34, 40]
  weights := [
    2703857, 2873101, 3288664, 2685642, 2759623, 2821528, 2443957, 2759623, 0, 0,
    3004797, 3023118, 2941680, 3004797, 0, 0, 3802790, 3806357, 3793340, 3802790,
    3874755, 5084736, 2680156, 3218616, 3540349, 0, 3218616, 4272042, 0, 3829873,
    3895345, 3504756, 3829873, 0, 0, 4032150, 4042160, 3998727, 4032150, 3996425,
    0, 3452894, 4199167, 4261072, 3883501, 4199167, 6348585, 4305420, 5216880, 5235201,
    5153763, 5216880, 5990638, 5361803, 4330177, 4333744, 4320726, 4330177, 3677528, 4371995
  ]

private def w035 : Witness where
  forest := [26, 9, 8, 14, 15, 28, 33, 34, 40]
  weights := [
    2703857, 2873101, 3288664, 2685642, 2821528, 2759623, 2759623, 2443957, 0, 0,
    3023118, 3004797, 3004797, 2941680, 0, 0, 3806357, 3802790, 3802790, 3793340,
    3874755, 5084736, 2680156, 3540349, 3218616, 3218616, 0, 4272042, 0, 3895345,
    3829873, 3829873, 3504756, 0, 0, 4042160, 4032150, 4032150, 3998727, 3996425,
    0, 3452894, 4261072, 4199167, 4199167, 3883501, 6348585, 4305420, 5235201, 5216880,
    5216880, 5153763, 5990638, 5361803, 4333744, 4330177, 4330177, 4320726, 3677528, 4371995
  ]

private def w036 : Witness where
  forest := [23, 9, 8, 14, 27, 28, 33, 46, 52]
  weights := [
    2792221, 3347498, 3721323, 2704626, 2577247, 2836931, 2836931, 2887858, 0, 0,
    3958275, 4010198, 4010198, 4025270, 0, 5366114, 4532602, 4540377, 4540377, 4543312,
    4599166, 6890943, 2419660, 0, 2647812, 2647812, 2912487, 0, 0, 4532397,
    4799856, 4799856, 4853717, 0, 5366114, 5634933, 5662429, 5662429, 5670663, 5754963,
    6890943, 2704626, 2577247, 2836931, 2836931, 2887858, 0, 2792221, 3958275, 4010198,
    4010198, 4025270, 0, 3347498, 4532602, 4540377, 4540377, 4543312, 4599166, 3721323
  ]

private def w037 : Witness where
  forest := [24, 9, 8, 14, 27, 28, 33, 46, 52]
  weights := [
    2792221, 3347498, 3721323, 2704626, 2836931, 2577247, 2887858, 2836931, 0, 0,
    4010198, 3958275, 4025270, 4010198, 0, 5366114, 4540377, 4532602, 4543312, 4540377,
    4599166, 6890943, 2419660, 2647812, 0, 2912487, 2647812, 0, 0, 4799856,
    4532397, 4853717, 4799856, 0, 5366114, 5662429, 5634933, 5670663, 5662429, 5754963,
    6890943, 2704626, 2836931, 2577247, 2887858, 2836931, 0, 2792221, 4010198, 3958275,
    4025270, 4010198, 0, 3347498, 4540377, 4532602, 4543312, 4540377, 4599166, 3721323
  ]

private def w038 : Witness where
  forest := [25, 9, 8, 14, 27, 28, 33, 46, 52]
  weights := [
    2792221, 3347498, 3721323, 2704626, 2836931, 2887858, 2577247, 2836931, 0, 0,
    4010198, 4025270, 3958275, 4010198, 0, 5366114, 4540377, 4543312, 4532602, 4540377,
    4599166, 6890943, 2419660, 2647812, 2912487, 0, 2647812, 0, 0, 4799856,
    4853717, 4532397, 4799856, 0, 5366114, 5662429, 5670663, 5634933, 5662429, 5754963,
    6890943, 2704626, 2836931, 2887858, 2577247, 2836931, 0, 2792221, 4010198, 4025270,
    3958275, 4010198, 0, 3347498, 4540377, 4543312, 4532602, 4540377, 4599166, 3721323
  ]

private def w039 : Witness where
  forest := [26, 9, 8, 14, 27, 28, 33, 46, 52]
  weights := [
    2792221, 3347498, 3721323, 2704626, 2887858, 2836931, 2836931, 2577247, 0, 0,
    4025270, 4010198, 4010198, 3958275, 0, 5366114, 4543312, 4540377, 4540377, 4532602,
    4599166, 6890943, 2419660, 2912487, 2647812, 2647812, 0, 0, 0, 4853717,
    4799856, 4799856, 4532397, 0, 5366114, 5670663, 5662429, 5662429, 5634933, 5754963,
    6890943, 2704626, 2887858, 2836931, 2836931, 2577247, 0, 2792221, 4025270, 4010198,
    4010198, 3958275, 0, 3347498, 4543312, 4540377, 4540377, 4532602, 4599166, 3721323
  ]

private def w040 : Witness where
  forest := [29, 27, 9, 8, 14, 28, 33, 46, 52]
  weights := [
    2805396, 3184573, 3610129, 2763171, 2778080, 2856312, 2856312, 2879020, 0, 0,
    3312265, 3715238, 3715238, 3796388, 0, 4497983, 4288408, 4366639, 4366639, 4389347,
    4441120, 6510582, 2737310, 2461989, 2864962, 2864962, 2946112, 0, 0, 0,
    4030805, 4030805, 4441990, 0, 4497983, 4935622, 5338595, 5338595, 5419746, 5476124,
    6510582, 2763171, 2778080, 2856312, 2856312, 2879020, 0, 2805396, 3312265, 3715238,
    3715238, 3796388, 0, 3184573, 4288408, 4366639, 4366639, 4389347, 4441120, 3610129
  ]

private def w041 : Witness where
  forest := [30, 27, 9, 8, 14, 28, 33, 46, 52]
  weights := [
    2805396, 3184573, 3610129, 2763171, 2856312, 2778080, 2879020, 2856312, 0, 0,
    3715238, 3312265, 3796388, 3715238, 0, 4497983, 4366639, 4288408, 4389347, 4366639,
    4441120, 6510582, 2737310, 2864962, 2461989, 2946112, 2864962, 0, 0, 4030805,
    0, 4441990, 4030805, 0, 4497983, 5338595, 4935622, 5419746, 5338595, 5476124,
    6510582, 2763171, 2856312, 2778080, 2879020, 2856312, 0, 2805396, 3715238, 3312265,
    3796388, 3715238, 0, 3184573, 4366639, 4288408, 4389347, 4366639, 4441120, 3610129
  ]

private def w042 : Witness where
  forest := [31, 27, 9, 8, 14, 28, 33, 46, 52]
  weights := [
    2805396, 3184573, 3610129, 2763171, 2856312, 2879020, 2778080, 2856312, 0, 0,
    3715238, 3796388, 3312265, 3715238, 0, 4497983, 4366639, 4389347, 4288408, 4366639,
    4441120, 6510582, 2737310, 2864962, 2946112, 2461989, 2864962, 0, 0, 4030805,
    4441990, 0, 4030805, 0, 4497983, 5338595, 5419746, 4935622, 5338595, 5476124,
    6510582, 2763171, 2856312, 2879020, 2778080, 2856312, 0, 2805396, 3715238, 3796388,
    3312265, 3715238, 0, 3184573, 4366639, 4389347, 4288408, 4366639, 4441120, 3610129
  ]

private def w043 : Witness where
  forest := [32, 27, 9, 8, 14, 28, 33, 46, 52]
  weights := [
    2805396, 3184573, 3610129, 2763171, 2879020, 2856312, 2856312, 2778080, 0, 0,
    3796388, 3715238, 3715238, 3312265, 0, 4497983, 4389347, 4366639, 4366639, 4288408,
    4441120, 6510582, 2737310, 2946112, 2864962, 2864962, 2461989, 0, 0, 4441990,
    4030805, 4030805, 0, 0, 4497983, 5419746, 5338595, 5338595, 4935622, 5476124,
    6510582, 2763171, 2879020, 2856312, 2856312, 2778080, 0, 2805396, 3796388, 3715238,
    3715238, 3312265, 0, 3184573, 4389347, 4366639, 4366639, 4288408, 4441120, 3610129
  ]

private def w044 : Witness where
  forest := [41, 28, 9, 8, 14, 27, 33, 34, 52]
  weights := [
    2836579, 3279642, 3651889, 2763873, 2893268, 2893268, 2893268, 2893268, 0, 0,
    3844530, 3844530, 3844530, 3844530, 0, 4974760, 4418148, 4418148, 4418148, 4418148,
    4485067, 6627393, 2509512, 2928844, 2928844, 2928844, 2928844, 0, 0, 4030301,
    4030301, 4030301, 4030301, 0, 0, 5342335, 5342335, 5342335, 5342335, 5477549,
    6069336, 0, 3210850, 3210850, 3210850, 3210850, 4709462, 3230625, 3916082, 3916082,
    3916082, 3916082, 0, 3843537, 4345215, 4345215, 4345215, 4345215, 4398494, 3671237
  ]

private def w045 : Witness where
  forest := [42, 28, 9, 8, 14, 27, 33, 34, 52]
  weights := [
    2833748, 3273591, 3646975, 2784186, 2857749, 2888340, 2888340, 2897220, 0, 0,
    3824221, 3833382, 3833382, 3836840, 0, 4948970, 4408219, 4410027, 4410027, 4410850,
    4477453, 6609902, 2748621, 2600815, 2906806, 2906806, 2966814, 0, 0, 3935073,
    3996256, 3996256, 4014015, 0, 0, 5313665, 5322826, 5322826, 5326283, 5460383,
    6039128, 2607430, 0, 3089379, 3089379, 3392371, 4256641, 3098763, 3473518, 3779509,
    3779509, 3839517, 0, 3696337, 4279240, 4309831, 4309831, 4318711, 4372885, 3636203
  ]

private def w046 : Witness where
  forest := [43, 28, 9, 8, 14, 27, 33, 34, 52]
  weights := [
    2833748, 3273591, 3646975, 2784186, 2888340, 2857749, 2897220, 2888340, 0, 0,
    3833382, 3824221, 3836840, 3833382, 0, 4948970, 4410027, 4408219, 4410850, 4410027,
    4477453, 6609902, 2748621, 2906806, 2600815, 2966814, 2906806, 0, 0, 3996256,
    3935073, 4014015, 3996256, 0, 0, 5322826, 5313665, 5326283, 5322826, 5460383,
    6039128, 2607430, 3089379, 0, 3392371, 3089379, 4256641, 3098763, 3779509, 3473518,
    3839517, 3779509, 0, 3696337, 4309831, 4279240, 4318711, 4309831, 4372885, 3636203
  ]

private def w047 : Witness where
  forest := [44, 28, 9, 8, 14, 27, 33, 34, 52]
  weights := [
    2833748, 3273591, 3646975, 2784186, 2888340, 2897220, 2857749, 2888340, 0, 0,
    3833382, 3836840, 3824221, 3833382, 0, 4948970, 4410027, 4410850, 4408219, 4410027,
    4477453, 6609902, 2748621, 2906806, 2966814, 2600815, 2906806, 0, 0, 3996256,
    4014015, 3935073, 3996256, 0, 0, 5322826, 5326283, 5313665, 5322826, 5460383,
    6039128, 2607430, 3089379, 3392371, 0, 3089379, 4256641, 3098763, 3779509, 3839517,
    3473518, 3779509, 0, 3696337, 4309831, 4318711, 4279240, 4309831, 4372885, 3636203
  ]

private def w048 : Witness where
  forest := [45, 28, 9, 8, 14, 27, 33, 34, 52]
  weights := [
    2833748, 3273591, 3646975, 2784186, 2897220, 2888340, 2888340, 2857749, 0, 0,
    3836840, 3833382, 3833382, 3824221, 0, 4948970, 4410850, 4410027, 4410027, 4408219,
    4477453, 6609902, 2748621, 2966814, 2906806, 2906806, 2600815, 0, 0, 4014015,
    3996256, 3996256, 3935073, 0, 0, 5326283, 5322826, 5322826, 5313665, 5460383,
    6039128, 2607430, 3392371, 3089379, 3089379, 0, 4256641, 3098763, 3839517, 3779509,
    3779509, 3473518, 0, 3696337, 4318711, 4309831, 4309831, 4279240, 4372885, 3636203
  ]

private def w049 : Witness where
  forest := [16, 14, 8, 15, 21, 27, 28, 34, 40]
  weights := [
    3280233, 2800866, 2337747, 3877249, 3778399, 3802879, 3802879, 3809984, 0, 5104775,
    2718359, 2963217, 2963217, 3011237, 0, 0, 0, 2472166, 2472166, 2714625,
    2371802, 0, 4019884, 4064457, 4071788, 4071788, 4074555, 0, 0, 3976876,
    4025835, 4025835, 4040046, 4899898, 0, 3488765, 3733624, 3733624, 3781643, 3161583,
    0, 3702615, 4371281, 4372728, 4372728, 4373387, 6080013, 4413875, 5331533, 5338864,
    5338864, 5341631, 6602364, 5473774, 4366959, 4391439, 4391439, 4398545, 3624674, 4466279
  ]

private def w050 : Witness where
  forest := [17, 14, 8, 15, 21, 27, 28, 34, 40]
  weights := [
    3280233, 2800866, 2337747, 3877249, 3802879, 3778399, 3809984, 3802879, 0, 5104775,
    2963217, 2718359, 3011237, 2963217, 0, 0, 2472166, 0, 2714625, 2472166,
    2371802, 0, 4019884, 4071788, 4064457, 4074555, 4071788, 0, 0, 4025835,
    3976876, 4040046, 4025835, 4899898, 0, 3733624, 3488765, 3781643, 3733624, 3161583,
    0, 3702615, 4372728, 4371281, 4373387, 4372728, 6080013, 4413875, 5338864, 5331533,
    5341631, 5338864, 6602364, 5473774, 4391439, 4366959, 4398545, 4391439, 3624674, 4466279
  ]

private def w051 : Witness where
  forest := [18, 14, 8, 15, 21, 27, 28, 34, 40]
  weights := [
    3280233, 2800866, 2337747, 3877249, 3802879, 3809984, 3778399, 3802879, 0, 5104775,
    2963217, 3011237, 2718359, 2963217, 0, 0, 2472166, 2714625, 0, 2472166,
    2371802, 0, 4019884, 4071788, 4074555, 4064457, 4071788, 0, 0, 4025835,
    4040046, 3976876, 4025835, 4899898, 0, 3733624, 3781643, 3488765, 3733624, 3161583,
    0, 3702615, 4372728, 4373387, 4371281, 4372728, 6080013, 4413875, 5338864, 5341631,
    5331533, 5338864, 6602364, 5473774, 4391439, 4398545, 4366959, 4391439, 3624674, 4466279
  ]

private def w052 : Witness where
  forest := [19, 14, 8, 15, 21, 27, 28, 34, 40]
  weights := [
    3280233, 2800866, 2337747, 3877249, 3809984, 3802879, 3802879, 3778399, 0, 5104775,
    3011237, 2963217, 2963217, 2718359, 0, 0, 2714625, 2472166, 2472166, 0,
    2371802, 0, 4019884, 4074555, 4071788, 4071788, 4064457, 0, 0, 4040046,
    4025835, 4025835, 3976876, 4899898, 0, 3781643, 3733624, 3733624, 3488765, 3161583,
    0, 3702615, 4373387, 4372728, 4372728, 4371281, 6080013, 4413875, 5341631, 5338864,
    5338864, 5331533, 6602364, 5473774, 4398545, 4391439, 4391439, 4366959, 3624674, 4466279
  ]

private def w053 : Witness where
  forest := [35, 21, 14, 8, 15, 27, 28, 34, 40]
  weights := [
    3288664, 2873101, 2703857, 3874755, 3793340, 3802790, 3802790, 3806357, 0, 5084736,
    2941680, 3004797, 3004797, 3023118, 0, 0, 2443957, 2759623, 2759623, 2821528,
    2685642, 0, 3996425, 3998727, 4032150, 4032150, 4042160, 0, 0, 3504756,
    3829873, 3829873, 3895345, 4272042, 0, 0, 3218616, 3218616, 3540349, 2680156,
    0, 3677528, 4320726, 4330177, 4330177, 4333744, 5990638, 4371995, 5153763, 5216880,
    5216880, 5235201, 6348585, 5361803, 3883501, 4199167, 4199167, 4261072, 3452894, 4305420
  ]

private def w054 : Witness where
  forest := [36, 21, 14, 8, 15, 27, 28, 34, 40]
  weights := [
    3288664, 2873101, 2703857, 3874755, 3802790, 3793340, 3806357, 3802790, 0, 5084736,
    3004797, 2941680, 3023118, 3004797, 0, 0, 2759623, 2443957, 2821528, 2759623,
    2685642, 0, 3996425, 4032150, 3998727, 4042160, 4032150, 0, 0, 3829873,
    3504756, 3895345, 3829873, 4272042, 0, 3218616, 0, 3540349, 3218616, 2680156,
    0, 3677528, 4330177, 4320726, 4333744, 4330177, 5990638, 4371995, 5216880, 5153763,
    5235201, 5216880, 6348585, 5361803, 4199167, 3883501, 4261072, 4199167, 3452894, 4305420
  ]

private def w055 : Witness where
  forest := [37, 21, 14, 8, 15, 27, 28, 34, 40]
  weights := [
    3288664, 2873101, 2703857, 3874755, 3802790, 3806357, 3793340, 3802790, 0, 5084736,
    3004797, 3023118, 2941680, 3004797, 0, 0, 2759623, 2821528, 2443957, 2759623,
    2685642, 0, 3996425, 4032150, 4042160, 3998727, 4032150, 0, 0, 3829873,
    3895345, 3504756, 3829873, 4272042, 0, 3218616, 3540349, 0, 3218616, 2680156,
    0, 3677528, 4330177, 4333744, 4320726, 4330177, 5990638, 4371995, 5216880, 5235201,
    5153763, 5216880, 6348585, 5361803, 4199167, 4261072, 3883501, 4199167, 3452894, 4305420
  ]

private def w056 : Witness where
  forest := [38, 21, 14, 8, 15, 27, 28, 34, 40]
  weights := [
    3288664, 2873101, 2703857, 3874755, 3806357, 3802790, 3802790, 3793340, 0, 5084736,
    3023118, 3004797, 3004797, 2941680, 0, 0, 2821528, 2759623, 2759623, 2443957,
    2685642, 0, 3996425, 4042160, 4032150, 4032150, 3998727, 0, 0, 3895345,
    3829873, 3829873, 3504756, 4272042, 0, 3540349, 3218616, 3218616, 0, 2680156,
    0, 3677528, 4333744, 4330177, 4330177, 4320726, 5990638, 4371995, 5235201, 5216880,
    5216880, 5153763, 6348585, 5361803, 4261072, 4199167, 4199167, 3883501, 3452894, 4305420
  ]

private def w057 : Witness where
  forest := [39, 21, 14, 8, 15, 27, 34, 40, 46]
  weights := [
    3473613, 2929188, 2718989, 4249294, 4137185, 4137185, 4137185, 4137185, 0, 5866408,
    3078079, 3078079, 3078079, 3078079, 0, 0, 2779245, 2779245, 2779245, 2779245,
    2442450, 0, 5279051, 5150653, 5150653, 5150653, 5150653, 0, 5961782, 3931355,
    3931355, 3931355, 3931355, 4595927, 0, 3268612, 3268612, 3268612, 3268612, 0,
    0, 4365477, 4336852, 4336852, 4336852, 4336852, 0, 3694027, 4162049, 4162049,
    4162049, 4162049, 5692964, 4128621, 3917031, 3917031, 3917031, 3917031, 3047855, 3975091
  ]

private def w058 : Witness where
  forest := [48, 34, 15, 8, 14, 27, 28, 33, 40]
  weights := [
    3272712, 2952881, 3272712, 3826077, 3745443, 3757105, 3757105, 3761506, 0, 4957861,
    3012671, 3053914, 3053914, 3066265, 0, 0, 3745443, 3757105, 3757105, 3761506,
    3826077, 4957861, 3856436, 3751172, 3829055, 3829055, 3851663, 0, 0, 2754121,
    3155301, 3155301, 3236090, 0, 0, 3751172, 3829055, 3829055, 3851663, 3856436,
    0, 3354498, 3417686, 3807204, 3807204, 3883592, 4658161, 3812511, 0, 3971630,
    3971630, 4368634, 4658161, 4049700, 3417686, 3807204, 3807204, 3883592, 3354498, 3812511
  ]

private def w059 : Witness where
  forest := [49, 34, 15, 8, 14, 27, 28, 33, 40]
  weights := [
    3272712, 2952881, 3272712, 3826077, 3757105, 3745443, 3761506, 3757105, 0, 4957861,
    3053914, 3012671, 3066265, 3053914, 0, 0, 3757105, 3745443, 3761506, 3757105,
    3826077, 4957861, 3856436, 3829055, 3751172, 3851663, 3829055, 0, 0, 3155301,
    2754121, 3236090, 3155301, 0, 0, 3829055, 3751172, 3851663, 3829055, 3856436,
    0, 3354498, 3807204, 3417686, 3883592, 3807204, 4658161, 3812511, 3971630, 0,
    4368634, 3971630, 4658161, 4049700, 3807204, 3417686, 3883592, 3807204, 3354498, 3812511
  ]

private def w060 : Witness where
  forest := [50, 34, 15, 8, 14, 27, 28, 33, 40]
  weights := [
    3272712, 2952881, 3272712, 3826077, 3757105, 3761506, 3745443, 3757105, 0, 4957861,
    3053914, 3066265, 3012671, 3053914, 0, 0, 3757105, 3761506, 3745443, 3757105,
    3826077, 4957861, 3856436, 3829055, 3851663, 3751172, 3829055, 0, 0, 3155301,
    3236090, 2754121, 3155301, 0, 0, 3829055, 3851663, 3751172, 3829055, 3856436,
    0, 3354498, 3807204, 3883592, 3417686, 3807204, 4658161, 3812511, 3971630, 4368634,
    0, 3971630, 4658161, 4049700, 3807204, 3883592, 3417686, 3807204, 3354498, 3812511
  ]

private def w061 : Witness where
  forest := [51, 34, 15, 8, 14, 27, 28, 33, 40]
  weights := [
    3272712, 2952881, 3272712, 3826077, 3761506, 3757105, 3757105, 3745443, 0, 4957861,
    3066265, 3053914, 3053914, 3012671, 0, 0, 3761506, 3757105, 3757105, 3745443,
    3826077, 4957861, 3856436, 3851663, 3829055, 3829055, 3751172, 0, 0, 3236090,
    3155301, 3155301, 2754121, 0, 0, 3851663, 3829055, 3829055, 3751172, 3856436,
    0, 3354498, 3883592, 3807204, 3807204, 3417686, 4658161, 3812511, 4368634, 3971630,
    3971630, 0, 4658161, 4049700, 3883592, 3807204, 3807204, 3417686, 3354498, 3812511
  ]

private def w062 : Witness where
  forest := [16, 14, 8, 21, 33, 27, 28, 34, 40]
  weights := [
    3439146, 3111981, 2365599, 4087082, 4029280, 4053722, 4053722, 4060817, 0, 5802789,
    3418048, 3662529, 3662529, 3710474, 0, 4776345, 0, 2468355, 2468355, 2710440,
    2339660, 0, 4172337, 4202853, 4210173, 4210173, 4212935, 0, 0, 3951561,
    4000444, 4000444, 4014634, 0, 0, 2761746, 3006227, 3006227, 3054172, 2837229,
    0, 3703608, 4346018, 4347462, 4347462, 4348120, 5970245, 4372013, 5151970, 5159290,
    5159290, 5162052, 5860604, 5282050, 4097515, 4121957, 4121957, 4129052, 3454782, 4238881
  ]

private def w063 : Witness where
  forest := [16, 14, 8, 21, 33, 27, 34, 40, 46]
  weights := [
    3624674, 3161583, 2371802, 4466279, 4366959, 4391439, 4391439, 4398545, 0, 6602364,
    3488765, 3733624, 3733624, 3781643, 0, 4899898, 0, 2472166, 2472166, 2714625,
    2337747, 0, 5473774, 5331533, 5338864, 5338864, 5341631, 0, 6080013, 3976876,
    4025835, 4025835, 4040046, 0, 0, 2718359, 2963217, 2963217, 3011237, 2800866,
    0, 4413875, 4371281, 4372728, 4372728, 4373387, 0, 3702615, 4064457, 4071788,
    4071788, 4074555, 5104775, 4019884, 3778399, 3802879, 3802879, 3809984, 3280233, 3877249
  ]

private def w064 : Witness where
  forest := [17, 14, 8, 21, 33, 27, 28, 34, 40]
  weights := [
    3439146, 3111981, 2365599, 4087082, 4053722, 4029280, 4060817, 4053722, 0, 5802789,
    3662529, 3418048, 3710474, 3662529, 0, 4776345, 2468355, 0, 2710440, 2468355,
    2339660, 0, 4172337, 4210173, 4202853, 4212935, 4210173, 0, 0, 4000444,
    3951561, 4014634, 4000444, 0, 0, 3006227, 2761746, 3054172, 3006227, 2837229,
    0, 3703608, 4347462, 4346018, 4348120, 4347462, 5970245, 4372013, 5159290, 5151970,
    5162052, 5159290, 5860604, 5282050, 4121957, 4097515, 4129052, 4121957, 3454782, 4238881
  ]

private def w065 : Witness where
  forest := [17, 14, 8, 21, 33, 27, 34, 40, 46]
  weights := [
    3624674, 3161583, 2371802, 4466279, 4391439, 4366959, 4398545, 4391439, 0, 6602364,
    3733624, 3488765, 3781643, 3733624, 0, 4899898, 2472166, 0, 2714625, 2472166,
    2337747, 0, 5473774, 5338864, 5331533, 5341631, 5338864, 0, 6080013, 4025835,
    3976876, 4040046, 4025835, 0, 0, 2963217, 2718359, 3011237, 2963217, 2800866,
    0, 4413875, 4372728, 4371281, 4373387, 4372728, 0, 3702615, 4071788, 4064457,
    4074555, 4071788, 5104775, 4019884, 3802879, 3778399, 3809984, 3802879, 3280233, 3877249
  ]

private def w066 : Witness where
  forest := [18, 14, 8, 21, 33, 27, 28, 34, 40]
  weights := [
    3439146, 3111981, 2365599, 4087082, 4053722, 4060817, 4029280, 4053722, 0, 5802789,
    3662529, 3710474, 3418048, 3662529, 0, 4776345, 2468355, 2710440, 0, 2468355,
    2339660, 0, 4172337, 4210173, 4212935, 4202853, 4210173, 0, 0, 4000444,
    4014634, 3951561, 4000444, 0, 0, 3006227, 3054172, 2761746, 3006227, 2837229,
    0, 3703608, 4347462, 4348120, 4346018, 4347462, 5970245, 4372013, 5159290, 5162052,
    5151970, 5159290, 5860604, 5282050, 4121957, 4129052, 4097515, 4121957, 3454782, 4238881
  ]

private def w067 : Witness where
  forest := [18, 14, 8, 21, 33, 27, 34, 40, 46]
  weights := [
    3624674, 3161583, 2371802, 4466279, 4391439, 4398545, 4366959, 4391439, 0, 6602364,
    3733624, 3781643, 3488765, 3733624, 0, 4899898, 2472166, 2714625, 0, 2472166,
    2337747, 0, 5473774, 5338864, 5341631, 5331533, 5338864, 0, 6080013, 4025835,
    4040046, 3976876, 4025835, 0, 0, 2963217, 3011237, 2718359, 2963217, 2800866,
    0, 4413875, 4372728, 4373387, 4371281, 4372728, 0, 3702615, 4071788, 4074555,
    4064457, 4071788, 5104775, 4019884, 3802879, 3809984, 3778399, 3802879, 3280233, 3877249
  ]

private def w068 : Witness where
  forest := [19, 14, 8, 21, 33, 27, 34, 40, 46]
  weights := [
    3624674, 3161583, 2371802, 4466279, 4398545, 4391439, 4391439, 4366959, 0, 6602364,
    3781643, 3733624, 3733624, 3488765, 0, 4899898, 2714625, 2472166, 2472166, 0,
    2337747, 0, 5473774, 5341631, 5338864, 5338864, 5331533, 0, 6080013, 4040046,
    4025835, 4025835, 3976876, 0, 0, 3011237, 2963217, 2963217, 2718359, 2800866,
    0, 4413875, 4373387, 4372728, 4372728, 4371281, 0, 3702615, 4074555, 4071788,
    4071788, 4064457, 5104775, 4019884, 3809984, 3802879, 3802879, 3778399, 3280233, 3877249
  ]

private def w069 : Witness where
  forest := [54, 40, 21, 14, 8, 33, 27, 34, 46]
  weights := [
    3646975, 3273591, 2833748, 4477453, 4408219, 4410027, 4410027, 4410850, 0, 6609902,
    3824221, 3833382, 3833382, 3836840, 0, 4948970, 2857749, 2888340, 2888340, 2897220,
    2784186, 0, 5460383, 5313665, 5322826, 5322826, 5326283, 0, 6039128, 3935073,
    3996256, 3996256, 4014015, 0, 0, 2600815, 2906806, 2906806, 2966814, 2748621,
    0, 4372885, 4279240, 4309831, 4309831, 4318711, 0, 3636203, 3473518, 3779509,
    3779509, 3839517, 4256641, 3696337, 0, 3089379, 3089379, 3392371, 2607430, 3098763
  ]

private def w070 : Witness where
  forest := [55, 40, 21, 14, 8, 33, 27, 34, 46]
  weights := [
    3646975, 3273591, 2833748, 4477453, 4410027, 4408219, 4410850, 4410027, 0, 6609902,
    3833382, 3824221, 3836840, 3833382, 0, 4948970, 2888340, 2857749, 2897220, 2888340,
    2784186, 0, 5460383, 5322826, 5313665, 5326283, 5322826, 0, 6039128, 3996256,
    3935073, 4014015, 3996256, 0, 0, 2906806, 2600815, 2966814, 2906806, 2748621,
    0, 4372885, 4309831, 4279240, 4318711, 4309831, 0, 3636203, 3779509, 3473518,
    3839517, 3779509, 4256641, 3696337, 3089379, 0, 3392371, 3089379, 2607430, 3098763
  ]

private def w071 : Witness where
  forest := [56, 40, 21, 14, 8, 33, 27, 34, 46]
  weights := [
    3646975, 3273591, 2833748, 4477453, 4410027, 4410850, 4408219, 4410027, 0, 6609902,
    3833382, 3836840, 3824221, 3833382, 0, 4948970, 2888340, 2897220, 2857749, 2888340,
    2784186, 0, 5460383, 5322826, 5326283, 5313665, 5322826, 0, 6039128, 3996256,
    4014015, 3935073, 3996256, 0, 0, 2906806, 2966814, 2600815, 2906806, 2748621,
    0, 4372885, 4309831, 4318711, 4279240, 4309831, 0, 3636203, 3779509, 3839517,
    3473518, 3779509, 4256641, 3696337, 3089379, 3392371, 0, 3089379, 2607430, 3098763
  ]

private def w072 : Witness where
  forest := [57, 40, 21, 14, 8, 33, 27, 34, 46]
  weights := [
    3646975, 3273591, 2833748, 4477453, 4410850, 4410027, 4410027, 4408219, 0, 6609902,
    3836840, 3833382, 3833382, 3824221, 0, 4948970, 2897220, 2888340, 2888340, 2857749,
    2784186, 0, 5460383, 5326283, 5322826, 5322826, 5313665, 0, 6039128, 4014015,
    3996256, 3996256, 3935073, 0, 0, 2966814, 2906806, 2906806, 2600815, 2748621,
    0, 4372885, 4318711, 4309831, 4309831, 4279240, 0, 3636203, 3839517, 3779509,
    3779509, 3473518, 4256641, 3696337, 3392371, 3089379, 3089379, 0, 2607430, 3098763
  ]

private def w073 : Witness where
  forest := [58, 40, 21, 14, 8, 33, 27, 34, 46]
  weights := [
    3651889, 3279642, 2836579, 4485067, 4418148, 4418148, 4418148, 4418148, 0, 6627393,
    3844530, 3844530, 3844530, 3844530, 0, 4974760, 2893268, 2893268, 2893268, 2893268,
    2763873, 0, 5477549, 5342335, 5342335, 5342335, 5342335, 0, 6069336, 4030301,
    4030301, 4030301, 4030301, 0, 0, 2928844, 2928844, 2928844, 2928844, 2509512,
    0, 4398494, 4345215, 4345215, 4345215, 4345215, 0, 3671237, 3916082, 3916082,
    3916082, 3916082, 4709462, 3843537, 3210850, 3210850, 3210850, 3210850, 0, 3230625
  ]

private def w074 : Witness where
  forest := [35, 21, 14, 8, 33, 27, 40, 52, 46]
  weights := [
    3721323, 3347498, 2792221, 4599166, 4532602, 4540377, 4540377, 4543312, 0, 6890943,
    3958275, 4010198, 4010198, 4025270, 0, 5366114, 2577247, 2836931, 2836931, 2887858,
    2704626, 0, 5754963, 5634933, 5662429, 5662429, 5670663, 0, 6890943, 4532397,
    4799856, 4799856, 4853717, 0, 5366114, 0, 2647812, 2647812, 2912487, 2419660,
    0, 4599166, 4532602, 4540377, 4540377, 4543312, 0, 3721323, 3958275, 4010198,
    4010198, 4025270, 0, 3347498, 2577247, 2836931, 2836931, 2887858, 2704626, 2792221
  ]

private def w075 : Witness where
  forest := [36, 21, 14, 8, 33, 27, 40, 52, 46]
  weights := [
    3721323, 3347498, 2792221, 4599166, 4540377, 4532602, 4543312, 4540377, 0, 6890943,
    4010198, 3958275, 4025270, 4010198, 0, 5366114, 2836931, 2577247, 2887858, 2836931,
    2704626, 0, 5754963, 5662429, 5634933, 5670663, 5662429, 0, 6890943, 4799856,
    4532397, 4853717, 4799856, 0, 5366114, 2647812, 0, 2912487, 2647812, 2419660,
    0, 4599166, 4540377, 4532602, 4543312, 4540377, 0, 3721323, 4010198, 3958275,
    4025270, 4010198, 0, 3347498, 2836931, 2577247, 2887858, 2836931, 2704626, 2792221
  ]

private def w076 : Witness where
  forest := [37, 21, 14, 8, 33, 27, 40, 52, 46]
  weights := [
    3721323, 3347498, 2792221, 4599166, 4540377, 4543312, 4532602, 4540377, 0, 6890943,
    4010198, 4025270, 3958275, 4010198, 0, 5366114, 2836931, 2887858, 2577247, 2836931,
    2704626, 0, 5754963, 5662429, 5670663, 5634933, 5662429, 0, 6890943, 4799856,
    4853717, 4532397, 4799856, 0, 5366114, 2647812, 2912487, 0, 2647812, 2419660,
    0, 4599166, 4540377, 4543312, 4532602, 4540377, 0, 3721323, 4010198, 4025270,
    3958275, 4010198, 0, 3347498, 2836931, 2887858, 2577247, 2836931, 2704626, 2792221
  ]

private def w077 : Witness where
  forest := [38, 21, 14, 8, 33, 27, 40, 52, 46]
  weights := [
    3721323, 3347498, 2792221, 4599166, 4543312, 4540377, 4540377, 4532602, 0, 6890943,
    4025270, 4010198, 4010198, 3958275, 0, 5366114, 2887858, 2836931, 2836931, 2577247,
    2704626, 0, 5754963, 5670663, 5662429, 5662429, 5634933, 0, 6890943, 4853717,
    4799856, 4799856, 4532397, 0, 5366114, 2912487, 2647812, 2647812, 0, 2419660,
    0, 4599166, 4543312, 4540377, 4540377, 4532602, 0, 3721323, 4025270, 4010198,
    4010198, 3958275, 0, 3347498, 2887858, 2836931, 2836931, 2577247, 2704626, 2792221
  ]

private def w078 : Witness where
  forest := [29, 15, 8, 27, 28, 33, 21, 34, 52]
  weights := [
    3418776, 3841579, 3888869, 3888869, 3821064, 3877746, 3877746, 3894199, 0, 4979382,
    3508785, 3800755, 3800755, 3859552, 4979382, 0, 3821064, 3877746, 3877746, 3894199,
    3418776, 0, 3841579, 3508785, 3800755, 3800755, 3859552, 0, 0, 0,
    2920484, 2920484, 3218404, 0, 0, 3508785, 3800755, 3800755, 3859552, 3841579,
    4979382, 3418776, 3821064, 3877746, 3877746, 3894199, 4979382, 3888869, 3508785, 3800755,
    3800755, 3859552, 0, 3841579, 3821064, 3877746, 3877746, 3894199, 3888869, 3418776
  ]

private def w079 : Witness where
  forest := [30, 15, 8, 27, 28, 33, 21, 34, 52]
  weights := [
    3418776, 3841579, 3888869, 3888869, 3877746, 3821064, 3894199, 3877746, 0, 4979382,
    3800755, 3508785, 3859552, 3800755, 4979382, 0, 3877746, 3821064, 3894199, 3877746,
    3418776, 0, 3841579, 3800755, 3508785, 3859552, 3800755, 0, 0, 2920484,
    0, 3218404, 2920484, 0, 0, 3800755, 3508785, 3859552, 3800755, 3841579,
    4979382, 3418776, 3877746, 3821064, 3894199, 3877746, 4979382, 3888869, 3800755, 3508785,
    3859552, 3800755, 0, 3841579, 3877746, 3821064, 3894199, 3877746, 3888869, 3418776
  ]

private def w080 : Witness where
  forest := [31, 15, 8, 27, 28, 33, 21, 34, 52]
  weights := [
    3418776, 3841579, 3888869, 3888869, 3877746, 3894199, 3821064, 3877746, 0, 4979382,
    3800755, 3859552, 3508785, 3800755, 4979382, 0, 3877746, 3894199, 3821064, 3877746,
    3418776, 0, 3841579, 3800755, 3859552, 3508785, 3800755, 0, 0, 2920484,
    3218404, 0, 2920484, 0, 0, 3800755, 3859552, 3508785, 3800755, 3841579,
    4979382, 3418776, 3877746, 3894199, 3821064, 3877746, 4979382, 3888869, 3800755, 3859552,
    3508785, 3800755, 0, 3841579, 3877746, 3894199, 3821064, 3877746, 3888869, 3418776
  ]

private def w081 : Witness where
  forest := [54, 40, 21, 33, 15, 8, 27, 52, 46]
  weights := [
    3702615, 4019884, 3877249, 4413875, 4371281, 4372728, 4372728, 4373387, 0, 6080013,
    4064457, 4071788, 4071788, 4074555, 5104775, 0, 3778399, 3802879, 3802879, 3809984,
    3280233, 0, 5473774, 5331533, 5338864, 5338864, 5341631, 0, 6602364, 3976876,
    4025835, 4025835, 4040046, 0, 4899898, 2718359, 2963217, 2963217, 3011237, 2800866,
    0, 4466279, 4366959, 4391439, 4391439, 4398545, 0, 3624674, 3488765, 3733624,
    3733624, 3781643, 0, 3161583, 0, 2472166, 2472166, 2714625, 2337747, 2371802
  ]

private def w082 : Witness where
  forest := [55, 40, 21, 33, 15, 8, 27, 52, 46]
  weights := [
    3702615, 4019884, 3877249, 4413875, 4372728, 4371281, 4373387, 4372728, 0, 6080013,
    4071788, 4064457, 4074555, 4071788, 5104775, 0, 3802879, 3778399, 3809984, 3802879,
    3280233, 0, 5473774, 5338864, 5331533, 5341631, 5338864, 0, 6602364, 4025835,
    3976876, 4040046, 4025835, 0, 4899898, 2963217, 2718359, 3011237, 2963217, 2800866,
    0, 4466279, 4391439, 4366959, 4398545, 4391439, 0, 3624674, 3733624, 3488765,
    3781643, 3733624, 0, 3161583, 2472166, 0, 2714625, 2472166, 2337747, 2371802
  ]

private def w083 : Witness where
  forest := [56, 40, 21, 33, 15, 8, 27, 52, 46]
  weights := [
    3702615, 4019884, 3877249, 4413875, 4372728, 4373387, 4371281, 4372728, 0, 6080013,
    4071788, 4074555, 4064457, 4071788, 5104775, 0, 3802879, 3809984, 3778399, 3802879,
    3280233, 0, 5473774, 5338864, 5341631, 5331533, 5338864, 0, 6602364, 4025835,
    4040046, 3976876, 4025835, 0, 4899898, 2963217, 3011237, 2718359, 2963217, 2800866,
    0, 4466279, 4391439, 4398545, 4366959, 4391439, 0, 3624674, 3733624, 3781643,
    3488765, 3733624, 0, 3161583, 2472166, 2714625, 0, 2472166, 2337747, 2371802
  ]

private def w084 : Witness where
  forest := [57, 40, 21, 33, 15, 8, 27, 52, 46]
  weights := [
    3702615, 4019884, 3877249, 4413875, 4373387, 4372728, 4372728, 4371281, 0, 6080013,
    4074555, 4071788, 4071788, 4064457, 5104775, 0, 3809984, 3802879, 3802879, 3778399,
    3280233, 0, 5473774, 5341631, 5338864, 5338864, 5331533, 0, 6602364, 4040046,
    4025835, 4025835, 3976876, 0, 4899898, 3011237, 2963217, 2963217, 2718359, 2800866,
    0, 4466279, 4398545, 4391439, 4391439, 4366959, 0, 3624674, 3781643, 3733624,
    3733624, 3488765, 0, 3161583, 2714625, 2472166, 2472166, 0, 2337747, 2371802
  ]

private def w085 : Witness where
  forest := [54, 40, 21, 52, 34, 15, 8, 27, 46]
  weights := [
    3703608, 4172337, 4087082, 4372013, 4346018, 4347462, 4347462, 4348120, 0, 5970245,
    4202853, 4210173, 4210173, 4212935, 5802789, 0, 4029280, 4053722, 4053722, 4060817,
    3439146, 0, 5282050, 5151970, 5159290, 5159290, 5162052, 0, 5860604, 3951561,
    4000444, 4000444, 4014634, 4776345, 0, 3418048, 3662529, 3662529, 3710474, 3111981,
    0, 4238881, 4097515, 4121957, 4121957, 4129052, 0, 3454782, 2761746, 3006227,
    3006227, 3054172, 0, 2837229, 0, 2468355, 2468355, 2710440, 2365599, 2339660
  ]

private def w086 : Witness where
  forest := [57, 40, 21, 52, 34, 15, 8, 27, 46]
  weights := [
    3703608, 4172337, 4087082, 4372013, 4348120, 4347462, 4347462, 4346018, 0, 5970245,
    4212935, 4210173, 4210173, 4202853, 5802789, 0, 4060817, 4053722, 4053722, 4029280,
    3439146, 0, 5282050, 5162052, 5159290, 5159290, 5151970, 0, 5860604, 4014634,
    4000444, 4000444, 3951561, 4776345, 0, 3710474, 3662529, 3662529, 3418048, 3111981,
    0, 4238881, 4129052, 4121957, 4121957, 4097515, 0, 3454782, 3054172, 3006227,
    3006227, 2761746, 0, 2837229, 2710440, 2468355, 2468355, 0, 2365599, 2339660
  ]

private def w087 : Witness where
  forest := [35, 33, 15, 14, 27, 9, 28, 34, 52]
  weights := [
    3826077, 3856436, 3354498, 3272712, 3745443, 3757105, 3757105, 3761506, 4957861, 0,
    3751172, 3829055, 3829055, 3851663, 0, 0, 3417686, 3807204, 3807204, 3883592,
    3812511, 4658161, 2952881, 3012671, 3053914, 3053914, 3066265, 0, 0, 2754121,
    3155301, 3155301, 3236090, 0, 0, 0, 3971630, 3971630, 4368634, 4049700,
    4658161, 3272712, 3745443, 3757105, 3757105, 3761506, 4957861, 3826077, 3751172, 3829055,
    3829055, 3851663, 0, 3856436, 3417686, 3807204, 3807204, 3883592, 3812511, 3354498
  ]

private def w088 : Witness where
  forest := [36, 33, 15, 14, 27, 9, 28, 34, 52]
  weights := [
    3826077, 3856436, 3354498, 3272712, 3757105, 3745443, 3761506, 3757105, 4957861, 0,
    3829055, 3751172, 3851663, 3829055, 0, 0, 3807204, 3417686, 3883592, 3807204,
    3812511, 4658161, 2952881, 3053914, 3012671, 3066265, 3053914, 0, 0, 3155301,
    2754121, 3236090, 3155301, 0, 0, 3971630, 0, 4368634, 3971630, 4049700,
    4658161, 3272712, 3757105, 3745443, 3761506, 3757105, 4957861, 3826077, 3829055, 3751172,
    3851663, 3829055, 0, 3856436, 3807204, 3417686, 3883592, 3807204, 3812511, 3354498
  ]

private def w089 : Witness where
  forest := [37, 33, 15, 14, 27, 9, 28, 34, 52]
  weights := [
    3826077, 3856436, 3354498, 3272712, 3757105, 3761506, 3745443, 3757105, 4957861, 0,
    3829055, 3851663, 3751172, 3829055, 0, 0, 3807204, 3883592, 3417686, 3807204,
    3812511, 4658161, 2952881, 3053914, 3066265, 3012671, 3053914, 0, 0, 3155301,
    3236090, 2754121, 3155301, 0, 0, 3971630, 4368634, 0, 3971630, 4049700,
    4658161, 3272712, 3757105, 3761506, 3745443, 3757105, 4957861, 3826077, 3829055, 3851663,
    3751172, 3829055, 0, 3856436, 3807204, 3883592, 3417686, 3807204, 3812511, 3354498
  ]

private def w090 : Witness where
  forest := [38, 33, 15, 14, 27, 9, 28, 34, 52]
  weights := [
    3826077, 3856436, 3354498, 3272712, 3761506, 3757105, 3757105, 3745443, 4957861, 0,
    3851663, 3829055, 3829055, 3751172, 0, 0, 3883592, 3807204, 3807204, 3417686,
    3812511, 4658161, 2952881, 3066265, 3053914, 3053914, 3012671, 0, 0, 3236090,
    3155301, 3155301, 2754121, 0, 0, 4368634, 3971630, 3971630, 0, 4049700,
    4658161, 3272712, 3761506, 3757105, 3757105, 3745443, 4957861, 3826077, 3851663, 3829055,
    3829055, 3751172, 0, 3856436, 3883592, 3807204, 3807204, 3417686, 3812511, 3354498
  ]

private def w091 : Witness where
  forest := [42, 28, 9, 27, 15, 14, 33, 46, 52]
  weights := [
    3877249, 4019884, 3702615, 3280233, 3778399, 3802879, 3802879, 3809984, 5104775, 0,
    4064457, 4071788, 4071788, 4074555, 0, 0, 4371281, 4372728, 4372728, 4373387,
    4413875, 6080013, 2800866, 2718359, 2963217, 2963217, 3011237, 0, 0, 3976876,
    4025835, 4025835, 4040046, 0, 4899898, 5331533, 5338864, 5338864, 5341631, 5473774,
    6602364, 2337747, 0, 2472166, 2472166, 2714625, 0, 2371802, 3488765, 3733624,
    3733624, 3781643, 0, 3161583, 4366959, 4391439, 4391439, 4398545, 4466279, 3624674
  ]

private def w092 : Witness where
  forest := [43, 28, 9, 27, 15, 14, 33, 46, 52]
  weights := [
    3877249, 4019884, 3702615, 3280233, 3802879, 3778399, 3809984, 3802879, 5104775, 0,
    4071788, 4064457, 4074555, 4071788, 0, 0, 4372728, 4371281, 4373387, 4372728,
    4413875, 6080013, 2800866, 2963217, 2718359, 3011237, 2963217, 0, 0, 4025835,
    3976876, 4040046, 4025835, 0, 4899898, 5338864, 5331533, 5341631, 5338864, 5473774,
    6602364, 2337747, 2472166, 0, 2714625, 2472166, 0, 2371802, 3733624, 3488765,
    3781643, 3733624, 0, 3161583, 4391439, 4366959, 4398545, 4391439, 4466279, 3624674
  ]

private def w093 : Witness where
  forest := [44, 28, 9, 27, 15, 14, 33, 46, 52]
  weights := [
    3877249, 4019884, 3702615, 3280233, 3802879, 3809984, 3778399, 3802879, 5104775, 0,
    4071788, 4074555, 4064457, 4071788, 0, 0, 4372728, 4373387, 4371281, 4372728,
    4413875, 6080013, 2800866, 2963217, 3011237, 2718359, 2963217, 0, 0, 4025835,
    4040046, 3976876, 4025835, 0, 4899898, 5338864, 5341631, 5331533, 5338864, 5473774,
    6602364, 2337747, 2472166, 2714625, 0, 2472166, 0, 2371802, 3733624, 3781643,
    3488765, 3733624, 0, 3161583, 4391439, 4398545, 4366959, 4391439, 4466279, 3624674
  ]

private def w094 : Witness where
  forest := [45, 28, 9, 27, 15, 14, 33, 46, 52]
  weights := [
    3877249, 4019884, 3702615, 3280233, 3809984, 3802879, 3802879, 3778399, 5104775, 0,
    4074555, 4071788, 4071788, 4064457, 0, 0, 4373387, 4372728, 4372728, 4371281,
    4413875, 6080013, 2800866, 3011237, 2963217, 2963217, 2718359, 0, 0, 4040046,
    4025835, 4025835, 3976876, 0, 4899898, 5341631, 5338864, 5338864, 5331533, 5473774,
    6602364, 2337747, 2714625, 2472166, 2472166, 0, 0, 2371802, 3781643, 3733624,
    3733624, 3488765, 0, 3161583, 4398545, 4391439, 4391439, 4366959, 4466279, 3624674
  ]

private def w095 : Witness where
  forest := [47, 28, 9, 27, 15, 14, 33, 46, 52]
  weights := [
    3886802, 4025554, 3704798, 3291269, 3814403, 3814403, 3814403, 3814403, 5116232, 0,
    4078447, 4078447, 4078447, 4078447, 0, 0, 4375710, 4375710, 4375710, 4375710,
    4416429, 6084897, 2833708, 2994633, 2994633, 2994633, 2994633, 0, 0, 4040198,
    4040198, 4040198, 4040198, 0, 4930859, 5344438, 5344438, 5344438, 5344438, 5478488,
    6611552, 2319245, 2455111, 2455111, 2455111, 2455111, 0, 0, 3733315, 3733315,
    3733315, 3733315, 0, 2932503, 4393065, 4393065, 4393065, 4393065, 4468006, 3603461
  ]

private def w096 : Witness where
  forest := [48, 46, 28, 9, 27, 15, 14, 33, 52]
  weights := [
    3874755, 3996425, 3677528, 3288664, 3793340, 3802790, 3802790, 3806357, 5084736, 0,
    3998727, 4032150, 4032150, 4042160, 0, 0, 4320726, 4330177, 4330177, 4333744,
    4371995, 5990638, 2873101, 2941680, 3004797, 3004797, 3023118, 0, 0, 3504756,
    3829873, 3829873, 3895345, 0, 4272042, 5153763, 5216880, 5216880, 5235201, 5361803,
    6348585, 2703857, 2443957, 2759623, 2759623, 2821528, 0, 2685642, 0, 3218616,
    3218616, 3540349, 0, 2680156, 3883501, 4199167, 4199167, 4261072, 4305420, 3452894
  ]

private def w097 : Witness where
  forest := [49, 46, 28, 9, 27, 15, 14, 33, 52]
  weights := [
    3874755, 3996425, 3677528, 3288664, 3802790, 3793340, 3806357, 3802790, 5084736, 0,
    4032150, 3998727, 4042160, 4032150, 0, 0, 4330177, 4320726, 4333744, 4330177,
    4371995, 5990638, 2873101, 3004797, 2941680, 3023118, 3004797, 0, 0, 3829873,
    3504756, 3895345, 3829873, 0, 4272042, 5216880, 5153763, 5235201, 5216880, 5361803,
    6348585, 2703857, 2759623, 2443957, 2821528, 2759623, 0, 2685642, 3218616, 0,
    3540349, 3218616, 0, 2680156, 4199167, 3883501, 4261072, 4199167, 4305420, 3452894
  ]

private def w098 : Witness where
  forest := [50, 46, 28, 9, 27, 15, 14, 33, 52]
  weights := [
    3874755, 3996425, 3677528, 3288664, 3802790, 3806357, 3793340, 3802790, 5084736, 0,
    4032150, 4042160, 3998727, 4032150, 0, 0, 4330177, 4333744, 4320726, 4330177,
    4371995, 5990638, 2873101, 3004797, 3023118, 2941680, 3004797, 0, 0, 3829873,
    3895345, 3504756, 3829873, 0, 4272042, 5216880, 5235201, 5153763, 5216880, 5361803,
    6348585, 2703857, 2759623, 2821528, 2443957, 2759623, 0, 2685642, 3218616, 3540349,
    0, 3218616, 0, 2680156, 4199167, 4261072, 3883501, 4199167, 4305420, 3452894
  ]

private def w099 : Witness where
  forest := [51, 46, 28, 9, 27, 15, 14, 33, 52]
  weights := [
    3874755, 3996425, 3677528, 3288664, 3806357, 3802790, 3802790, 3793340, 5084736, 0,
    4042160, 4032150, 4032150, 3998727, 0, 0, 4333744, 4330177, 4330177, 4320726,
    4371995, 5990638, 2873101, 3023118, 3004797, 3004797, 2941680, 0, 0, 3895345,
    3829873, 3829873, 3504756, 0, 4272042, 5235201, 5216880, 5216880, 5153763, 5361803,
    6348585, 2703857, 2821528, 2759623, 2759623, 2443957, 0, 2685642, 3540349, 3218616,
    3218616, 0, 0, 2680156, 4261072, 4199167, 4199167, 3883501, 4305420, 3452894
  ]

private def w100 : Witness where
  forest := [42, 28, 9, 46, 34, 15, 14, 33, 52]
  weights := [
    4087082, 4172337, 3703608, 3439146, 4029280, 4053722, 4053722, 4060817, 5802789, 0,
    4202853, 4210173, 4210173, 4212935, 0, 0, 4346018, 4347462, 4347462, 4348120,
    4372013, 5970245, 3111981, 3418048, 3662529, 3662529, 3710474, 4776345, 0, 3951561,
    4000444, 4000444, 4014634, 0, 0, 5151970, 5159290, 5159290, 5162052, 5282050,
    5860604, 2365599, 0, 2468355, 2468355, 2710440, 0, 2339660, 2761746, 3006227,
    3006227, 3054172, 0, 2837229, 4097515, 4121957, 4121957, 4129052, 4238881, 3454782
  ]

private def w101 : Witness where
  forest := [43, 28, 9, 46, 34, 15, 14, 33, 52]
  weights := [
    4087082, 4172337, 3703608, 3439146, 4053722, 4029280, 4060817, 4053722, 5802789, 0,
    4210173, 4202853, 4212935, 4210173, 0, 0, 4347462, 4346018, 4348120, 4347462,
    4372013, 5970245, 3111981, 3662529, 3418048, 3710474, 3662529, 4776345, 0, 4000444,
    3951561, 4014634, 4000444, 0, 0, 5159290, 5151970, 5162052, 5159290, 5282050,
    5860604, 2365599, 2468355, 0, 2710440, 2468355, 0, 2339660, 3006227, 2761746,
    3054172, 3006227, 0, 2837229, 4121957, 4097515, 4129052, 4121957, 4238881, 3454782
  ]

private def w102 : Witness where
  forest := [44, 28, 9, 46, 34, 15, 14, 33, 52]
  weights := [
    4087082, 4172337, 3703608, 3439146, 4053722, 4060817, 4029280, 4053722, 5802789, 0,
    4210173, 4212935, 4202853, 4210173, 0, 0, 4347462, 4348120, 4346018, 4347462,
    4372013, 5970245, 3111981, 3662529, 3710474, 3418048, 3662529, 4776345, 0, 4000444,
    4014634, 3951561, 4000444, 0, 0, 5159290, 5162052, 5151970, 5159290, 5282050,
    5860604, 2365599, 2468355, 2710440, 0, 2468355, 0, 2339660, 3006227, 3054172,
    2761746, 3006227, 0, 2837229, 4121957, 4129052, 4097515, 4121957, 4238881, 3454782
  ]

private def w103 : Witness where
  forest := [53, 46, 28, 9, 27, 15, 33, 21, 52]
  weights := [
    4249294, 5279051, 4365477, 3473613, 4137185, 4137185, 4137185, 4137185, 5866408, 0,
    5150653, 5150653, 5150653, 5150653, 5961782, 0, 4336852, 4336852, 4336852, 4336852,
    3694027, 0, 2929188, 3078079, 3078079, 3078079, 3078079, 0, 0, 3931355,
    3931355, 3931355, 3931355, 0, 4595927, 4162049, 4162049, 4162049, 4162049, 4128621,
    5692964, 2718989, 2779245, 2779245, 2779245, 2779245, 0, 2442450, 3268612, 3268612,
    3268612, 3268612, 0, 0, 3917031, 3917031, 3917031, 3917031, 3975091, 3047855
  ]

private def w104 : Witness where
  forest := [54, 40, 21, 52, 34, 15, 27, 9, 46]
  weights := [
    4413875, 5473774, 4466279, 3702615, 4371281, 4372728, 4372728, 4373387, 6080013, 0,
    5331533, 5338864, 5338864, 5341631, 6602364, 0, 4366959, 4391439, 4391439, 4398545,
    3624674, 0, 4019884, 4064457, 4071788, 4071788, 4074555, 0, 5104775, 3976876,
    4025835, 4025835, 4040046, 4899898, 0, 3488765, 3733624, 3733624, 3781643, 3161583,
    0, 3877249, 3778399, 3802879, 3802879, 3809984, 0, 3280233, 2718359, 2963217,
    2963217, 3011237, 0, 2800866, 0, 2472166, 2472166, 2714625, 2371802, 2337747
  ]

private def w105 : Witness where
  forest := [55, 40, 21, 52, 34, 15, 27, 9, 46]
  weights := [
    4413875, 5473774, 4466279, 3702615, 4372728, 4371281, 4373387, 4372728, 6080013, 0,
    5338864, 5331533, 5341631, 5338864, 6602364, 0, 4391439, 4366959, 4398545, 4391439,
    3624674, 0, 4019884, 4071788, 4064457, 4074555, 4071788, 0, 5104775, 4025835,
    3976876, 4040046, 4025835, 4899898, 0, 3733624, 3488765, 3781643, 3733624, 3161583,
    0, 3877249, 3802879, 3778399, 3809984, 3802879, 0, 3280233, 2963217, 2718359,
    3011237, 2963217, 0, 2800866, 2472166, 0, 2714625, 2472166, 2371802, 2337747
  ]

private def w106 : Witness where
  forest := [56, 40, 21, 52, 34, 15, 27, 9, 46]
  weights := [
    4413875, 5473774, 4466279, 3702615, 4372728, 4373387, 4371281, 4372728, 6080013, 0,
    5338864, 5341631, 5331533, 5338864, 6602364, 0, 4391439, 4398545, 4366959, 4391439,
    3624674, 0, 4019884, 4071788, 4074555, 4064457, 4071788, 0, 5104775, 4025835,
    4040046, 3976876, 4025835, 4899898, 0, 3733624, 3781643, 3488765, 3733624, 3161583,
    0, 3877249, 3802879, 3809984, 3778399, 3802879, 0, 3280233, 2963217, 3011237,
    2718359, 2963217, 0, 2800866, 2472166, 2714625, 0, 2472166, 2371802, 2337747
  ]

private def w107 : Witness where
  forest := [57, 40, 21, 52, 34, 15, 27, 9, 46]
  weights := [
    4413875, 5473774, 4466279, 3702615, 4373387, 4372728, 4372728, 4371281, 6080013, 0,
    5341631, 5338864, 5338864, 5331533, 6602364, 0, 4398545, 4391439, 4391439, 4366959,
    3624674, 0, 4019884, 4074555, 4071788, 4071788, 4064457, 0, 5104775, 4040046,
    4025835, 4025835, 3976876, 4899898, 0, 3781643, 3733624, 3733624, 3488765, 3161583,
    0, 3877249, 3809984, 3802879, 3802879, 3778399, 0, 3280233, 3011237, 2963217,
    2963217, 2718359, 0, 2800866, 2714625, 2472166, 2472166, 0, 2371802, 2337747
  ]

private def w108 : Witness where
  forest := [58, 40, 21, 52, 34, 15, 27, 9, 46]
  weights := [
    4416429, 5478488, 4468006, 3704798, 4375710, 4375710, 4375710, 4375710, 6084897, 0,
    5344438, 5344438, 5344438, 5344438, 6611552, 0, 4393065, 4393065, 4393065, 4393065,
    3603461, 0, 4025554, 4078447, 4078447, 4078447, 4078447, 0, 5116232, 4040198,
    4040198, 4040198, 4040198, 4930859, 0, 3733315, 3733315, 3733315, 3733315, 2932503,
    0, 3886802, 3814403, 3814403, 3814403, 3814403, 0, 3291269, 2994633, 2994633,
    2994633, 2994633, 0, 2833708, 2455111, 2455111, 2455111, 2455111, 0, 2319245
  ]

private def w109 : Witness where
  forest := [42, 28, 9, 46, 34, 15, 33, 21, 52]
  weights := [
    4466279, 5473774, 4413875, 3624674, 4366959, 4391439, 4391439, 4398545, 6602364, 0,
    5331533, 5338864, 5338864, 5341631, 6080013, 0, 4371281, 4372728, 4372728, 4373387,
    3702615, 0, 3161583, 3488765, 3733624, 3733624, 3781643, 4899898, 0, 3976876,
    4025835, 4025835, 4040046, 0, 0, 4064457, 4071788, 4071788, 4074555, 4019884,
    5104775, 2371802, 0, 2472166, 2472166, 2714625, 0, 2337747, 2718359, 2963217,
    2963217, 3011237, 0, 2800866, 3778399, 3802879, 3802879, 3809984, 3877249, 3280233
  ]

private def w110 : Witness where
  forest := [43, 28, 9, 46, 34, 15, 33, 21, 52]
  weights := [
    4466279, 5473774, 4413875, 3624674, 4391439, 4366959, 4398545, 4391439, 6602364, 0,
    5338864, 5331533, 5341631, 5338864, 6080013, 0, 4372728, 4371281, 4373387, 4372728,
    3702615, 0, 3161583, 3733624, 3488765, 3781643, 3733624, 4899898, 0, 4025835,
    3976876, 4040046, 4025835, 0, 0, 4071788, 4064457, 4074555, 4071788, 4019884,
    5104775, 2371802, 2472166, 0, 2714625, 2472166, 0, 2337747, 2963217, 2718359,
    3011237, 2963217, 0, 2800866, 3802879, 3778399, 3809984, 3802879, 3877249, 3280233
  ]

private def w111 : Witness where
  forest := [44, 28, 9, 46, 34, 15, 33, 21, 52]
  weights := [
    4466279, 5473774, 4413875, 3624674, 4391439, 4398545, 4366959, 4391439, 6602364, 0,
    5338864, 5341631, 5331533, 5338864, 6080013, 0, 4372728, 4373387, 4371281, 4372728,
    3702615, 0, 3161583, 3733624, 3781643, 3488765, 3733624, 4899898, 0, 4025835,
    4040046, 3976876, 4025835, 0, 0, 4071788, 4074555, 4064457, 4071788, 4019884,
    5104775, 2371802, 2472166, 2714625, 0, 2472166, 0, 2337747, 2963217, 3011237,
    2718359, 2963217, 0, 2800866, 3802879, 3809984, 3778399, 3802879, 3877249, 3280233
  ]

private def w112 : Witness where
  forest := [45, 28, 9, 46, 34, 15, 33, 21, 52]
  weights := [
    4466279, 5473774, 4413875, 3624674, 4398545, 4391439, 4391439, 4366959, 6602364, 0,
    5341631, 5338864, 5338864, 5331533, 6080013, 0, 4373387, 4372728, 4372728, 4371281,
    3702615, 0, 3161583, 3781643, 3733624, 3733624, 3488765, 4899898, 0, 4040046,
    4025835, 4025835, 3976876, 0, 0, 4074555, 4071788, 4071788, 4064457, 4019884,
    5104775, 2371802, 2714625, 2472166, 2472166, 0, 0, 2337747, 3011237, 2963217,
    2963217, 2718359, 0, 2800866, 3809984, 3802879, 3802879, 3778399, 3877249, 3280233
  ]

private def w113 : Witness where
  forest := [54, 52, 34, 15, 33, 21, 46, 28, 9]
  weights := [
    4477453, 5460383, 4372885, 3646975, 4408219, 4410027, 4410027, 4410850, 6609902, 0,
    5313665, 5322826, 5322826, 5326283, 6039128, 0, 4279240, 4309831, 4309831, 4318711,
    3636203, 0, 3273591, 3824221, 3833382, 3833382, 3836840, 4948970, 0, 3935073,
    3996256, 3996256, 4014015, 0, 0, 3473518, 3779509, 3779509, 3839517, 3696337,
    4256641, 2833748, 2857749, 2888340, 2888340, 2897220, 0, 2784186, 2600815, 2906806,
    2906806, 2966814, 0, 2748621, 0, 3089379, 3089379, 3392371, 3098763, 2607430
  ]

private def w114 : Witness where
  forest := [55, 52, 34, 15, 33, 21, 46, 28, 9]
  weights := [
    4477453, 5460383, 4372885, 3646975, 4410027, 4408219, 4410850, 4410027, 6609902, 0,
    5322826, 5313665, 5326283, 5322826, 6039128, 0, 4309831, 4279240, 4318711, 4309831,
    3636203, 0, 3273591, 3833382, 3824221, 3836840, 3833382, 4948970, 0, 3996256,
    3935073, 4014015, 3996256, 0, 0, 3779509, 3473518, 3839517, 3779509, 3696337,
    4256641, 2833748, 2888340, 2857749, 2897220, 2888340, 0, 2784186, 2906806, 2600815,
    2966814, 2906806, 0, 2748621, 3089379, 0, 3392371, 3089379, 3098763, 2607430
  ]

private def w115 : Witness where
  forest := [56, 52, 34, 15, 33, 21, 46, 28, 9]
  weights := [
    4477453, 5460383, 4372885, 3646975, 4410027, 4410850, 4408219, 4410027, 6609902, 0,
    5322826, 5326283, 5313665, 5322826, 6039128, 0, 4309831, 4318711, 4279240, 4309831,
    3636203, 0, 3273591, 3833382, 3836840, 3824221, 3833382, 4948970, 0, 3996256,
    4014015, 3935073, 3996256, 0, 0, 3779509, 3839517, 3473518, 3779509, 3696337,
    4256641, 2833748, 2888340, 2897220, 2857749, 2888340, 0, 2784186, 2906806, 2966814,
    2600815, 2906806, 0, 2748621, 3089379, 3392371, 0, 3089379, 3098763, 2607430
  ]

private def w116 : Witness where
  forest := [57, 52, 34, 15, 33, 21, 46, 28, 9]
  weights := [
    4477453, 5460383, 4372885, 3646975, 4410850, 4410027, 4410027, 4408219, 6609902, 0,
    5326283, 5322826, 5322826, 5313665, 6039128, 0, 4318711, 4309831, 4309831, 4279240,
    3636203, 0, 3273591, 3836840, 3833382, 3833382, 3824221, 4948970, 0, 4014015,
    3996256, 3996256, 3935073, 0, 0, 3839517, 3779509, 3779509, 3473518, 3696337,
    4256641, 2833748, 2897220, 2888340, 2888340, 2857749, 0, 2784186, 2966814, 2906806,
    2906806, 2600815, 0, 2748621, 3392371, 3089379, 3089379, 0, 3098763, 2607430
  ]

private def w117 : Witness where
  forest := [59, 52, 34, 15, 33, 21, 46, 28, 9]
  weights := [
    4485067, 5477549, 4398494, 3651889, 4418148, 4418148, 4418148, 4418148, 6627393, 0,
    5342335, 5342335, 5342335, 5342335, 6069336, 0, 4345215, 4345215, 4345215, 4345215,
    3671237, 0, 3279642, 3844530, 3844530, 3844530, 3844530, 4974760, 0, 4030301,
    4030301, 4030301, 4030301, 0, 0, 3916082, 3916082, 3916082, 3916082, 3843537,
    4709462, 2836579, 2893268, 2893268, 2893268, 2893268, 0, 2763873, 2928844, 2928844,
    2928844, 2928844, 0, 2509512, 3210850, 3210850, 3210850, 3210850, 3230625, 0
  ]

private def w118 : Witness where
  forest := [48, 34, 15, 46, 28, 9, 52, 40, 21]
  weights := [
    4599166, 5754963, 4599166, 3721323, 4532602, 4540377, 4540377, 4543312, 6890943, 0,
    5634933, 5662429, 5662429, 5670663, 6890943, 0, 4532602, 4540377, 4540377, 4543312,
    3721323, 0, 3347498, 3958275, 4010198, 4010198, 4025270, 5366114, 0, 4532397,
    4799856, 4799856, 4853717, 5366114, 0, 3958275, 4010198, 4010198, 4025270, 3347498,
    0, 2792221, 2577247, 2836931, 2836931, 2887858, 0, 2704626, 0, 2647812,
    2647812, 2912487, 0, 2419660, 2577247, 2836931, 2836931, 2887858, 2792221, 2704626
  ]

private def w119 : Witness where
  forest := [49, 34, 15, 46, 28, 9, 52, 40, 21]
  weights := [
    4599166, 5754963, 4599166, 3721323, 4540377, 4532602, 4543312, 4540377, 6890943, 0,
    5662429, 5634933, 5670663, 5662429, 6890943, 0, 4540377, 4532602, 4543312, 4540377,
    3721323, 0, 3347498, 4010198, 3958275, 4025270, 4010198, 5366114, 0, 4799856,
    4532397, 4853717, 4799856, 5366114, 0, 4010198, 3958275, 4025270, 4010198, 3347498,
    0, 2792221, 2836931, 2577247, 2887858, 2836931, 0, 2704626, 2647812, 0,
    2912487, 2647812, 0, 2419660, 2836931, 2577247, 2887858, 2836931, 2792221, 2704626
  ]

private def w120 : Witness where
  forest := [50, 34, 15, 46, 28, 9, 52, 40, 21]
  weights := [
    4599166, 5754963, 4599166, 3721323, 4540377, 4543312, 4532602, 4540377, 6890943, 0,
    5662429, 5670663, 5634933, 5662429, 6890943, 0, 4540377, 4543312, 4532602, 4540377,
    3721323, 0, 3347498, 4010198, 4025270, 3958275, 4010198, 5366114, 0, 4799856,
    4853717, 4532397, 4799856, 5366114, 0, 4010198, 4025270, 3958275, 4010198, 3347498,
    0, 2792221, 2836931, 2887858, 2577247, 2836931, 0, 2704626, 2647812, 2912487,
    0, 2647812, 0, 2419660, 2836931, 2887858, 2577247, 2836931, 2792221, 2704626
  ]

private def w121 : Witness where
  forest := [51, 34, 15, 46, 28, 9, 52, 40, 21]
  weights := [
    4599166, 5754963, 4599166, 3721323, 4543312, 4540377, 4540377, 4532602, 6890943, 0,
    5670663, 5662429, 5662429, 5634933, 6890943, 0, 4543312, 4540377, 4540377, 4532602,
    3721323, 0, 3347498, 4025270, 4010198, 4010198, 3958275, 5366114, 0, 4853717,
    4799856, 4799856, 4532397, 5366114, 0, 4025270, 4010198, 4010198, 3958275, 3347498,
    0, 2792221, 2887858, 2836931, 2836931, 2577247, 0, 2704626, 2912487, 2647812,
    2647812, 0, 0, 2419660, 2887858, 2836931, 2836931, 2577247, 2792221, 2704626
  ]

private def witnessPages : List (List Witness) := [
  [w000, w001, w002, w003, w004, w005, w006, w007, w008, w009, w010, w011, w012, w013, w014, w015],
  [w016, w017, w018, w019, w020, w021, w022, w023, w024, w025, w026, w027, w028, w029, w030, w031],
  [w032, w033, w034, w035, w036, w037, w038, w039, w040, w041, w042, w043, w044, w045, w046, w047],
  [w048, w049, w050, w051, w052, w053, w054, w055, w056, w057, w058, w059, w060, w061, w062, w063],
  [w064, w065, w066, w067, w068, w069, w070, w071, w072, w073, w074, w075, w076, w077, w078, w079],
  [w080, w081, w082, w083, w084, w085, w086, w087, w088, w089, w090, w091, w092, w093, w094, w095],
  [w096, w097, w098, w099, w100, w101, w102, w103, w104, w105, w106, w107, w108, w109, w110, w111],
  [w112, w113, w114, w115, w116, w117, w118, w119, w120, w121]
]

private def choicePages : List (List Nat) := [
  [0, 0, 4, 4, 7, 7, 10, 13, 1, 10, 13, 15, 15, 17, 17, 19],
  [21, 2, 19, 21, 49, 49, 50, 50, 51, 52, 3, 51, 52, 3, 6, 6],
  [9, 9, 12, 14, 31, 12, 14, 5, 5, 5, 16, 32, 5, 8, 18, 33],
  [11, 20, 34, 8, 11, 22, 35, 15, 15, 15, 23, 27, 15, 17, 24, 28],
  [19, 25, 29, 17, 19, 26, 30, 62, 62, 62, 63, 53, 62, 64, 65, 54],
  [66, 67, 55, 64, 66, 68, 56, 63, 65, 67, 68, 57, 36, 36, 37, 37],
  [38, 39, 44, 38, 39, 36, 36, 36, 40, 45, 36, 37, 41, 46, 38, 42],
  [47, 37, 38, 43, 48, 78, 78, 78, 87, 58, 78, 79, 88, 59, 80, 89],
  [60, 79, 80, 90, 61, 74, 74, 74, 74, 69, 74, 75, 75, 70, 76, 76],
  [71, 75, 76, 77, 72, 74, 75, 76, 77, 73, 91, 91, 92, 92, 93, 94],
  [95, 93, 94, 100, 100, 100, 96, 109, 100, 101, 97, 110, 102, 98, 111, 101],
  [102, 99, 112, 118, 118, 118, 113, 118, 118, 119, 114, 119, 120, 115, 120, 119],
  [120, 116, 121, 85, 85, 85, 81, 104, 85, 86, 82, 105, 86, 83, 106, 86],
  [86, 84, 107, 81, 82, 83, 84, 108, 95, 109, 110, 111, 112, 103, 118, 119],
  [120, 121, 117, 104, 105, 106, 107, 108]
]

def witness (k : Nat) : Witness := pageAt default witnessPages k

/-- A missing choice is out of range and fails choicesOK. -/
def choice (j : Nat) : Nat := pageAt forestCount choicePages j

def choicesOK : Bool :=
  (List.range eventCount).all fun j => below (choice j) forestCount

def weight (w : Witness) (i : Nat) : Nat := indexD 0 w.weights i

def weightSum (w : Witness) (indices : List Nat) : Nat :=
  indices.foldl (fun s i => s + weight w i) 0

def dataOK (w : Witness) : Bool :=
  (w.weights.length == blockCount) && (w.forest.length == 9) &&
    grow w.forest squareSites &&
    (List.range blockCount).all (fun i => (weight w i == 0) == w.forest.contains i)

/-- At beta = p/q, a free row requires W >= S and
p D <= 4 (W-S) q. The first test makes natural subtraction exact. -/
def rowOK (p q : Nat) (w : Witness) (i : Nat) : Bool :=
  if w.forest.contains i then weight w i == 0 else
    let wi := weight w i
    let d := weightSum w (blockLink i).inside
    Nat.ble scale wi && decide (d * p ≤ (4 * (wi - scale)) * q)

def rowsOK (p q : Nat) (w : Witness) : Bool :=
  (List.range blockCount).all (rowOK p q w)

private structure LocalFacts (k : Nat) : Prop where
  admissible : dataOK (witness k) = true
  at417 : rowsOK 417 1000 (witness k) = true
  atMax : rowsOK maxNum maxDen (witness k) = true

-- Each closed proof reduces at most one forest at one coupling per field.

private theorem checked000 : LocalFacts 0 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked001 : LocalFacts 1 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked002 : LocalFacts 2 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked003 : LocalFacts 3 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked004 : LocalFacts 4 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked005 : LocalFacts 5 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked006 : LocalFacts 6 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked007 : LocalFacts 7 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked008 : LocalFacts 8 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked009 : LocalFacts 9 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked010 : LocalFacts 10 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked011 : LocalFacts 11 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked012 : LocalFacts 12 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked013 : LocalFacts 13 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked014 : LocalFacts 14 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked015 : LocalFacts 15 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked016 : LocalFacts 16 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked017 : LocalFacts 17 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked018 : LocalFacts 18 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked019 : LocalFacts 19 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked020 : LocalFacts 20 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked021 : LocalFacts 21 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked022 : LocalFacts 22 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked023 : LocalFacts 23 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked024 : LocalFacts 24 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked025 : LocalFacts 25 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked026 : LocalFacts 26 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked027 : LocalFacts 27 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked028 : LocalFacts 28 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked029 : LocalFacts 29 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked030 : LocalFacts 30 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked031 : LocalFacts 31 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked032 : LocalFacts 32 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked033 : LocalFacts 33 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked034 : LocalFacts 34 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked035 : LocalFacts 35 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked036 : LocalFacts 36 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked037 : LocalFacts 37 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked038 : LocalFacts 38 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked039 : LocalFacts 39 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked040 : LocalFacts 40 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked041 : LocalFacts 41 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked042 : LocalFacts 42 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked043 : LocalFacts 43 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked044 : LocalFacts 44 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked045 : LocalFacts 45 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked046 : LocalFacts 46 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked047 : LocalFacts 47 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked048 : LocalFacts 48 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked049 : LocalFacts 49 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked050 : LocalFacts 50 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked051 : LocalFacts 51 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked052 : LocalFacts 52 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked053 : LocalFacts 53 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked054 : LocalFacts 54 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked055 : LocalFacts 55 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked056 : LocalFacts 56 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked057 : LocalFacts 57 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked058 : LocalFacts 58 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked059 : LocalFacts 59 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked060 : LocalFacts 60 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked061 : LocalFacts 61 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked062 : LocalFacts 62 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked063 : LocalFacts 63 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked064 : LocalFacts 64 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked065 : LocalFacts 65 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked066 : LocalFacts 66 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked067 : LocalFacts 67 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked068 : LocalFacts 68 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked069 : LocalFacts 69 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked070 : LocalFacts 70 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked071 : LocalFacts 71 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked072 : LocalFacts 72 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked073 : LocalFacts 73 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked074 : LocalFacts 74 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked075 : LocalFacts 75 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked076 : LocalFacts 76 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked077 : LocalFacts 77 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked078 : LocalFacts 78 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked079 : LocalFacts 79 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked080 : LocalFacts 80 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked081 : LocalFacts 81 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked082 : LocalFacts 82 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked083 : LocalFacts 83 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked084 : LocalFacts 84 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked085 : LocalFacts 85 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked086 : LocalFacts 86 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked087 : LocalFacts 87 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked088 : LocalFacts 88 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked089 : LocalFacts 89 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked090 : LocalFacts 90 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked091 : LocalFacts 91 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked092 : LocalFacts 92 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked093 : LocalFacts 93 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked094 : LocalFacts 94 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked095 : LocalFacts 95 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked096 : LocalFacts 96 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked097 : LocalFacts 97 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked098 : LocalFacts 98 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked099 : LocalFacts 99 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked100 : LocalFacts 100 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked101 : LocalFacts 101 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked102 : LocalFacts 102 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked103 : LocalFacts 103 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked104 : LocalFacts 104 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked105 : LocalFacts 105 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked106 : LocalFacts 106 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked107 : LocalFacts 107 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked108 : LocalFacts 108 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked109 : LocalFacts 109 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked110 : LocalFacts 110 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked111 : LocalFacts 111 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked112 : LocalFacts 112 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked113 : LocalFacts 113 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked114 : LocalFacts 114 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked115 : LocalFacts 115 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked116 : LocalFacts 116 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked117 : LocalFacts 117 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked118 : LocalFacts 118 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked119 : LocalFacts 119 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked120 : LocalFacts 120 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
private theorem checked121 : LocalFacts 121 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩

private theorem witnessPrefix008 : AllBelow LocalFacts 8 :=
  ⟨checked007, checked006, checked005, checked004, checked003, checked002, checked001, checked000, True.intro⟩
private theorem witnessPrefix016 : AllBelow LocalFacts 16 :=
  ⟨checked015, checked014, checked013, checked012, checked011, checked010, checked009, checked008, witnessPrefix008⟩
private theorem witnessPrefix024 : AllBelow LocalFacts 24 :=
  ⟨checked023, checked022, checked021, checked020, checked019, checked018, checked017, checked016, witnessPrefix016⟩
private theorem witnessPrefix032 : AllBelow LocalFacts 32 :=
  ⟨checked031, checked030, checked029, checked028, checked027, checked026, checked025, checked024, witnessPrefix024⟩
private theorem witnessPrefix040 : AllBelow LocalFacts 40 :=
  ⟨checked039, checked038, checked037, checked036, checked035, checked034, checked033, checked032, witnessPrefix032⟩
private theorem witnessPrefix048 : AllBelow LocalFacts 48 :=
  ⟨checked047, checked046, checked045, checked044, checked043, checked042, checked041, checked040, witnessPrefix040⟩
private theorem witnessPrefix056 : AllBelow LocalFacts 56 :=
  ⟨checked055, checked054, checked053, checked052, checked051, checked050, checked049, checked048, witnessPrefix048⟩
private theorem witnessPrefix064 : AllBelow LocalFacts 64 :=
  ⟨checked063, checked062, checked061, checked060, checked059, checked058, checked057, checked056, witnessPrefix056⟩
private theorem witnessPrefix072 : AllBelow LocalFacts 72 :=
  ⟨checked071, checked070, checked069, checked068, checked067, checked066, checked065, checked064, witnessPrefix064⟩
private theorem witnessPrefix080 : AllBelow LocalFacts 80 :=
  ⟨checked079, checked078, checked077, checked076, checked075, checked074, checked073, checked072, witnessPrefix072⟩
private theorem witnessPrefix088 : AllBelow LocalFacts 88 :=
  ⟨checked087, checked086, checked085, checked084, checked083, checked082, checked081, checked080, witnessPrefix080⟩
private theorem witnessPrefix096 : AllBelow LocalFacts 96 :=
  ⟨checked095, checked094, checked093, checked092, checked091, checked090, checked089, checked088, witnessPrefix088⟩
private theorem witnessPrefix104 : AllBelow LocalFacts 104 :=
  ⟨checked103, checked102, checked101, checked100, checked099, checked098, checked097, checked096, witnessPrefix096⟩
private theorem witnessPrefix112 : AllBelow LocalFacts 112 :=
  ⟨checked111, checked110, checked109, checked108, checked107, checked106, checked105, checked104, witnessPrefix104⟩
private theorem witnessPrefix120 : AllBelow LocalFacts 120 :=
  ⟨checked119, checked118, checked117, checked116, checked115, checked114, checked113, checked112, witnessPrefix112⟩
private theorem witnessPrefix122 : AllBelow LocalFacts 122 :=
  ⟨checked121, checked120, witnessPrefix120⟩

private theorem localAt (k : Nat) (hk : k < forestCount) : LocalFacts k :=
  fromBelow forestCount witnessPrefix122 k hk

/-- Each event reads its selected vector on the incident block links.
Geometry.eventRows checks their multiplicities as entries in coedges. -/
def response (j : Nat) : Nat :=
  weightSum (witness (choice j)) (eventLink j).inside

def sumBefore (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => sumBefore f n + f n

def totalResponse : Nat := sumBefore response eventCount

-- Eight new event sums per proof. Earlier sums are used by theorem.

private theorem sum008 : sumBefore response 8 = 18664972 := by
  decide +kernel
private theorem sum016 : sumBefore response 16 = 37881216 := by
  change sumBefore response 8 + response 8 + response 9 + response 10 + response 11 + response 12 + response 13 + response 14 + response 15 = _
  rw [sum008] <;> decide +kernel
private theorem sum024 : sumBefore response 24 = 57000696 := by
  change sumBefore response 16 + response 16 + response 17 + response 18 + response 19 + response 20 + response 21 + response 22 + response 23 = _
  rw [sum016] <;> decide +kernel
private theorem sum032 : sumBefore response 32 = 75665668 := by
  change sumBefore response 24 + response 24 + response 25 + response 26 + response 27 + response 28 + response 29 + response 30 + response 31 = _
  rw [sum024] <;> decide +kernel
private theorem sum040 : sumBefore response 40 = 94602955 := by
  change sumBefore response 32 + response 32 + response 33 + response 34 + response 35 + response 36 + response 37 + response 38 + response 39 = _
  rw [sum032] <;> decide +kernel
private theorem sum048 : sumBefore response 48 = 114252203 := by
  change sumBefore response 40 + response 40 + response 41 + response 42 + response 43 + response 44 + response 45 + response 46 + response 47 = _
  rw [sum040] <;> decide +kernel
private theorem sum056 : sumBefore response 56 = 134080908 := by
  change sumBefore response 48 + response 48 + response 49 + response 50 + response 51 + response 52 + response 53 + response 54 + response 55 = _
  rw [sum048] <;> decide +kernel
private theorem sum064 : sumBefore response 64 = 154797764 := by
  change sumBefore response 56 + response 56 + response 57 + response 58 + response 59 + response 60 + response 61 + response 62 + response 63 = _
  rw [sum056] <;> decide +kernel
private theorem sum072 : sumBefore response 72 = 175335163 := by
  change sumBefore response 64 + response 64 + response 65 + response 66 + response 67 + response 68 + response 69 + response 70 + response 71 = _
  rw [sum064] <;> decide +kernel
private theorem sum080 : sumBefore response 80 = 194771991 := by
  change sumBefore response 72 + response 72 + response 73 + response 74 + response 75 + response 76 + response 77 + response 78 + response 79 = _
  rw [sum072] <;> decide +kernel
private theorem sum088 : sumBefore response 88 = 214078211 := by
  change sumBefore response 80 + response 80 + response 81 + response 82 + response 83 + response 84 + response 85 + response 86 + response 87 = _
  rw [sum080] <;> decide +kernel
private theorem sum096 : sumBefore response 96 = 233212542 := by
  change sumBefore response 88 + response 88 + response 89 + response 90 + response 91 + response 92 + response 93 + response 94 + response 95 = _
  rw [sum088] <;> decide +kernel
private theorem sum104 : sumBefore response 104 = 253344130 := by
  change sumBefore response 96 + response 96 + response 97 + response 98 + response 99 + response 100 + response 101 + response 102 + response 103 = _
  rw [sum096] <;> decide +kernel
private theorem sum112 : sumBefore response 112 = 273875163 := by
  change sumBefore response 104 + response 104 + response 105 + response 106 + response 107 + response 108 + response 109 + response 110 + response 111 = _
  rw [sum104] <;> decide +kernel
private theorem sum120 : sumBefore response 120 = 295595858 := by
  change sumBefore response 112 + response 112 + response 113 + response 114 + response 115 + response 116 + response 117 + response 118 + response 119 = _
  rw [sum112] <;> decide +kernel
private theorem sum128 : sumBefore response 128 = 318127915 := by
  change sumBefore response 120 + response 120 + response 121 + response 122 + response 123 + response 124 + response 125 + response 126 + response 127 = _
  rw [sum120] <;> decide +kernel
private theorem sum136 : sumBefore response 136 = 340174682 := by
  change sumBefore response 128 + response 128 + response 129 + response 130 + response 131 + response 132 + response 133 + response 134 + response 135 = _
  rw [sum128] <;> decide +kernel
private theorem sum144 : sumBefore response 144 = 360578728 := by
  change sumBefore response 136 + response 136 + response 137 + response 138 + response 139 + response 140 + response 141 + response 142 + response 143 = _
  rw [sum136] <;> decide +kernel
private theorem sum152 : sumBefore response 152 = 380754622 := by
  change sumBefore response 144 + response 144 + response 145 + response 146 + response 147 + response 148 + response 149 + response 150 + response 151 = _
  rw [sum144] <;> decide +kernel
private theorem sum160 : sumBefore response 160 = 399710276 := by
  change sumBefore response 152 + response 152 + response 153 + response 154 + response 155 + response 156 + response 157 + response 158 + response 159 = _
  rw [sum152] <;> decide +kernel
private theorem sum168 : sumBefore response 168 = 418891784 := by
  change sumBefore response 160 + response 160 + response 161 + response 162 + response 163 + response 164 + response 165 + response 166 + response 167 = _
  rw [sum160] <;> decide +kernel
private theorem sum176 : sumBefore response 176 = 438328612 := by
  change sumBefore response 168 + response 168 + response 169 + response 170 + response 171 + response 172 + response 173 + response 174 + response 175 = _
  rw [sum168] <;> decide +kernel
private theorem sum184 : sumBefore response 184 = 458542582 := by
  change sumBefore response 176 + response 176 + response 177 + response 178 + response 179 + response 180 + response 181 + response 182 + response 183 = _
  rw [sum176] <;> decide +kernel
private theorem sum192 : sumBefore response 192 = 479174780 := by
  change sumBefore response 184 + response 184 + response 185 + response 186 + response 187 + response 188 + response 189 + response 190 + response 191 = _
  rw [sum184] <;> decide +kernel
private theorem sum200 : sumBefore response 200 = 498923626 := by
  change sumBefore response 192 + response 192 + response 193 + response 194 + response 195 + response 196 + response 197 + response 198 + response 199 = _
  rw [sum192] <;> decide +kernel
private theorem sum208 : sumBefore response 208 = 518148034 := by
  change sumBefore response 200 + response 200 + response 201 + response 202 + response 203 + response 204 + response 205 + response 206 + response 207 = _
  rw [sum200] <;> decide +kernel
private theorem sum216 : sumBefore response 216 = 536962116 := by
  change sumBefore response 208 + response 208 + response 209 + response 210 + response 211 + response 212 + response 213 + response 214 + response 215 = _
  rw [sum208] <;> decide +kernel
private theorem sum224 : sumBefore response 224 = 555914119 := by
  change sumBefore response 216 + response 216 + response 217 + response 218 + response 219 + response 220 + response 221 + response 222 + response 223 = _
  rw [sum216] <;> decide +kernel
private theorem sum232 : sumBefore response 232 = 574933184 := by
  change sumBefore response 224 + response 224 + response 225 + response 226 + response 227 + response 228 + response 229 + response 230 + response 231 = _
  rw [sum224] <;> decide +kernel

theorem totalChecked : totalResponse = 574933184 := sum232

/-- Only integer statements appear here. The last two fields express
the exact rational upper bound a/b and its strict comparison with one. -/
structure IntegerCertificate (p q a b : Nat) : Prop where
  geometry : Geometry
  denominator : 0 < q
  selected : choicesOK = true
  forests : ∀ k, k < forestCount → dataOK (witness k) = true
  rows : ∀ k, k < forestCount → rowsOK p q (witness k) = true
  total : totalResponse = 574933184
  fraction : p * totalResponse * b = a * (4 * q * scale * blockCount)
  strict : a < b

private theorem choicesChecked : choicesOK = true := by decide +kernel

theorem square3x3_417 : IntegerCertificate 417 1000 1248683009 1250000000 where
  geometry := geometryChecked
  denominator := by decide +kernel
  selected := choicesChecked
  forests := fun k hk => (localAt k hk).admissible
  rows := fun k hk => (localAt k hk).at417
  total := totalChecked
  fraction := by rw [totalChecked] <;> decide +kernel
  strict := by decide +kernel

theorem square3x3_endpoint :
    IntegerCertificate maxNum maxDen 52920290871133 52975654687500 where
  geometry := geometryChecked
  denominator := by decide +kernel
  selected := choicesChecked
  forests := fun k hk => (localAt k hk).admissible
  rows := fun k hk => (localAt k hk).atMax
  total := totalChecked
  fraction := by rw [totalChecked] <;> decide +kernel
  strict := by decide +kernel

/-- In witness 15, link 46 is free. Its full row reduces symbolically. -/
theorem limitingRow (p q : Nat) :
    rowOK p q (witness 15) 46 = decide (maxDen * p ≤ maxNum * q) := rfl

theorem square3x3_maximal {p q a b : Nat} (h : IntegerCertificate p q a b) :
    maxDen * p ≤ maxNum * q := by
  have allRows : (List.range blockCount).all (rowOK p q (witness 15)) = true :=
    h.rows 15 (by decide +kernel)
  have mem : 46 ∈ List.range blockCount := List.mem_range.mpr (by decide +kernel)
  have active := List.all_eq_true.mp allRows 46 mem
  rw [limitingRow] at active
  exact of_decide_eq_true active

#print axioms square3x3_417
#print axioms square3x3_endpoint
#print axioms square3x3_maximal

end StrongEdge.Square3x3
