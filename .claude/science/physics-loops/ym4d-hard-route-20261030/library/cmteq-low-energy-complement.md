# Row 2336 · Low-energy complement (3.7) on the aligned SA Wilson family

**Record.** Lane checkout `~/ym4d-lead/clone` at `74cd70a4304126641374df70fd033fbea4abb7b7`. `LANE = .claude/science/physics-loops/ym4d-hard-route-20261030`. SA release `3932084a9b82fc79466b4a2faad9ec032b637445` (through the lane's checked receipts only; not re-read). Author: Claude Opus 5.5, single session, blind to committee plans and other runs of this row. No other model has checked this note.

**Read in full or in the named ranges.** `LANE/library/cmtep-crux-carbon.md` §0.1 (lines 12–33), §1.2 (80–111), §3 (189–251); `LANE/library/cmtep-check-crux-carbon.md` (all, 229 lines); `LANE/library/cmtek-checkuvanchor-astra62.md` C2–C7 (60–108) and 170–177; `LANE/library/cmtek-uvanchor.md` 285–310; `LANE/library/cmtep-periodic-return-tail.md` §4 (row 2335, lines 64–79); `LANE/library/cmteh-litneutral-luna.md` 41–47; `LANE/library/gap-twist-astra62.md` 80–86. Literature: van Baal, "QCD in a finite volume", arXiv:hep-ph/0008206, read through a fetch summary of the ar5iv text (first 100k characters only), §3 and eq. (12).

**Labels.** PROVED (complete written proof here), CHECKED (by whom, how), ARGUED, GUESSED, CITED (file and line). Floating point is a guide only.

## 0. Outcome

1. **(3.7) is not proved. No Wilson bound pays any named part of the low weight.**
2. **Cheap test at s = 2: REJECTED (ARGUED).** On the SA family the running inverse coupling at the physical unit is at least $2^{1600}$ at every late cutoff (CITED). A box of physical side $r=4r_0$ is therefore a deep small-volume, weak-coupling box at every late $k$ with $x_k\gg0.372\log(4r_0)$ (one-loop guide). This holds at all late $k$ if $\log r_0\ll2.69\cdot2^{1600}$; $r_0$ depends on the nonexplicit $n_S,T.n_0,W'$, so that proviso is not proved (see §2.1). In such a box the known small-volume spectrum (van Baal review, §3) puts the first neutral zero-momentum glueball at box energy $E\approx\varepsilon_1 g(r)^{2/3}\le\varepsilon_1 2^{-532}$, and seven electric-flux ground states at box energies exponentially small in $1/g(r)$. So the band $v_i\ge1/64$ is occupied in the neutral translation-invariant sector of $B_0$, and $\theta_0(D)\gtrsim7$. Then $\Phi_2\ge8\log 8$ and $E(r)$ fails, by more than three orders of magnitude.
3. **PROVED, new form of a known necessary condition.** For each shape, (3.7) and $E(r)$ force the seven time–space 't Hooft twisted Wilson partition ratios $z^{(j)}_v=Z^{v}(B_j\times D)/Z(B_j\times D)$ to be near one: $E(r)\Rightarrow\sum_{v\ne0}(1-z^{(0)}_v)\le1/100$, and $R_j$ has the exact lower bound (3.4) below in terms of these ratios. This turns the electric-sector half of (3.7) into a statement about ratios of ordinary Wilson integrals. Row 2335 §4 has the same inequality at time $2k$ for its target H4. The new parts here are the time-$D$ form, the lower bound on $R_j$ itself, and the cube identification with the standard vortex free energy.
4. **Where the entrance can still be open (ARGUED).** It is open only at sides beyond the confinement crossover. With the one-loop guide, that needs $s\gtrsim3.88\,x_k$ doublings, and $x_k\le W'$ uniformly. So a single fixed $s$ of order $3.88\,W'$ is not excluded. At such $s$, (3.7) contains a quantitative vortex-condensation (confinement) statement at a scale where the running coupling is of order one. No tool on file controls the Wilson measure there: SA needs inverse coupling at least $2^{1600}$, and convergent expansions need small $\beta$.
5. **First missing inequality (named in §5).** On one fixed $s$ past the crossover, and on one infinite common set of late $k$: $\sum_{v\ne0}(1-z^{(j)}_v)\le$ a fixed small constant on all four shapes (electric half), together with the neutral zero-momentum low weight. The electric half is a necessary condition. It is not sufficient.

## 1. Pre-registered cheap test (fixed before the guide in §2.4 was run)

*Statement order note.* I fixed the test below in working notes after reading the primary lane files and before running any computation. I read the van Baal summary before writing this file. The rejection threshold does not depend on any number from that source beyond the scaling forms.

- **Name.** T-SV (small-volume test).
- **Sign.** I try to *exclude* the band $v_i\ge1/64$ in the neutral ($\mathbf e=0$), zero-momentum sector of $T_0$ on the cube $B_0=D^3$ at $s=2$.
- **Scope.** The SA family of §0.1 of row 2330, every late $k$, $r=4r_0$, time $D$.
- **Input.** (i) The running inverse coupling at the physical unit and at side $r$. (ii) The standard weak-coupling small-volume spectrum of SU(2) on $T^3$.
- **Rejection threshold.** If the coupling at side $r$ is in the weak-coupling small-volume regime and that regime predicts at least one neutral zero-momentum level with box energy $E\le\log64$, the band is occupied. Then the $s=2$ entrance is rejected at the ARGUED level. It passes only if the predicted lowest neutral excitation has $E\ge\log 64$ with margin.
- **Second reading (same sign).** Electric sectors: reject if the seven lowest electric-flux levels are predicted at box energy below $\log 64$.

## 2. T-SV run (ARGUED unless marked)

### 2.1 The coupling at the box side

**CITED.** At every $k\ge K_0$ the SA inverse couplings obey $y\le x_j(\beta_k)$ for $0\le j\le k$ and $x_k(\beta_k)\in[y,W']$, with $y\ge T.\mathrm{floorMin}=\max(T.y_C,2^{1600})$ (`LANE/library/cmtep-crux-carbon.md:20–21`; `LANE/library/cmtek-checkuvanchor-astra62.md:66–72`). The step $k$ is the unit mesh: block side $L^k a_k=1$. Row 2306 already records "a cold unit-scale theory" (`cmtek-checkuvanchor-astra62.md:175`), and row 2299 the one-loop factor $\exp((3\pi^2/11)x_K)$ between $r_0$ and the order-one-coupling scale (`cmtek-uvanchor.md:296–299`).

**ARGUED (one loop, guide).** For SU(2), $\beta(\ell)=(11/3\pi^2)\log(1/\ell\Lambda)$ in the convention $\beta=4/g^2$ (C6 of row 2306 identifies this convention for $\beta_k$). From the unit to $r=4r_0$ the inverse coupling drops by about $(11/3\pi^2)\log r$. Here $r_0=L\max(T.n_0,\lceil n_S(W')^{1/100}/L\rceil,1)$ (`cmtep-crux-carbon.md:25`) and $r_0\ge L\,T.n_0\ge2^{40}\cdot4096$. The drop is $0.372\log(4r_0)$. **Proviso (not proved).** $n_S,T.n_0,W'$ are nonexplicit, so $\log r_0$ has no proved bound. If $0.372\log(4r_0)\ll x_k$, then $g(r)^2\approx4/x_k\le4\cdot2^{-1600}(1+o(1))$ and $g(r)^{2/3}\le2^{-532}$ (guide output `guide.out`, line 2). Since $x_k\ge y\ge2^{1600}$, the proviso holds at *every* late $k$ as soon as $\log(4r_0)\ll2.69\cdot2^{1600}$, e.g. unless $n_S(W')^{1/100}$ or $T.n_0$ exceeds $\exp(2^{1600})$. SA's flow statement stops at the unit scale; the continuation from $1$ to $r$ is a one-loop guide, not an SA theorem.

### 2.2 The small-volume spectrum

**CITED (literature, read through a fetch summary of the ar5iv text; not re-derived).** van Baal, hep-ph/0008206, §3: the lowest-order effective zero-mode Hamiltonian has eigenvalues of order $g^{2/3}$; the scalar glueball is $m_0=\varepsilon_1g^{2/3}(L)/L$ at lowest order; electric flux has no energy in perturbation theory, and tunnelling through the quantum-induced barrier gives $\Delta E\propto L^{-1}g^{5/3}\exp[-S/g(L)+\varepsilon_1T/g^{2/3}(L)]$, eq. (12), with $S=12.4637$; "for very small volumes the energy of electric flux vanish". The original sources are Lüscher, Nucl. Phys. B219 (1983) 233, and van Baal–Koller, Ann. Phys. 174 (1987) 299 (titles and abstracts checked by search; full texts not read).

**ARGUED (application).** The time is $D$ lattice steps, which is physical time $r$. So the box energy of a level with physical energy $\mathcal E$ is $E=r\mathcal E$.

- Neutral, zero momentum, cube $B_0$: $E_1=\varepsilon_1 g(r)^{2/3}(1+o(1))\le\varepsilon_1 2^{-532}$. So $v_1=e^{-E_1}$ is $1$ minus an astronomically small number. The zero-mode tower has about $g(r)^{-2/3}$ levels below $E=1$.
- Electric flux $\mathbf e\ne0$: $E(\mathbf e)$ is exponentially small in $1/g(r)\ge2^{799}$. So seven levels have $v\approx1$.

**Verdict of T-SV: REJECTED at s = 2 (ARGUED).** Both readings reject: the neutral band and the electric band are occupied. Hence $\theta_0(D)\ge7$ up to astronomically small corrections, and by C7 (`cmtek-checkuvanchor-astra62.md:102–106`), $\Phi_2\ge8\log(1+\theta_0(D))\ge8\log8\approx16.6$. The required value is $1/100$.

### 2.3 Exactly what this excludes

- **Side.** Every $r=2^sr_0$ for which the running coupling at side $r$ stays in the weak small-volume regime at the given cutoff: by the one-loop guide, $s\log2+\log r_0\ll2.69\,x_k$. In particular $s=2$ under the proviso of §2.1.
- **Cutoffs.** Every late $k$ with $x_k\gg0.372\log(4r_0)$. Under the proviso this is the whole late tail, because the floor $x_k\ge y$ holds there. Without the proviso, $s=2$ could survive only on cutoffs whose terminal coupling $x_k$ is below $0.372\log(4r_0)+O(1)$; that needs $r_0\gtrsim\exp(2.69\cdot2^{1600})$.
- **Targets.** $E(r)$; (3.7); the per-shape $R_j\le1/8192$; the relaxed $2\sum_jw_jR_j\le1673/204800$; and the brief's trial estimate $\sup_{f\perp\psi}\langle f,Uf\rangle<z/64$ in the neutral sector of $B_0$. For the last one, take $O$ as the box average of the plaquette energy. In the small box its fluctuation is dominated by the constant (zero-mode) magnetic energy. The vector $(O-\langle\psi,O\psi\rangle)\psi$ then overlaps the first zero-mode excitation strongly, so its quotient is near $z\,e^{-E_1}\ge z/64$ (ARGUED).
- **Not excluded.** Sides past the crossover. Since $x_k\le W'$ for all late $k$ (C4), the crossover side in SA units is at most about $r_0\exp(2.69\,W')$ uniformly in $k$ (one-loop guide). A fixed $s\gtrsim3.88\,W'+O(1)$ is therefore not excluded. Failure at $s=2$ leaves this existential entrance open.

### 2.4 Guide: the physical side the target needs past the crossover (GUESSED inputs, floating point)

`cmteq-low-energy-complement/guide.py`, output `guide.out`. Units $\sqrt\sigma=1$. Inputs GUESSED from memory, not read: SU(2) glueballs $0^{++}\approx3.78$, $2^{++}\approx5.45$ (5 states), $0^{-+}\approx5.9$, $2^{-+}\approx6.3$; electric flux levels $\sigma\ell-\pi/(3\ell)$ with string lengths $r,\sqrt2r,\sqrt3r$ and multiplicities $3,3,1$. On the cube with time equal to side, the electric part dominates. The per-shape target $\theta_0\le1/4096$ first holds between $r\sqrt\sigma=3.0$ (total $1.1\times10^{-3}$) and $3.5$ ($4.8\times10^{-5}$). So a guide estimate of the needed side is about $3.3/\sqrt\sigma$. The elongated shapes need more. This is not a Wilson statement.

## 3. Twist form of the electric half (PROVED)

### 3.1 Twisted partition functions

For $v\in(\mathbb Z/2)^3$ let $V_v$ multiply by $-1$ every spatial link in direction $a$ that leaves the plane $x_a=0$, for each $a$ with $v_a=1$. Row 2330 Lemma 2.1 and row 2334 §4 (`cmtep-check-crux-carbon.md:120`) prove: $V_v$ preserves product Haar and every spatial plaquette, commutes with vertex gauges, descends to a unitary involution of $L^2(X_{B_j},dx)$ commuting with $T_j$, and fixes $\Omega_j$. The electric projections are $P_{\mathbf e}=\frac18\sum_v(-1)^{\mathbf e\cdot v}V_v$.

**Lemma 3.1.** Put $Z=Z(B_j\times D)=\operatorname{Tr}T_j^D$ and $Z^v=\operatorname{Tr}(T_j^DV_v)$. Then $Z^v$ is the Wilson integral on the periodic $B_j\times D$ with probability Haar per link, in which each temporal plaquette between time slices $D-1$ and $0$ that contains a direction-$a$ link leaving $x_a=0$, for some $a$ with $v_a=1$, enters as $\exp[-\beta_k(1+\operatorname{Re}\operatorname{tr}U_p/2)]$. Also $0<Z^v\le Z$. Write $z_v=Z^v/Z\in(0,1]$.

*Proof.* $T_j^D$ has the kernel $K_D(x,y)$ obtained by integrating the $D$ layers with all temporal links and half spatial weights at both ends (row 2334 §1–2, `cmtep-check-crux-carbon.md:37,61`). $\operatorname{Tr}(T_j^DV_v)=\int K_D(x,V_vx)\,dx$. In the last layer the end slice is $V_vx$. The spatial half-weight of $V_vx$ equals that of $x$, because every spatial plaquette has zero or two flipped links. In a temporal plaquette with spatial edge $e$ on the end slice, $\operatorname{tr}(x_eh_wy_e^{-1}h_v^{-1})$ with $y_e\mapsto-y_e$ changes sign, since $-1$ is central. These are exactly the listed plaquettes. Identifying the end slice with the first slice gives the periodic integral with those signs. The kernel $K_D$ is strictly positive, so $Z^v>0$. Since $T_j^D\ge0$ commutes with the involution $V_v$, $Z^v=\sum_i\lambda_i^D\epsilon_i$ with $\epsilon_i=\pm1$, so $Z^v\le Z$. $\square$

On the cube $B_0\times D=D^4$ all four periods are equal. A coordinate rotation of $D^4$ takes the time axis to any spatial axis and preserves the Wilson weight. So each $z^{(0)}_v$ with one bit is the standard single-plane 't Hooft (vortex) ratio $e^{-F}$ on the symmetric torus, in any coordinate plane.

### 3.2 Exact electric weights

**Lemma 3.2.** Let $\theta^{\rm el}_j(D)=\sum_{\mathbf e\ne0}\sum_{i\in\mathbf e}v_i$ be the weight of all charged states (all momenta, all multiplicities). Then
$$
\theta^{\rm el}_j(D)=\frac{Z-Z_0}{\lambda_0^D},\qquad Z_0=\operatorname{Tr}(P_0T_j^D)=\frac Z8\sum_vz_v,
$$
$$
\frac{8}{\sum_v z_v}-1\ \le\ \theta^{\rm el}_j(D)\ \le\ \theta^{\rm el}_j(D)+\theta^{\rm neu}_j(D)=\theta_j(D),\qquad
\sum_{v\ne0}(1-z_v)\ \le\ \frac{8\,\theta_j(D)}{1+\theta_j(D)} . \tag{3.1}
$$
*Proof.* The vacuum is neutral, so all charged levels are excited, and $\operatorname{Tr}(P_{\mathbf e}T^D)$ for $\mathbf e\ne0$ sums to $Z-Z_0$. $P_0\Omega=\Omega$ gives $\lambda_0^D\le Z_0$, hence $\theta^{\rm el}\ge(Z-Z_0)/Z_0=8/\sum_vz_v-1$. The last inequality is $1+\theta\ge Z/Z_0=8/\sum_v z_v$ rearranged; it is row 2335's (§4) inequality at time $D$. $\square$

### 3.3 Consequences for E(r) and for (3.7)

**Corollary 3.3.** (a) If $E(r)$ holds at cutoff $k$, then $\sum_{v\ne0}(1-z^{(0)}_v)\le1/100$ on the cube $D^4$. (b) If $\theta_j(D)\le1/4096$ (in particular if $R_j\le1/8192$ on the common tail where $G_j\le2^{-14}$, by row 2334 §3), then $\sum_{v\ne0}(1-z^{(j)}_v)\le8/4097<1/512$ on that shape.

*Proof.* (a) C7 gives $\Phi_2\ge8\log(1+\theta_0(D))$ (`cmtek-checkuvanchor-astra62.md:102–106`). So $1+\theta_0\le e^{1/800}$. By (3.1), $\sum_vz_v\ge8e^{-1/800}\ge8(1-1/800)$, so $\sum_{v\ne0}(1-z_v)\le8/800=1/100$. (b) $8\theta/(1+\theta)$ increases in $\theta$; at $1/4096$ it is $8/4097$, and $8\cdot512<4097$. $\square$ (Exact integer steps CHECKED in Lean, §6.)

**Proposition 3.4 (lower bound on R_j by twists).** On the common late tail of row 2334 §2 (where $G_j(D)\le2^{-14}$),
$$
R_j\ \ge\ \frac{8}{\sum_vz^{(j)}_v}-1-\frac{1-e^{-\Sigma_j}}{16384}-G_j(D). \tag{3.4}
$$
*Proof.* $R_j\ge\sum_{\mathbf e\ne0,\,0<E_i\le c_j}v_i(1-a_i)\ge\sum_{\mathbf e\ne0,\,E_i\le c_j}v_i-G_j$, since $\sum_{E_i\le c_j}v_ia_i\le G_j$ (row 2334 §3). The charged low weight is $\theta^{\rm el}$ minus its high part, and the full high part is at most $(1-e^{-\Sigma_j})/16384$ (row 2334 §1). Apply (3.1). $\square$

**Use.** Any rigorous upper bound $\sum_vz^{(j)}_v\le8-\eta$ at one shape, cutoff and side gives $R_j\ge\eta/(8-\eta)-2^{-13}$. If $\eta/(8-\eta)>2^{-13}+2^{-13}$, i.e. $\eta>8/4097$, this refutes $R_j\le1/8192$ there. Conversely, (3.7) holds only if all seven twist ratios are within about $10^{-3}$ of one on every shape. The ratios are two ordinary Wilson integrals: no $\Omega$, $\lambda_0$, graph or cylinder enters.

**Scope.** The criterion is necessary, not sufficient. It is blind to the neutral sector (§4).

## 4. Controls (PROVED for the exact models, ARGUED or GUESSED for the physical ones as marked)

| Control | Twist ratios $z_v$ | Neutral low weight | Which input detects or excludes it |
|---|---|---|---|
| Rank-one transfer $T=\lambda_0\lvert\Omega\rangle\langle\Omega\rvert$ | $z_v=1$ (PROVED: $\Omega$ neutral) | $0$ | Passes everything; consistent. |
| Neutral two-state spectator, weight $x$, tensored | unchanged: the factor $1+x$ multiplies $Z$ and every $Z^v$ (PROVED) | $+x$; in $R_j$ iff $x\ge e^{-c_j}$ | **Not detected** by twists or graph readings. Only $\Phi_2$ itself, i.e. an absolute (non-extensive) free-energy estimate, detects it. No such Wilson estimate exists. |
| Electric spectator: excited state of weight $x$ odd under $V_v$ | $z_v=(1-x)/(1+x)$, so $1-z_v=2x/(1+x)$ (PROVED; Lean `spectator` checks the cleared form) | $0$ | **Detected exactly** by (3.4). |
| Per-torus multiplier $c$ | ratio invariant | — | Fixed by absolute Wilson sewing (row 2334 §3), as before. |
| Per-site multiplier | cancels | — | Cancels in $\Phi_2$ too. |
| Additive Maxwell / weak compact U(1) | flux rotors with box exponents $g^2n^2/2$ on the cube (row 2334 §5) are nearly static at weak coupling; the U(1) analogue of the twist ratio is small (ARGUED) | twelve photon slots on $B_3$, $E<\pi$ (PROVED in row 2334) | Fails the twist criterion (ARGUED) and the photon slots defeat the full low trace (PROVED there). The failing physical step is the absence of a flux-energy gap: a Coulomb phase. |
| SA family at $s=2$ (small box) | $z_v\approx0$ (ARGUED, §2) | zero-mode tower $E\approx\varepsilon_1g^{2/3}$ (ARGUED) | Fails both halves. Same failing step as U(1): electric flux costs nothing. |
| Weak 5D SU(2) guide | Coulomb-like, flux nearly free (GUESSED) | gapless (GUESSED) | Fails; heuristic only. |
| Massive control at fixed large $mr$; strong-coupling Wilson regime | $1-z_v\approx e^{-\sigma r^2}$ (ARGUED; strong coupling: string tension $\approx-\log(\beta/4)$ per lattice plaquette) | $\approx e^{-mr}$ times momentum count | Passes for large enough $\sigma r^2$ and $mr$ (guide §2.4: $r\sqrt\sigma\gtrsim3.3$). |
| Coexistence twin (`gap-wpar-astra62.md`) | not determined by the sources (row 2334 §5 already found no finite-volume eigenvector placement) | not determined | Open. I make no claim. |

## 5. Why the proposed upper-bound methods stop, and the first missing inequality

**The variational trial and the 2×2 compression.** At $s=2$ the trial upper bound $\sup_{f\perp\psi}\langle f,Uf\rangle<z/64$ in the neutral sector of $B_0$ is false (ARGUED, §2.3). No estimate can prove it. So any proof must use $s$ past the crossover.

**Past the crossover.** There the inverse coupling at side $r$ is of order one or smaller. Every Wilson estimate on file uses one of two regimes. SA's flow and volume theorem need inverse couplings at least $2^{1600}$ (CITED above). Convergent cluster or KP expansions need small $\beta$ (`LANE/library/cmteo-complete-cuts.md:343`). The volume estimate (0.1) also carries an *extensive* error $C(1+\log W')n'^4$. A single slow neutral state changes $\Phi_2$ by $O(1)$, far below that error. So no available estimate can see the states that (3.7) must exclude.

**First missing inequality (named).** Fix $s$ with $2^sr_0$ past the crossover uniformly in $k$ (one-loop guide: $s\gtrsim3.88\,W'+O(1)$). On one infinite set of late $k$, common to the four shapes:

1. (electric half, necessary) $\sum_{v\ne0}\bigl(1-Z^v(B_j\times D)/Z(B_j\times D)\bigr)\le8/4097$ for $j=0,1,2,3$; and
2. (neutral half) the neutral low weight $\sum_{\mathbf e=0,\,0<E_i\le c_j}v_i(1-a_i)$ is at most what (3.7) leaves after item 1.

Item 1 is a vortex-free-energy (confinement) estimate in a fixed physical box at order-one coupling. With the Tomboulis–Yaffe inequality (Kanazawa, Thm 1, eq. (4); CITED from `LANE/library/cmteh-litneutral-luna.md:43–45`) it bounds planar Wilson loops by $2[(1-z)/2]^{A_C/r^2}$. In the continuum limit that bound competes with perimeter renormalization, so I draw no area-law conclusion from it. Item 2 has no partition-function form that I found. It needs a neutral gap with a multiplicity count at ordinary time.

**Shortest summary of the obstruction.** (3.7) at a side $r$ says the box is already confining *and* gapped in the neutral sector at time $r$. On the SA family the box at $s=2$ is $\exp(\Theta(2^{1600}))$ times smaller than the confinement length (one-loop guide). So the entrance must be taken at an astronomically large but fixed $s$. There it is a confinement statement at order-one coupling.

## 6. Verification record

**Lean 4.36.0 on the Mac mini (CHECKED by me, kernel).** Folder `/Volumes/SANDISK SSD/lean-replay/r2336/`, file `R2336.lean`, SHA-256 `27d4e6a0ea9d47b1ab0e80c7c0b1100ae25c22e922acab175ddd63ac137d68d3` (same on both machines). Free memory before the run: 48 percent. Command `~/.elan/bin/lean -j1 -M 4000 R2336.lean`, exit 0. The file checks only the integer arithmetic of Corollary 3.3, the 1/100 budget split and the cleared spectator identity. It encodes no Wilson statement. Output verbatim:

```text
'Row2336.twistConstE' does not depend on any axioms
'Row2336.perShape' does not depend on any axioms
'Row2336.budget' does not depend on any axioms
'Row2336.spectator' depends on axioms: [propext, Quot.sound]
exit=0
Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
```

**Guide (floating point, nice, one thread).** `cmteq-low-energy-complement/guide.py` and `guide.out`. It gives the one-loop conversion constants ($3\pi^2/11=2.6917$, $3.8833$ doublings per unit of inverse coupling, $\log_2g^{2/3}\le-532.7$ at $x=2^{1600}$) and the heuristic spectrum sum of §2.4. Its spectrum inputs are GUESSED.

**Not done.** No Monte Carlo of twist ratios. No rigorous lower bound on $\theta_0(D)$ at $s=2$: the small-volume obstruction stays ARGUED, because rigorous control of twisted Wilson integrals in the weak-coupling continuum limit is not available here. The consumer trace through row 2214 P7 and `Offset.su2_fixed_observable_gap_of_infinite_passing` was not run, since the pressure entrance did not pass.

RESULT: (3.7) is NOT proved, and no cutoff-uniform Wilson bound pays any named part of the low weight. PROVED: the time-$D$ twist identities (3.1), the necessary condition $E(r)\Rightarrow\sum_{v\ne0}(1-z^{(0)}_v)\le1/100$ on the cube, the per-shape form $\le8/4097$, and the lower bound (3.4) of $R_j$ by seven 't Hooft twisted Wilson partition ratios (integer steps Lean-checked; exit 0). REJECTED (ARGUED, from the SA floor $x_k\ge2^{1600}$, the one-loop guide and the published small-volume spectrum): the pre-registered test at $s=2$; for every late $k$ with $x_k\gg0.372\log(4r_0)$ (all late $k$ unless the nonexplicit anchor $r_0$ exceeds about $\exp(2^{1600})$) the neutral zero-momentum band $v\ge1/64$ on $B_0$ is occupied, $\theta_0(D)\gtrsim7$ and $\Phi_2\ge8\log8$. So $E(r)$, (3.7) and the relaxed 1673/204800 fail at $s=2$, and at every $s$ with $s\log2+\log r_0\ll2.69\,y$. The entrance remains open only at a fixed $s\gtrsim3.88W'+O(1)$, past the confinement crossover. First unproved step: at such a fixed side, on one infinite common cutoff set, the seven twist deficits $\le8/4097$ on all four shapes (electric half) plus the neutral low weight, which is an order-one-coupling confinement-and-gap estimate that no tool on file reaches.
