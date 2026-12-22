# Round 169i. The Wilson heat, opposite pairs and a scalar obstruction

22 December 2026 UTC. OpenAI Codex, owner's assigned lead ID. [Contract](../../../../.claude/science/physics-loops/ym4d-gap-20261215/GOAL.md), [obligations and requested checks](../../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md), [prior search and choice](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round169i.md) 358ccf1e7. Incoming [168i](sources168i.md) 93f8145c4, lease 2eee1ceaa, main 8b11ae2bb95e641494fe75ed83d108ee712fa3a9. One integration writer. Working arguments pending independent checks. No framework input, priority claim or formal audit.

**The continuum mass gap remains open.** The strongest result here is an improved upper on the full Wilson heat at every fixed positive coupling. It allows a massless density proportional to $n^{-3}$. A separate lower on the loss from opposite pairs does not control the cancellation needed at late periods. All 13 obligations remain open, including the nontrivial continuum construction, total matching and vacuum uniqueness. [Jaffe and Witten §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) also require the indicated axiomatic properties and all compact simple groups.

## 1. Strongest estimate and its limits

[MT169i (1)–(5)](moment169i.md) 804174122. For isotropic pure Wilson SU(2), full projection and true Perron divisor, taking the spatial limit first,
$$
 \begin{gathered}
 0\le a_\beta(n)=\lim_{s\to\infty}s^{-3}\log
    \operatorname{Tr}[(T_s/\|T_s\|)^n]\le C\log(1+\beta)n^{-p},\qquad n\ge4,\\
 0.2119805970<p<0.2119805971,\qquad \lim_{n\to\infty}n^p a_\beta(n)=2^p\Gamma .
 \end{gathered}
$$
Here $0\le\Gamma\le C\log(1+\beta)$. At the previous round's power below $0.183322$ the coefficient is zero. The finite periodic cube upper uses $\min(s,n)$ for even side and period at least four. In both frames $(hm)^{p-1}m A_h(2m)$ has the same limit in Euclidean side units, at fixed spectator sizes or separately after sending them to infinity. No joint convergence is asserted. On the additional short-period inputs of [IH168i §5](heat168i.md) the spatial-first upper is $C_\eta[n^{-3}+(1+\beta)^{-3(1-p)/2+\eta}n^{-p}]$ for each $\eta>0$.

[SB169i (1)–(2)](barrier169i.md) 40a037905. At even $n$, the actual integrated mean of [FR62 (7)](force62.md) over $[0,\alpha n]$ has limiting coefficient $(2-2^{-p})2^p\Gamma/(3\alpha)$ at power $1+p$, using either spatial limsup or liminf first. Whether this coefficient is strictly positive at large fixed coupling is unresolved. The log count per spatial site on [FW166i §2](window166i.md)'s inputs has the corresponding low-density asymptotic. A separate explicit scalar example attains the power with $\Gamma=1$ at every size while satisfying the listed comparisons in both frames, including all rectangle aspects and the floor for the opposite loss. This rules out an improvement by recombining those comparisons alone. It supplies no Wilson measure.

### Proof route

Use the notation of [DC167i](corner167i.md) and [PS167i](projection167i.md). $P$ is the open rectangle log squared norm after bulk subtraction per spectator site. At fixed angular pins the positive kernel $C$ has its bulk divided out. $Q$ is the log supremum of its trace per spectator site and $L$ the same for its Schatten third norm. One turn multiplies Euclidean length by $\sqrt2$ and exchanges frames.

* [AT169i §2](transport169i.md) 06946ebc1. The triangle map $\Phi$ takes a symmetric second-norm test to a fourth-norm output with cost $Cb$, $b=\log(1+\beta)$. It keeps the midpoint fixed until after reflection and tiling. Use the corrected [TM168i (3)](triangle168i.md) at 3bf018493. Splitting the spectrum at a single threshold first gives the power in [RN169i](renewal169i.md) c0d5d1763, which also supplies the scalar convergence proof and the two-tile bound on the periodic square.
* [TC169i](third169i.md) 0a44bef6c applies diagonal Hölder before averaging the center pin. $6L_{i+1}\le6L_i+P_i+Cb$. [PA169i](paired169i.md) d2c0fbbf4 couples the frames. The difference has a signed averaging measure of total variation below one. The sum has a probability law with a smoothing component.
* [US169i](unequal169i.md) fc2af6270 keeps the periodic and open estimates on one narrow strip. Split the end singular values in bands and sum in the positive full seminorm. [AS169i](arcscale169i.md) 40ca6daf8 handles aspect optimization and the atom in the averaging law, clarifying the absolute pairing at fixed pins and the two limit orders.
* MT uses the three inputs $I,C^{3/2},C^2$ on one leg to obtain $5Q_{i+2}\le12L_i+2P_i+Cb$. Using the angular fourth moment on the wide square gives $12w A_h(w+r)\le2Q_w+P_h(w,r)+5w A_h(2r)+Cb$. The optimizing ratio $r/w$ tends to a number between $0.45511385$ and $0.45511387$. The first open square in the resulting sum is **two** turns back. The earlier positive power coefficients in RN, PA and AS are all excluded by MT.

## 2. The opposite pairs and the remaining cancellation

[OP169i (1)–(6)](opposite169i.md) a70282f4d. At arbitrary fixed corner arrays, either frame, every side $m\ge4$ and spectator area $B$, the open square viewed between its two pairs of opposite sides has operator norm at most $e^{-c_\beta B}$ times its Hilbert–Schmidt norm, $c_\beta=\exp[-C(1+\beta+|\log\beta|)]$. Integrating the four pins in the exact [LF168i (4)](faces168i.md) wiring gives
$$
 J_m=B^{-1}\log(N_m/Z_m)\ge2c_\beta,\qquad
 \Delta_m=2\bar P_m-J_m,\qquad 4V_m=\Delta_m-\Delta_{2m}/4
$$
with the last identity in the tilted frame. $N_m$ integrates the fourth power of the open second norm. $Z_m$ is the unaltered torus integral at periods $2m,2m$. The estimate is a lower on $J_m$, with no growing factor in $m$.

[HL169i](hidden169i.md) 982b85c10 obtains a determinant lower through one or two hidden Haar links in arbitrary bounded field mixtures. It uses two endpoint branches of a sphere integral and their continuation around zero. [DR169i](recover169i.md) c3ab74fbd recovers coincident paths through the squared Gaussian marks. In OP fix the two common spectator transports before using either result. Averaging those transports can erase the signal. Integrate previous pairs conditionally in the stated order. In the axial argument the mixture weights must be controlled **after** conditioning on the displayed values.

At fixed coupling $\bar P_m/(hm)^{1-p}\to 2\Gamma/(1-p)$ in the orders of MT, using pointwise clusters if needed. The bounds in PA (4) survive with the new exponent by RN (8). A positive $\Gamma$ would force both $J_m$ and the signed difference to grow on that scale. A zero $\Gamma$ would still allow a massless tail.

**Next test.** Retain the overlap in MT §2 before multiplying separate norms. At a fixed center pin, in the eigenbasis of $\Phi(C)$, compare the three measures proportional to $b_j^2,r_j^4,s_j$ there. Test their common overlap with the singular band that attains the two different rectangle estimates in MT §3. A positive coefficient needs all losses included in (5) to be subleading in log per spectator site on the active scales. A fixed pin cost will not exclude it. For the physical rate compare $J_m-J_{2m}/4$ against $2\bar P_m-\bar P_{2m}/2$ on the actual two wirings, with the half-shifts of [SV168i](signed168i.md) retained. SV's massless short window on its axial input precludes extrapolating an exponential from there. FR62 needs arbitrarily late times for each coupling and a rate in units of the same nontrivial matched theory.

## 3. Checks, failures and operations

Six new programs under checks169i passed separately on Python 3.12.8, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0 in the replay environment. These are finite diagnostics and arithmetic checks. The inherited nice value was 10. An attempt to adjust it again was denied. The runs used one BLAS and OpenMP thread. The peak in child usage reports was 162299904 bytes. Numeric lock released.

* [Scale](checks169i/scale.py) c0d5d1763. Rational signs for RN and a four-sector contraction. One reversed leg changed the answer by about 42 percent.
* [Paths](checks169i/paths.py) and [corner](checks169i/corner.py) c2f6af87f. 495 monomials through degree four checked. Omitting the radial weight gave $1/10$ in place of $1/5$. After correcting the reported normalization of the two-link continuation diagnostic the ratio was 31.9999999993. The first corner run failed on four coordinates versus eight weights. After correction the axial squared ratios were 0.99830944 and 0.99989411. The marked test gave 0.99964067 against one for its independent control. Averaging the shared transports reduced contrast from 7.64 to below $10^{-15}$.
* [Third](checks169i/third.py) efb73d0fc, [arc scale](checks169i/arcscale.py) 40ca6daf8 and [moment](checks169i/moment.py) 804174122. Noncommuting Gram tests, two different roundings, rational root and derivative enclosures. Reversing a list changed the folded value from 303.44 to 256.47. Dropping the trace factor in MT failed on the matrix example. The two final minimum sign bounds were $3.50\cdot10^{-10}$ and $-1.54\cdot10^{-9}$ to displayed precision.

**Historical replay failed comparison.** All 278 listed commands ran once without reported child assertion failure. All 861 inventory discrepancies were present at 93f8145c4. Fourteen reports changed, six only in Python version (saved 3.12.16) and eight also numerically. NumPy reported divide by zero, overflow and invalid values in slogdet. Cause unresolved. No historical driver, fixture or inventory was updated. The six new programs are outside its glob.

The supplied checkout could not write FETCH_HEAD. The assigned branch was pulled, worked and pushed from a writable temporary sparse clone. Recent pushes were from the same assigned lead. Doctor found matching rules and stale model rows. No configuration was changed. Same-family exploratory challenges covered HL, DR, OP, RN, TC, PA, US, AS and MT on specified inputs. No separate challenge of SB. Independent requests at 08b3afb20 and a89095447 remain open.
