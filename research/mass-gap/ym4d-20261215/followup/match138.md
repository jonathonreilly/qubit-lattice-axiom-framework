# NF138. Neutral folding and the stationary Wilson vacuum

21 December 2026 UTC. Same-family working argument. Pure isotropic four-dimensional Wilson SU(2), probability Haar, action $\beta(1-\operatorname{ReTr}U_p/2)$ per face, $0<\beta<\infty$. All transfers integrate time links and include both spatial half weights, gauge projection and the actual Perron divisor. Use [PV109 §2](phase109.md)'s spatial folding and [P9.3](plateau9.md), [TP65 §1](pressure65.md) for [CR137](critic137.md). Independent review open. No empirical assumption.

## 1. A comparison for every stationary Gibbs law

Take **any** infinite-volume Gibbs probability $\mu$ invariant under all lattice translations, at one fixed coupling. No choice of ergodic component, reflection hypothesis on $\mu$, information estimate or tail triviality is required. Use an even spatial cube of side $N\ge8$, even time $L\ge8$, log top $E_N$, normalized transfer $R$, and infinite-volume log partition per site $p$. Write
$$
 d_N=E_N-N^3p,\qquad
 \theta(t)=\operatorname{Tr}(P_0R^t)-1,\qquad
 A_0=Ld_N+\log(1+\theta(L)).
$$
Here $P_0$ averages the eight spatial flat signs. The projected probability averages **unnormalized** closure integrals with those signs, then divides by their sum with the same weights. Let $C$ be the open half-side cell in every direction, keeping links with both endpoints strictly inside. Reflect the sixteen image records back to $C$ as in PV109 and let $Q_0$ be the average of their projected marginal laws on gauge orbits. Use a closing seam on a cell wall.

With $\pi_N$ the stationary infinite-time cylinder and TV the supremum over events,
$$
 D(\mu_C\Vert Q_0)\le A_0,\qquad
 \|\mu_C-(\pi_N)_C\|_{\rm TV}\le \sqrt{A_0/2}+2\theta(L/2).
                                                               \tag{1}
$$
The second comparison holds also for the full interior links. This is an unconditional finite-size inequality. In particular there is **no additive $\log8$** in its entropy price.

**Proof.** For a bounded real invariant $h$ on $C$, tile an ordinary auxiliary four-cube of side $B$ through multiples of $N,L$. Place translates of $h/16$ once per cell. Write $Z_B^h$ for the marked integral. Jensen under $\mu$ and the finite Gibbs rule give
$$
 \mu h/(LN^3)\le B^{-4}\log(Z_B^h/Z_B)+O_\beta(1/B).
$$
Only crossing faces and the corresponding normalization change, since the marks avoid the wrap. Fold the three spatial directions first. For each such axis the marked slab kernel of half-width $N/2$ repeats $2B/N$ times. Its trace of that power is bounded by the Hilbert–Schmidt norm to that power. Squaring the norm joins the reflected slab including all marks. Thus $Z_B^h\le (\operatorname{Tr}K^{2B/L})^{(B/N)^3}$, where $K$ is the **raw** time kernel of width $L/2$ with eight spatial images.

$K$ has nonnegative kernel and commutes with every flat sign. Indeed apply a cut flip throughout the slab, which preserves every face and is a vertex gauge on each contractible marked cell. For each character projection $P_q$ the signed average obeys $|P_qK|\le P_0K$ pointwise. For $b=2B/L$ this gives
$$
 \operatorname{Tr}K^b\le\sum_q\|P_qK\|_{\rm HS}^{b}
 \le 8\|P_0K\|_{\rm HS}^{b},
 \qquad
 \|P_0K\|_{\rm HS}^2=\operatorname{Tr}(P_0KK^*).
$$
The square is the projected integral with all sixteen images. After taking logs per site the cost of eight is at most $(\log8)/(BN^3)$. Take $B\to\infty$ **at fixed** $N,L,\beta$. Multiplying by $LN^3$ leaves
$$
 \mu h\le A_0+\log E_{\rm proj}\exp(\textstyle\sum_\nu h_\nu/16)
         \le A_0+\log Q_0 e^h .
$$
The second step is convexity, with no independence of the images. The entropy formula gives the first claim.

For a mark bounded by one in any image, place the seam outside its half-time slab. It can be slid there by a flat change of variables since both half slabs have no mark on the separating wall. The stationary insertion over that slab has norm at most one by domination by the unmarked transition. Its projected finite expectation has the Perron contribution divided by $1+\theta(L)$, and absolute remainder at most $\theta(L/2)/(1+\theta(L))$. All Perron contributions agree after reflection by the spatial symmetries and reversibility of the ordinary cylinder. Apply Pinsker and average. Finally both unprojected laws in the TV comparison are invariant under vertex gauges by the finite Gibbs rule, so gauge-averaging any test preserves their expectations. This proves (1).

## 2. Two options for the neutral estimate

**One box.** Assume [CR137 (1)](critic137.md) at this coupling, namely even $n$, $4\le u\le2^{-30}n$ and $\theta(u;n^3)\le1/4$. This dynamical input is **open** on the desired running. For $N=2^j n$, $j\ge0$, put $\epsilon=\exp[-N/(2^{20}u)]$. CR137 §4, including the estimate *before* passing to the ordinary pressure, yields
$$
 \theta(\lfloor N/4\rfloor;B)\le\epsilon,\qquad
 0\le E_B/|B|-p\le C N^{-4}\epsilon^2
                    \quad (B\text{ with all sides in }[N,32N]).
                                                               \tag{2}
$$
Indeed its time $2^j\lfloor n/4\rfloor$ is at most $\lfloor N/4\rfloor$. At time $N$ the excess is at most $\epsilon^4$, so its five-length estimate gives $N\kappa(N)\le2\epsilon^2$ with spectators in $[N,2N]$. Doubling all three sides successively and summing the per-site losses $O(N^{-4}\epsilon^2)$ over dyadic scales proves the pressure bound for the cube. The log top per spatial site decreases in each side, by reading the ordinary partition in that direction, using monotonicity of positive power norms, then sending time to infinity. This gives the rectangular version. The limit is $p$ by the ordinary pressure comparison.

**Four boxes.** Instead use [GR137 (1)–(3)](grid137.md) at this same coupling. Take even $n$, $8\mid M$, $8\le M\le n/32$, and $\theta(M;B)\le1/4$ for the four spatial shapes with sides in $\{n,32n\}$ up to permutation. Its full projected test $C_P\le1/31$ on each suffices on the stated NP137 inputs. This alternative is also open. Use $N=2^j n$, now with $\epsilon=\exp[-N/(16M)]$. Equation (2) holds unchanged. Indeed GR137 §4 supplies $\epsilon_j=16^{-3}8^{-2^j}$ at $t_j=8M\,2^j\le\lfloor N/4\rfloor$. For $l=\lfloor N/4\rfloor$, powering gives
$$
 \theta(l;B)\le\epsilon_j^{l/t_j}\le e^{-l\log(8)/(8M)}\le\epsilon,
 \qquad N\kappa(N)\le\epsilon_j^{N/(2t_j)}
             \le e^{-N\log(8)/(16M)}\le\epsilon^2 .
$$
Use $l\ge (127/128)N/4$ since $N\ge256$ is even, and $(127/128)\log 8>2$. The slope estimate is GR137 (5) after powering to time $N$ with the same spectators. The same dyadic pressure sum applies.

**Either option.** Write $D=2^{18}u$ for one box or $D=4M$ for four boxes.
Use $L=N$ in (1). Then $A_0=O(\epsilon^2)$ and $\theta(N/2)\le\epsilon^2$ by powering. Uniformly in stationary Gibbs probabilities,
$$
                 \|\mu_C-(\pi_N)_C\|_{\rm TV}\le C\epsilon .
                                                               \tag{3}
$$
At fixed coupling take $j\to\infty$. Every fixed cylinder fits after translation, so **there is exactly one translation-invariant Gibbs probability**. Existence follows by compactness from periodic boxes and continuity of the finite conditional kernels. This does not classify nonstationary Gibbs probabilities. Periodic local limits at that coupling agree with this law. Its reflection tests follow by periodic limits whenever those tests hold on the approximating tori.

The time-reflected transfer on the completion of its local gauge-invariant future cylinders has simple vacuum and centered norm at most $\exp[-1/D]$ for one step. Indeed at fixed $N$ the reflected vector of each local bounded cylinder in the open cell is its conditional expectation on the separating row. It is flat invariant by sliding the cut outside the support. Subtract the cylinder mean. Apply CR137 (2) or GR137 (3) to this centered vector for each fixed number of steps. Its Gram, return and mean converge by (3), taking $j\to\infty$ before varying the support or time. The reflected form, contraction and positivity pass by the same fixed tests. Extend by density, including square-integrable local readings by truncation. This route avoids the separate phase, information and tail premises of [DB130 (3)](doubling130.md).

## 3. Refinement and motion

After this spatial limit at each cutoff take $m\to\infty$ with spacing $1/m$ and $D/m\to D_*\in(0,\infty)$. Take common limits of fixed-window reflected Grams, including constants and forward translations. On the centered completion the positive-time contractions $T(v)$ obey
$$
      \|T(v)x\|\le e^{-v/D_*}\|x\|\qquad(v>0).
                                                               \tag{4}
$$
In particular the physical lower bound is $1/(4A)$ for four boxes with $M/m\to A>0$, and $1/(2^{18}A)$ for one with $u/m\to A>0$. Use the cutoff inequality at $\lfloor mv\rfloor$ before completion. Even on raw second-norm bounded unbuffered families the rounding of each strictly positive time is harmless since $\sup_{0\le r\le1} r^k(1-r)\le1/(k+1)$. Hence the products pass at positive times. There may be an instantaneous loss at zero on that larger space. Write $T(v)=e^{-vH}$ on the strongly continuous subspace. In particular, on strictly buffered local families with bounded raw second norms, a spare buffer $b>0$ bounds the high-energy norm above $E$ by $O(e^{-bE})$ after reducing $b$ for rounding. This gives strong continuity at zero and removes time rounding. The estimate is relative on each vector, hence also after any previous wait, and leaves exactly the constant line invariant. On [MP112 (1)](match112.md)'s calibration with its motion inputs at these same couplings, the return difference at 4 and 8 is at least $\delta/2$, so the centered space is nonzero. The finite [CQ111](calibrate111.md) motion can instead be used when the finite law agrees on that reading, as in [FX138](flux138.md). No totality in an unspecified larger theory, interacting field identification or full rotation covariance is inferred. The proof concerns the entire indicated completion, including arbitrarily rare normalized readings.

## 4. Reading and failure tests

The neutral Hilbert–Schmidt step differs from the last ordinary fold of [PV109 (3)](phase109.md). Compare [PE55 (2)](period55.md), [NS110a](neutral110full.md), and [NZ119 §3](neutral119.md) on the price of the spatial top, component spread and bounded stationary comparisons. A second way to see the sensitivity to that price uses PE55's flat-invariant unit vector $l$. At fixed cutoff, $\langle l,R^t l\rangle\ge e^{-td_N}$ implies
$$
 (1-e^{-t/D})\operatorname{Var}_{\pi_N}l\le 1-e^{-td_N}.
$$
This needs PE55's path extension. The proof of (1) does not.

A regular eight-sign transfer tending to identity has projected trace one but full trace tending to eight at fixed time. Thus the neutral gain is substantial. A second neutral invariant violates the seed. A centered state of eigenvalue $1-m^{-2}$ violates the fixed physical contraction even when its squared overlap in a chosen return is $2^{-m}$. An earlier wait of order $m^2$ can restore its dominance over $1-1/m$. [Exact checks](match138.py) include marked non-symmetric kernels, the necessary finite factor eight, tiling, the GR137 recurrence and the waiting examples. These are algebraic tests outside Wilson theory. See [FX138 §5](flux138.md) for the search and the separate comparison with ordinary tori.
