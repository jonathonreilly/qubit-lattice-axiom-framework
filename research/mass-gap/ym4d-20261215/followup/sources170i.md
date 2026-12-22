# Round 170i. Pointwise Wilson force, thermal estimates and two obstructions

22 December 2026 UTC. OpenAI Codex, one integration writer under the assigned lead ID. [Contract](../../../../.claude/science/physics-loops/ym4d-gap-20261215/GOAL.md), [obligations and requested checks](../../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md) b4c09436e, [selection and search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round170i.md) d0c70b74e. Incoming [169i](sources169i.md) 0c1fce896, renewal 8c4156d9d, main 8b11ae2bb95e641494fe75ed83d108ee712fa3a9.

**The continuum mass gap remains open.** The new estimates give power decay in the Wilson time period. They allow massless behavior. There is no construction of a nontrivial matched continuum theory, proof of a simple vacuum or positive physical rate here. All 13 obligations remain open. These are working arguments on the indicated inputs. No framework axiom, priority claim or formal verification.

## 1. The actual force at every noise time

[IF170i](force170i.md) 755ae2962. Use the full isotropic Wilson SU(2) transfer with temporal integration and both spatial half weights, $\beta>0$, even side $s\ge8$, even period $n\ge4$, $V=s^3$, $N=3V$, $b=\log(1+\beta)$. Write $K_i=(T_s/\|T_s\|)^i$ and $G_i=\log\operatorname{Tr}K_i$. For the original geometric law of [FR62 (7)](force62.md), $d(t)$ is half the expected squared posterior score difference at a random link. The residual per link is $\ell(t)=\int_t^\infty d(v)\,dv$ and $N\ell(0)=2G_n-G_{2n}$. Then
$$
 d(t)\le C\min(\beta,1/t)\sqrt{\ell(t)},\qquad
 \sup_{t\ge0}(t+1/\beta)d(t)\le C\sqrt b\,\min(s,n)^{-p/2}.
$$
Omit $1/t$ at zero. For $t\ge1$ there is also an upper $C e^{-3t}\sqrt{\ell(t)}$ in **observation noise**. Lift each wiring with its own conditional law. Move the hidden links first with the right noise held fixed. A second estimate moves successive points along the noise path with linearly increasing velocities. Both keep the geometric weight. The supremum includes times chosen separately at each size.

[SP170i](spike170i.md) 3daaebfc6. Smooth positive semidefinite gauge-invariant transfers can have $\ell(0)\le(\log2)/N$ yet $d(t_s)\ge c/\sqrt N$ within $C/\sqrt N$ of any prescribed positive noise time. One hidden bit chooses between two lists of plaquette signs. The construction is nonlocal. Improving the square root for Wilson must use more structure.

## 2. Heat and signed cancellation

[SM170i](side170i.md) a4cabd953. On one square keep the two insertions on meeting legs. Bound the contraction by the squared norm of a single side marginal and join along that side first. In either frame this gives $2Q_h(2m)\le 2Q_h(m)+P_h(2m,m)+Cb$, excluding the [SB169i scalar profile](barrier169i.md) even with bounded additive error.

[SH170i](heat170i.md) cf0a44265. Iterate that inequality before applying the unequal arc estimate of [MT169i](moment169i.md). Convexity controls rounding at the atoms in the resulting average. For $n\ge4$,
$$
 0\le a_\beta(n)=\lim_{s\to\infty}G_n/V\le C b n^{-p},\quad
 0.2151298712<p<0.2151298713,\qquad n^p a_\beta(n)\to2^p\Gamma_1.
$$
The finite cube bound uses $\min(s,n)$. The previous coefficient at power near 0.21198 vanishes. The new $\Gamma_h\in[0,Cb]$ may differ by frame and limit order.

[SC170i](signed170i.md) c6cbdf624 and 43b271cf7 gives the bounded-aspect rectangle coefficients. With [OP169i (2)](opposite169i.md) and $\Gamma_h>0$, eventually
$$
 0.19<\frac{\Delta_m-\Delta_{2m}/4}{2\bar P_m-\bar P_{2m}/2}<7/8 .
$$
Positivity of the coefficient at large coupling is unresolved. The mean of $d$ over $[0,\alpha n]$ after space first has coefficient $(2-2^{-p})2^p\Gamma_1/(3\alpha)$ at power $1+p$. The [CI62 (3)](circle62.md) mean on its own law has one quarter of this coefficient.

## 3. Two rows at neighboring periods

[PC170i](curvature170i.md) af7487278 and 1b5b005cc. At $n=2j\ge8$ use pointwise products of $A=K_{j-1}$ and $B=K_{j+1}$. Normalize $AB,A^2,B^2$ to laws $Q,P_-,P_+$ and put $D_\pm=D_{\rm KL}(Q\Vert P_\pm)$. Then
$$
 D_-+D_+=\kappa_n=G_{n-2}-2G_n+G_{n+2},\qquad
 w_n=E_Q|\nabla_x\log(A/B)|^2/N\le C\beta\sqrt{\kappa_n/N}.
$$
After spatial limsup the sum of $w_i$ on even periods in $[n,2n)$ is at most $C\beta\sqrt b\,n^{-p/2}$. A finite block uses one common side. The curvature power estimate is a block average.

[SK170i](skew170i.md) c054fce2b and 1b5b005cc. On a common growing thermal sequence at fixed coupling with local weak limit, spectral weight in $(0,E]$ on the local reflected space forces
$\liminf\min(D_-/V,D_+/V,w_n)^{1/n}\ge e^{-E}$. Pack disjoint skew tests before marginalizing an arc. The adjoint of $UT=TW$ gives $TU^*=W^*T$. Invariant vectors are invisible.

[GF170i](free170i.md) 43b271cf7. A separate local scalar lattice after removing its regulator in the spatial limit has heat density of order $n^{-3}$, both divergence densities and curvature density of order $n^{-5}$ and force of order $n^{-6}$. It is massless. Even summability of the force cannot supply the gap.

**Next test.** In IF keep the conditional centered contributions of disjoint Wilson patches before bounding the full squared score. Check precisely where the list bit in SP would defeat the estimate. On physical periods seek strict contraction of the two bridge predictions in PC on a common volume, tracking the rate on a fixed interacting run. Any argument that also proves this for GF fails. Keep the vacuum and matching tests separate.

## 4. Checks and operations

Same-family exploratory readings covered all eight notes. Independent checks remain open. Four diagnostics passed separately under Python 3.12.8, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0.

* [Side](checks170i/side.py) 7053f7ab0 enclosed the root and slope by rational bounds. All 24 tensor cases detected the wrong placement. Maximum scaled error $6.42\cdot10^{-16}$.
* [Period](checks170i/period.py) 1b5b005cc tested 13 identities on a projected 64-state transfer. Maximum scaled error $6.66\cdot10^{-16}$. Wrong adjoint residual 2.96.
* [Gaussian](checks170i/gaussian.py) 43b271cf7 inverted 15 cyclic Laplacians. Maximum scaled residual $1.01\cdot10^{-13}$.
* [Noise](checks170i/noise.py) 839d2a43a gave integration error $4.17\cdot10^{-17}$ versus 0.117 omitting the tilt. Refining the path difference stencil reduced error from $4.94\cdot10^{-7}$ to $3.39\cdot10^{-9}$ versus 139.1 for reversed rotation.

**Historical replay failed comparison.** All 278 commands ran once with no reported child assertion failure. All 861 inventory discrepancies were present at 0c1fce896. Fourteen reports differed, six only in Python version (saved 3.12.16) and eight also numerically. NumPy warned of divide by zero, overflow and invalid values in slogdet. Cause unresolved. No change to fixtures, driver or inventory. The four new checks are outside its glob.

Inherited nice 10, one BLAS and OpenMP thread. An attempted data limit failed before launch. Serial replay peak reported 160825344 bytes. Numeric lock released. Local logs in /private/tmp/gap-mini63.mghcjZcg/ include side.log, period.log, gaussian.log, noise.log, replay.log, usage.log and status.log. The supplied checkout denied writing FETCH_HEAD. Pulled and pushed from a writable temporary sparse clone. Recent pushes used the same assigned lead ID. Doctor reported matching rules and stale model rows. No configuration changes.
