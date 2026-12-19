# Row 2295 · Does the ordinary sign of the six-link chair cross on a calibrated Wilson box?

Author: Claude Opus 5.5 (laptop subagent), committee Phase J probe. Record read at
`~/ym4d-lead/clone` revision `b5c9ae23b`. `LANE/` means
`.claude/science/physics-loops/ym4d-hard-route-20261030/`. Primary files read in full:
`LANE/library/cmtei-boxgap-astra62.md` (row 2261, Codex; not checked by another model before
this row), `LANE/library/cmteh-nexito-astra62.md` (row 2252),
`LANE/library/cmtei-checkcrossing-opus.md` (row 2263, check of row 2252).
Numerical GUIDE (floating point, never a proof step):
`scratchpad/cmtej-odd-susceptibility/identity_guide.py`, output `identity_guide.out`.

## 0. Answer in one paragraph

The question stays **open** at the calibrated couplings. I did not prove the signed
susceptibility bound (7) of row 2261, and I did not prove the sign crossing by another route.
I also did not prove that either fails. What this row adds:

1. PROVED: the spatial identity of row 2261, with its orientation and factor, by a second
   derivation. It also gives a new exact form, curvature times a transverse covariant
   difference of curvature, inside one direction-1 layer (§1).
2. PROVED: a second-order pointwise bound. It prices the absolute-value route at exactly
   one factor of the volume $V$ (§1, §5).
3. PROVED: a second derivation of "(7) implies crossing" by the Berry–Esseen inequality, with
   an explicit $h$ (§3).
4. PROVED: crossing at time $D$ follows from crossing at one lattice step, for every neutral
   event, at a fixed cost $C_\delta^{6}$ (§3). So the sign question has no physical-time content.
5. PROVED: (7) can be replaced by a weaker static small-ball condition (S1). The rank-one model
   of row 2261 passes (S1) and fails (7) (§3).
6. CHECKED: the Maxwell bound $\operatorname{Var}G\le 32/\beta^2$. I also identify the step that
   has no SU(2) analogue (§4).
7. PROVED: conditional on all non-direction-1 links, the layers $x_1=k$ are independent O(4)
   sigma models in an SO(4) background connection. All cross-layer covariance of the sign sum
   lives in the conditional layer means. This decomposition prices the same-layer and
   remaining-layer parts. It does not bound either one (§5).

The first unproved step is (S1) at $\beta=\beta_K$, $D=rL^K$ on the cube. It is implied by (7).

## 1. The identity, its factor and orientation

**Conventions.** Quaternions $q=q_0+\mathbf q$, $\operatorname{tr}q=2q_0$, $v\cdot w=\operatorname{Re}(v\bar w)$.
$C=(e_2,e_1,-e_2,e_3,-e_1,-e_3)$, $-C=(-e_2,-e_1,e_2,-e_3,e_1,e_3)$,
$S=\sum_a[\operatorname{tr}U_{a+C}-\operatorname{tr}U_{a-C}]$, $G=S/\sqrt{2V}$, $u(a)=U_1(a)$,
$(T_jv)(a)=U_j(a)v(a+e_j)U_j(a+e_1)^{-1}$, $j=2,3$.

**PROVED (second derivation).**
(i) $(T_ju)(a)$ is the transport along $a\to a+e_j\to a+e_j+e_1\to a+e_1$. Then
$(T_2u)(a)\cdot(T_3u)(a)=\tfrac12\operatorname{tr}[(T_2u)(a)(T_3u)(a)^{-1}]$. The steps of this loop are
$(+e_2,+e_1,-e_2,+e_3,-e_1,-e_3)=C$. So $\langle T_2u,T_3u\rangle=\tfrac12\sum_a\operatorname{tr}U_{a+C}$.

(ii) Left and right multiplication by unit quaternions is orthogonal. Shifting the index gives
$(T_j^*w)(b)=U_j(b-e_j)^{-1}w(b-e_j)U_j(b-e_j+e_1)$: the detour along $-e_j$. The loop of
$(T_2^*u)(b)\cdot(T_3^*u)(b)$ has steps $(-e_2,+e_1,+e_2,-e_3,-e_1,+e_3)$ from $b$. Its vertex
cycle is $b,b-e_2,b+e_1-e_2,b+e_1,b+e_1-e_3,b-e_3$. This is the reverse of the cycle of the
$-C$ loop based at $b+e_1$. Reversal does not change an SU(2) trace. So
$\langle T_2^*u,T_3^*u\rangle=\tfrac12\sum_a\operatorname{tr}U_{a-C}$.

(iii) $\langle T_2u,T_3u\rangle=\langle u,T_2^*T_3u\rangle$ and $\langle T_2^*u,T_3^*u\rangle=\langle u,T_3T_2^*u\rangle$.
Hence
$$S=2\{\langle T_2u,T_3u\rangle-\langle T_2^*u,T_3^*u\rangle\}=2\langle u,[T_2^*,T_3]u\rangle. \tag{1.1}$$
With $H_a=u(a)\cdot([T_2^*,T_3]u)(a)$ we get $G=\sqrt{2/V}\sum_aH_a$. Spatial translation invariance
of the padded law then gives $\operatorname{Var}_BG=(2/V)\cdot V\sum_y\operatorname{Cov}_B(H_0,H_y)=2\sum_y\operatorname{Cov}_B(H_0,H_y)$.
Row 2261's orientation and factor are correct.

**PROVED (new form: integration by parts inside one transverse plane).** Put $D_j=T_j-I$. Since
$T_j$ is orthogonal, $D_j^*=T_j^*-I=-T_j^*D_j$. Then $[T_2^*,T_3]=[D_2^*,D_3]$ and
$\langle D_2^*u,D_3^*u\rangle=\langle D_2u,T_2T_3^*D_3u\rangle$. Also $I-T_2T_3^*=(D_3-D_2)T_3^*$. Hence
$$S=2\langle D_2u,D_3u\rangle-2\langle D_2^*u,D_3^*u\rangle
=2\,\langle D_2u,\,(D_2-D_3)\,D_3^*u\rangle. \tag{1.2}$$
Here $|D_ju(a)|=|1-U_f|$ for the $1j$ face $f$ at $a$. So (1.2) keeps both transport orders in one
expression. It reads: (12-curvature) times (the transverse covariant difference $D_2-D_3$ of
the backward 13-curvature). Each term of (1.2) involves only $u$ on one layer $x_1=k$ and the
direction-2,3 links on the layers $k,k+1$.

**PROVED (symmetry).** A rotation by $\pi$ about the 1-axis sends the $\pm e_j$ detours to the
$\mp e_j$ detours ($j=2,3$). So it sends $T_j\leftrightarrow T_j^*$ and $S\mapsto-S$. The reflection
$x_1\mapsto-x_1$ sends $+C$ chairs to $+C$ chairs, so $S\mapsto S$. The full inversion is the product of the two.
So a persistent sign of $G$ would break a proper lattice rotation, not only parity.

**PROVED (second-order pointwise bound).** Each chair loop is the product of two plaquettes based at a common point.
For $+C$ at $a$ these are the 12 face and the 13 face at $a$. For $-C$ at $a$ they are the 12 face at $a-e_1-e_2$
and the 13 face at $a-e_1-e_3$. For quaternions, $2-\operatorname{tr}(PQ)=|1-PQ|^2\le2|1-P|^2+2|1-Q|^2$.
With $e_f=1-\tfrac12\operatorname{tr}U_f$ we have $|1-U_f|^2=2e_f$. Both traces are at most 2, so
$|g_a|\le\max(2-\operatorname{tr}U_{a+C},\,2-\operatorname{tr}U_{a-C})$. This gives
$$|g_a|\le4\sum_{f\in F(a)}e_f,\qquad \sum_a|g_a|\le8\,\mathcal E_{\rm sl},\qquad
\mathcal E_{\rm sl}=\sum_{f\in\{12,13\text{ faces}\}}e_f, \tag{1.3}$$
because each 12 or 13 face lies in exactly two sets $F(a)$. The same bound holds for $H_a$ with
constant 2, because each 6-loop in $H_a$ is also a product of a 12 face and a 13 face that share an edge.
Row 2261 had the first-order bound $|H_a|\le|1-U_{p}|+|1-U_{p'}|$. Bound (1.3) is second order in curvature.

**CHECKED (GUIDE, floating point).** On random slices of shapes $3\times4\times5$, $4^3$ and $5\times3\times6$
at three spreads, the path sum, the operator forms (1.1) and the form (1.2) agree to $\le4\times10^{-14}$.
$\max_a|g_a|/(\text{bound }(1.3))\le0.72$. See `identity_guide.out`.

## 2. Tests of a static bound

**PROVED (Haar, $\beta=0$).** Each chair is a simple 6-link loop, so its holonomy is Haar.
Then $\mathbb E\operatorname{tr}U_w=0$ and $\mathbb E(\operatorname{tr}U_w)^2=1$. Two loops with different link sets are
orthogonal: integrate a link that lies in one of them only. With the $2V$ supports distinct for $D\ge3$
(CITED row 2261 line 23 and row 2247), $\operatorname{Var}G=1$ exactly. So (7) and (S1) below hold at
$\beta=0$, on every shape, for every $D\ge3$.

**PROVED (common sign bias).** Take $G=\sigma M+Z$ with a fair sign $\sigma$, $M\ge0$ and local $Z$ of
variance $O((1+\beta)^{-2})$. Then $(1+\beta)^2\operatorname{Var}G\ge(1+\beta)^2M^2$. When the bias $M\gg(1+\beta)^{-1}$, both (7) and (S1) fail.
This is correct, because the ordinary sign then persists. Neither static condition certifies that model.

## 3. From a static bound to the crossing

Here is the input from row 2261 (CITED; I re-read its proof, and the structure holds; constants not tracked).
Let $\eta$ be everything in the padded cylinder except the packed marked pairs on slice $t$. Then
$G(X_t)=b_\eta+\sum_jF_j$ with independent $F_j$. Each $F_j$ has range at most $C_0/\sqrt V$. The
conditional variance satisfies $\sigma_\eta^2\ge c/(1+\beta)^2$ (its (3)). The time-0 reading is $\eta$-measurable.

**PROVED (Berry–Esseen in place of the continuity theorem).** Put $X_j=F_j-\mathbb E_\eta F_j$, so $|X_j|\le C_0/\sqrt V$.
Then $\sum_j\mathbb E|X_j|^3\le(C_0/\sqrt V)\sigma_\eta^2$. The Berry–Esseen inequality for independent,
non-identically distributed summands (CITED, constant $\le0.56$, Shevtsova 2010) gives, for every $\eta$,
$$\sup_z\Big|\mathbb P\Big(\tfrac{G(X_t)-m_\eta}{\sigma_\eta}\le z\,\Big|\,\eta\Big)-\Phi(z)\Big|\le
\epsilon_V:=\frac{0.56\,C_0(1+\beta)}{\sqrt{cV}}. \tag{3.1}$$
At $\beta=\beta_K=O(\log D)$ and $V\ge D^3$ this tends to zero. It confirms row 2261's uniform CLT with
an explicit rate.

**PROVED (weaker sufficient condition).** Suppose that for some $K,\varepsilon>0$
$$\text{(S1)}\qquad \mathbb P_B\big(|G(X_t)|\le K/(1+\beta)\big)\ge\varepsilon .$$
Put $M=(2/\varepsilon)^{1/2}$. Conditional Chebyshev gives $\mathbb P(|G-m_\eta|>M\sigma_\eta)\le\varepsilon/2$. On the
intersection with (S1), $|m_\eta|\le K/(1+\beta)+M\sigma_\eta\le K'\sigma_\eta$, where $K'=Kc^{-1/2}+M$. So
$\mathbb P(|m_\eta|\le K'\sigma_\eta)\ge\varepsilon/2$. On that $\eta$-event, (3.1) bounds both conditional sign
probabilities of $G(X_t)$ below by $\Phi(-K')-\epsilon_V$, whatever sign $\eta$ fixes at time 0. Now use three facts:
- Inversion preserves the padded law, so $\mathbb P_B(G>0)=\mathbb P_B(G<0)$.
- $\mathbb P_B(G=0)=0$. The conditional law is absolutely continuous, and $F_j$ is a nonconstant polynomial on the connected $S^3\times S^3$.
- The two endpoint marginals are equal.

So $p_B=1/2$ and $Q_B=\tfrac12\mathbb P(\text{indicators differ})$. Hence
$$\frac{Q_B(\{G>0\})}{p_B(1-p_B)}=4Q_B\ \ge\ \varepsilon\,\big(\Phi(-K')-\epsilon_V\big)\qquad(\text{every }t\ge1). \tag{3.2}$$
Condition (7) implies (S1). Chebyshev with $\operatorname{Var}_BG\le2C_*/(1+\beta)^2$ and $K=2\sqrt{C_*}$ gives $\varepsilon=1/2$.
So (7) gives $h\ge\tfrac12(\Phi(-2\sqrt{C_*/c}-2)-o(1))$. This is a second derivation of row 2261's
"what (7) would buy". The conclusion agrees.

**PROVED ((S1) is strictly weaker than (7) in finite models).** Row 2261's rank-one model mixes a
fixed fraction $\alpha$ of Haar into a law with $\mathbb EG^2\to\infty$. Its time slices are independent. Its
$\mathbb EG^2$ is unbounded, so (7) fails. The Haar part gives $\mathbb P(|G|\le K)\ge\alpha(1-K^{-2})$, so (S1)
holds. Its crossing ratio is one. (S1) is also not necessary: independent slices with $G=\pm M$
have crossing ratio one and violate (S1) once $M$ exceeds the window.

**PROVED (time monotonicity: one step suffices).** In the stationary chain of row 2252,
$Q_\pi(t)=p(1-p)-\langle f,M^tf\rangle_\pi$ with $f=\mathbf 1_A-p$. $M$ is self-adjoint and positive semidefinite on $L^2(\pi)$,
by conjugation with the Perron vector of the PSD kernel $A$ (row 2252 line 153). So
$\langle f,M^tf\rangle=\int\lambda^t\,d\mu_f$ with $\lambda\in[0,1]$, which does not increase in $t$. Thus $Q_\pi(t)$ does not decrease.
Combine this with (4) of row 2252 per event, applied once to each of the three factors:
$$\frac{Q_B(A;D)}{p_B(1-p_B)}\ \ge\ C_\delta^{-6}\,\frac{Q_B(A;1)}{p_B(1-p_B)}\qquad\text{for every neutral }A. \tag{3.3}$$
So the sign question at the physical separation $D$ reduces to one lattice time step. This
applies to every event in (9). It does not transfer to failure: crossing at $D$ need not give
crossing at time 1.

**ARGUED (partial converse).** If $\mathbb E(G_1-G_0)^2\le C/(1+\beta)^2$, then crossing at time 1 forces (S1).
A sign change needs $|G_0|\le|G_1-G_0|$. That increment bound is itself a susceptibility of the
same kind, so this converse is not unconditional.

## 4. The exact Maxwell analogue

**CHECKED by hand (row 2261 line 179).** Take a noncompact Gaussian $A$ on $(\ker d)^\perp$ with density
$\propto e^{-\beta\|dA\|^2/2}$. Then $F=dA$ is Gaussian on $\operatorname{im}d$ with covariance $\beta^{-1}P_{\operatorname{im}d}$.
Each chair trace is $2\cos(\ell\cdot F)$ with $\|\ell\|^2=2$, and each face lies in $N_0=2$ chairs in
total (one of each sign). Then $|\nabla_FG|^2\le(4N_0/V)\sum_\ell\sin^2(\ell\cdot F)$ and $\mathbb E\sin^2\le2/\beta$.
Gaussian Poincaré with constant $\beta^{-1}$ gives
$\operatorname{Var}G\le32/\beta^2$ on every torus, despite the massless photon.

**What does not transfer (ARGUED).** The proof works because $G$ depends only on $F$, and $F$ is white with
covariance at most $1/\beta$. In the potential $A$ the Poincaré constant is $1/(\beta\lambda_{\min}(d^*d))\sim D^2/\beta$.
In SU(2) Wilson the curvatures are not free coordinates. The link Langevin Poincaré constant
at weak coupling is not $O(1/\beta)$: it is governed by the slowest gauge-invariant mode on the box.
The tool screen `LANE/library/cmte-posscreen-opus.md` line 228 records Bakry–Émery,
Brascamp–Lieb and infrared bounds as unavailable for 4D SU(2) Wilson. So the Maxwell proof gives
no Wilson estimate. It shows that (7) is consistent with a massless spectrum. It does not show that (7) needs a gap.

## 5. Attack on (7) at the calibrated couplings, and what it costs

**PROVED (layer decomposition).** Let $W$ be all temporal links and all direction-2 and
direction-3 links in the whole padded cylinder. Every plaquette that contains a direction-1
link lies in a $10$, $12$ or $13$ plane. It contains exactly two direction-1 links, both with the same $x_1$.
So, given $W$, the direction-1 fields $u_k$ on the layers $x_1=k$ are independent. Each one is an
O(4) model on the 3D lattice $(x_2,x_3,\tau)$ with weight $\exp\{\beta\sum_{j\in\{0,2,3\}}\langle u_k,T_ju_k\rangle\}$.
Here $T_j$ acts by an SO(4) transport built from $W$, and the caps have the same form. By (1.2),
$S=\sum_kS_k$ where $S_k$ is a quadratic form of $u_k$ on slice $t$ alone. Hence
$$\operatorname{Var}_BS=\sum_k\mathbb E\operatorname{Var}(S_k\mid W)+\operatorname{Var}\Big(\sum_km_k(W)\Big),\qquad m_k=\mathbb E[S_k\mid W], \tag{5.1}$$
and $\operatorname{Cov}(S_k,S_l)=\operatorname{Cov}(m_k,m_l)$ for $k\ne l$. In a flat $W$ the $T_j$ commute and $S_k\equiv0$.
The rotation of §1 preserves layers and gives $m_k(RW)=-m_k(W)$.

**Pricing (PROVED inequalities; the sizes they need are not proved).**
- *Padding boundary.* Slices are spatially periodic, so there is no spatial boundary. Row 2252 (4)
  gives $C_\delta^{-1}\mathbb E_\pi G^2\le\mathbb E_BG^2\le C_\delta\mathbb E_\pi G^2$. This is a fixed factor, independent of $K$.
- *Contact* ($|y|_\infty\le2$, 125 sites). By (1.3) for $H$ and Cauchy–Schwarz, the contact part of
  $\sum_y\operatorname{Cov}(H_0,H_y)$ is at most $125\cdot64\max_f\mathbb E_Be_f^2$, since $\mathbb E_BH_0^2\le64\max_f\mathbb E_Be_f^2$. For (7) this needs the local moment
  $\mathbb E_Be_f^2\le C/\beta^2$ at the calibrated couplings. That is a small-field estimate. It is not proved here.
- *Same layer* $\sum_k\mathbb E\operatorname{Var}(S_k\mid W)$. This is a quadratic-gradient susceptibility of a 3D O(4) model
  in a curved background, summed over a $D\times D$ plane. No decay input is available, and it is open.
- *Remaining layers* $\operatorname{Var}(\sum_km_k)$. This is the slow conditional mean, carried only by
  $W$-measurable functions. It is open.
- *Absolute route.* (1.3) gives $(1+\beta)^2\operatorname{Var}_BG\le32(1+\beta)^2\,\mathbb E_B\mathcal E_{\rm sl}^2/V$. With
  $\mathcal E_{\rm sl}\approx2V\bar e$ and $\bar e\asymp1/\beta$, the right side has order $V$. The remaining cost is exactly
  one factor $V$, the CLT cancellation among the $V$ terms. No pointwise or plane-wise
  absolute bound can supply it.
- *Plane or Fourier band test.* A single-plane sum has the same structure with $D^2$ in place of $V$.
  The zero-$p_1$ band is (5.1). Neither gains a power without a correlation-decay input. I
  found no power saving with an explicit remaining cost at $\beta=\beta_K$.

**First unproved step (GUESSED to be the right one; not proved).** (S1) on $\Sigma_0=D^3$ at
$\beta=\beta_K$, $D=rL^K$, with the padding of row 2252 at fixed $\delta$, for a common infinite set of $K$:
$$\mathbb P_B\big(|G(X_t)|\le K_0/(1+\beta_K)\big)\ge\varepsilon_0 .$$
(7) implies it. A route to either needs a weak-coupling decorrelation estimate at all scales
from $a$ to $r$ for local gauge-invariant readings. In size it is a UV, multiscale (Balaban-type)
input, not the mass gap: the Maxwell case passes with a massless photon. It is not available in the
record or in the literature I know of at the needed strength.

## 6. Negative-result discipline

Neither failure was established.
- Divergence of (7) or of (S1) in Wilson: no proof. Perturbatively $\operatorname{Var}G=O(\beta^{-2})$. The
  leading continuum operator has dimension 5, and the variance is dominated by its UV contact.
  This is ARGUED, not a proof.
- Failure of the time crossing: no proof. By (3.3) it would need failure already at one lattice step.
- The two are logically separate. (7) and (S1) are sufficient, not necessary (§3 examples). So a
  future divergence of (7) would not refute the crossing.

## 7. Other three shapes $(2D)^iD^{3-i}$

The geometric inputs are the same for every shape, at the same cutoffs. They are already proved:
- periodic inversion and the $\pi$-rotation about the 1-axis are symmetries of each box, so $p_B=1/2$;
- the pair packing with $c_0V$ pairs (row 2261 line 67);
- the identity (1.1)–(1.2) with $V=2^iD^3$;
- the layer decomposition (5.1), with $D_1=2D$ layers when axis 1 is doubled;
- the monotonicity (3.3).

The analytic input (S1) or (7) must be proved separately on each shape. One proof would cover all four
shapes at once if it gave a covariance decay uniform in the box shape. Since the cube does not pass, there is
nothing further to transfer.

## 8. Coupling and side range of what is proved

| Statement | Range | Status |
|---|---|---|
| $\operatorname{Var}_BG=1$, so (7), (S1) and crossing via (3.2) | $\beta=0$, all $D\ge3$, all shapes | PROVED (distinct supports CITED) |
| (7), hence crossing of the sign | $0\le\beta\le0.816009490$, all sufficiently large even $D$ (periods $\ge26$) | CITED row 2261 lines 165–177 (author-proved, not checked by another model) |
| Fresh variance, narrow and alternating intervals | all $\beta\ge0$, $D\ge3$, all shapes | CITED row 2261 (2)–(6) |
| (S1) or (7) $\Rightarrow$ crossing with explicit $h$ (3.2) | all $\beta$, $D$, $t\ge1$ | PROVED here |
| Time-$D$ crossing $\ge C_\delta^{-6}\times$ time-1 crossing (3.3) | all neutral events, all $\beta$, $D$ | PROVED here |
| Maxwell $\operatorname{Var}G\le32/\beta^2$ | noncompact Gaussian, every torus | CHECKED here |
| (7) or (S1) at $\beta=\beta_K$ | calibrated family | OPEN |

## 9. Lean and provenance

No exact finite computation is a proof step here. No Lean job ran. There is no `#print axioms`
output. All proofs are by hand, by Claude Opus 5.5, and are not checked by another model. My
re-derivations of row 2261's identity (§1) and of its implication (§3) are a cross-provider
reading of a Codex row. The floating-point GUIDE checks only the identities and bound (1.3).

RESULT: PROVED by hand (Claude Opus 5.5, unchecked) the following. Row 2261's identity $S=2\langle u,[T_2^*,T_3]u\rangle$ holds, with its orientation and factor, $\operatorname{Var}_BG=2\sum_y\operatorname{Cov}_B(H_0,H_y)$. A new exact form $S=2\langle D_2u,(D_2-D_3)D_3^*u\rangle$ holds inside one layer. A second-order pointwise bound $|g_a|\le4\sum e_f$ shows that the absolute route misses by exactly one factor $V$. Berry–Esseen re-derives "(7) $\Rightarrow$ sign crossing" with an explicit $h$. (7) can be weakened to the small-ball condition (S1). Crossing at time $D$ is at least $C_\delta^{-6}$ times crossing at one lattice step, for every neutral event. The layer decomposition (5.1) puts all cross-layer covariance in the conditional means given the non-direction-1 links. Maxwell's $\operatorname{Var}G\le32/\beta^2$ is CHECKED. FAILED: there is no estimate for the sign or its susceptibility at the calibrated couplings on any shape. Neither divergence of the static bound nor failure of the crossing is shown. The only proved coupling ranges remain $\beta=0$ and the cited strong-coupling interval $\beta\le0.816009490$ at large even $D$. FIRST UNPROVED STEP: (S1), $\mathbb P_B(|G|\le K_0/(1+\beta_K))\ge\varepsilon_0$ on the cube $D^3$, $D=rL^K$, along a common infinite set of $K$. It is implied by (7), and it needs a weak-coupling multiscale decorrelation input. Then the same is needed on the other three shapes, and the other neutral channels and thermal multiplicities remain.
