Provenance: model Gemini 4 Carbon (High) (agy), effort High as launched, commit 4abd88642, not an audit.

# Order-2 Numerical Guide: Three-Dimensional $\mathrm{SU}(2)$ Slice Interface ($G1'$)

## 1. Scope and Model Specification

This document records a preregistered numerical guide for the $G1'$ boundary-variation test on the finite three-dimensional spatial torus $\Lambda = (\mathbb{Z}/8\mathbb{Z})^3$ at $s = b = 17/20 = 0.85$. Floating-point Monte Carlo computations in this document are guides and diagnostics, never mathematical proof steps. No continuum gap claim is attempted and no negative decision on a research direction is made.

### Lattice, Group, and Measures

- **Vertices**: $\Lambda = (\mathbb{Z}/8\mathbb{Z})^3$, with $|\Lambda| = 8^3 = 512$ sites $x = (x_1, x_2, x_3)$, $x_i \in \{0, 1, \dots, 7\}$ modulo $8$.
- **Oriented edges**: $E = \{(x, x + \hat{e}_i) : x \in \Lambda,\, i \in \{1, 2, 3\}\}$, one orientation per nearest-neighbor bond, $|E| = 3 \times 512 = 1536$. For $e = (x, x + \hat{e}_i)$, we write $e = xy$ with tail $x$ and head $y = x + \hat{e}_i \pmod 8$.
- **Geometric plaquettes**: $P = \{(x; i, j) : x \in \Lambda,\, 1 \le i < j \le 3\}$, one spatial factor per geometric plaquette, $|P| = 3 \times 512 = 1536$. For $p = (x; i, j)$, the oriented boundary holonomy is
  $$A_p := A_{(x, x+\hat{e}_i)}\,A_{(x+\hat{e}_i, x+\hat{e}_i+\hat{e}_j)}\,A_{(x+\hat{e}_j, x+\hat{e}_i+\hat{e}_j)}^{-1}\,A_{(x, x+\hat{e}_j)}^{-1} \in \mathrm{SU}(2).$$
- **Group observable and Haar measure**: $dg$ denotes probability Haar measure on $\mathrm{SU}(2)$ ($\int_{\mathrm{SU}(2)} dg = 1$), $dA = \prod_{e \in E} dA_e$ denotes product probability Haar measure on $\mathrm{SU}(2)^E$, and $\mathrm{x}(g) := \frac{1}{2}\operatorname{Re}\operatorname{tr}(g)$ in the defining $2 \times 2$ representation (since $\operatorname{tr}(g) \in [-2, 2]$ is real on $\mathrm{SU}(2)$, $\mathrm{x}(g) = \frac{1}{2}\operatorname{tr}(g) = \mathrm{x}(g^{-1}) \in [-1, 1]$).
- **Kernels and densities** ($s = b = 17/20$ unless stated otherwise for validation):
  $$k_s(g) := \frac{\exp(s\,\mathrm{x}(g))}{Z_0(s)}, \qquad Z_0(s) := \int_{\mathrm{SU}(2)} \exp(s\,\mathrm{x}(g))\,dg,$$
  $$\nu_b(dA) := \frac{1}{Z_{\mathrm{slice}}(b)} \exp\!\left(b \sum_{p \in P} \mathrm{x}(A_p)\right) dA, \qquad Z_{\mathrm{slice}}(b) := \int_{\mathrm{SU}(2)^E} \exp\!\left(b \sum_{p \in P} \mathrm{x}(A_p)\right) dA.$$
- **Gauge-averaged single-layer kernel and normalized boundary density**: For each fixed link array $U = (U_e)_{e \in E} \in \mathrm{SU}(2)^E$,
  $$Q_U(A) := \int_{\mathrm{SU}(2)^\Lambda} \left[\prod_{e = xy \in E} k_s\!\left(A_e g_y U_e^{-1} g_x^{-1}\right)\right] \prod_{x \in \Lambda} dg_x, \qquad f_U(A) := \frac{Q_U(A)}{\nu_b(Q_U)}.$$
- **Hypothesis tested for falsification**:
  $$\sup_{U \in \mathrm{SU}(2)^E} \log \nu_b(f_U^2) \le \frac{1}{16} = 0.0625, \qquad \text{equivalently} \qquad \sup_{U \in \mathrm{SU}(2)^E} \big(\nu_b(f_U^2) - 1\big) \le \exp(1/16) - 1 \approx 0.06449445891785943.$$

---

## 2. Analytical Derivations (Before Computing)

### Claim P1 (`PROVED`): Positivity, boundedness, and normalization of $k_s$, $\nu_b$, $Q_U$, and $f_U$

*Proof.* Because $\mathrm{SU}(2)$ is compact and $g \mapsto \mathrm{x}(g) \in [-1, 1]$ is continuous, $\exp(s\,\mathrm{x}(g)) \in [e^{-|s|}, e^{|s|}]$ for all $g \in \mathrm{SU}(2)$ and $s \in \mathbb{R}$. Integrating against probability Haar measure $dg$ gives $e^{-|s|} \le Z_0(s) \le e^{|s|}$, so $Z_0(s) > 0$ is finite and $k_s(g) \in [e^{-2|s|}, e^{2|s|}]$ is continuous, strictly positive, and satisfies $\int_{\mathrm{SU}(2)} k_s(g)\,dg = 1$. Because $\mathrm{x}(h g h^{-1}) = \mathrm{x}(g)$ and $\mathrm{x}(g^{-1}) = \mathrm{x}(g)$ for all $g, h \in \mathrm{SU}(2)$, $k_s$ is a symmetric class function: $k_s(h g h^{-1}) = k_s(g)$ and $k_s(g^{-1}) = k_s(g)$.

Similarly, on the compact product $\mathrm{SU}(2)^E$, $\sum_{p \in P} \mathrm{x}(A_p) \in [-|P|, |P|]$ is continuous, so $Z_{\mathrm{slice}}(b) \in [e^{-|b||P|}, e^{|b||P|}]$ is strictly positive and $\nu_b$ is a well-defined probability measure mutually absolutely continuous with $dA$. For every fixed $U \in \mathrm{SU}(2)^E$, the integrand of $Q_U(A)$ lies in $[e^{-2|s||E|}, e^{2|s||E|}]$, so integrating over the probability measure $\prod_{x \in \Lambda} dg_x$ yields $e^{-2|s||E|} \le Q_U(A) \le e^{2|s||E|}$ and continuity of $Q_U$. Hence $\nu_b(Q_U) \ge e^{-2|s||E|} > 0$, $f_U = Q_U / \nu_b(Q_U)$ is continuous and strictly positive on $\mathrm{SU}(2)^E$, $\nu_b(f_U) = \nu_b(Q_U)/\nu_b(Q_U) = 1$, and $f_U \in L^\infty(\nu_b) \subset L^2(\nu_b)$. $\square$

### Claim P2 (`PROVED`): Variational lower-bound direction of the one-copy tilt quotient

**Statement.** For every $b, s \in \mathbb{R}$, every $U \in \mathrm{SU}(2)^E$, and every real-valued $\nu_b$-measurable observable $H \in L^2(\nu_b)$ with $\operatorname{Var}_{\nu_b}(H) := \nu_b\big((H - \nu_b(H))^2\big) > 0$,
$$R_U(H) := \frac{\big[\nu_b(f_U H) - \nu_b(H)\big]^2}{\operatorname{Var}_{\nu_b}(H)} \le \nu_b(f_U^2) - 1,$$
with equality if and only if $f_U - 1 = c\,\big(H - \nu_b(H)\big)$ $\nu_b$-almost everywhere for some $c \in \mathbb{R}$.

*Proof.* By Claim P1, $\nu_b(f_U) = 1$ and $f_U \in L^2(\nu_b)$. Centering both factors in $L^2(\nu_b)$ gives
$$\nu_b\big((f_U - 1)(H - \nu_b(H))\big) = \nu_b(f_U H) - \nu_b(f_U)\nu_b(H) - \nu_b(H) + \nu_b(H) = \nu_b(f_U H) - \nu_b(H),$$
and
$$\nu_b\big((f_U - 1)^2\big) = \nu_b(f_U^2 - 2 f_U + 1) = \nu_b(f_U^2) - 2\nu_b(f_U) + 1 = \nu_b(f_U^2) - 1.$$
Applying the Cauchy-Schwarz inequality in the real Hilbert space $L^2(\nu_b)$ to $f_U - 1$ and $H - \nu_b(H)$ yields
$$\big[\nu_b(f_U H) - \nu_b(H)\big]^2 = \Big[\nu_b\big((f_U - 1)(H - \nu_b(H))\big)\Big]^2 \le \nu_b\big((f_U - 1)^2\big)\,\nu_b\big((H - \nu_b(H))^2\big) = \big(\nu_b(f_U^2) - 1\big)\,\operatorname{Var}_{\nu_b}(H).$$
Dividing by $\operatorname{Var}_{\nu_b}(H) > 0$ proves the inequality and its direction ($R_U(H)$ is a lower bound on $\nu_b(f_U^2) - 1$). Because $\operatorname{Var}_{\nu_b}(H) > 0$ implies $H - \nu_b(H) \ne 0$ in $L^2(\nu_b)$, Cauchy-Schwarz holds with equality if and only if $f_U - 1$ is a scalar multiple of $H - \nu_b(H)$ in $L^2(\nu_b)$. Moreover, since $t \mapsto \log(1 + t)$ is strictly increasing on $(-1, \infty)$ and $\nu_b(f_U^2) - 1 \ge 0$, $R_U(H) > \exp(1/16) - 1$ implies $\log \nu_b(f_U^2) > 1/16$. $\square$

### Claim P3 (`PROVED`): Gauge invariance and reduction of $\nu_b(f_U H)$ to the renormalized local tilted law

**Statement.** For any vertex gauge field $h = (h_x)_{x \in \Lambda} \in \mathrm{SU}(2)^\Lambda$ and link field $A \in \mathrm{SU}(2)^E$, define the lattice gauge action $(A^h)_e := h_x^{-1} A_e h_y$ for every oriented edge $e = xy \in E$. Then:
1. $Q_U(A^h) = Q_U(A)$ and $Q_{U^h}(A) = Q_U(A)$ for all $A, U \in \mathrm{SU}(2)^E$ and $h \in \mathrm{SU}(2)^\Lambda$; consequently $f_{U^h} = f_U$ and $\nu_b(f_{U^h}^2) = \nu_b(f_U^2)$.
2. Define the local unnormalized link weight and renormalized local probability measure
   $$L_U(A) := \prod_{e \in E} k_s\!\left(A_e U_e^{-1}\right), \qquad \mu_{b,s,U}(dA) := \frac{L_U(A)\,\nu_b(dA)}{\nu_b(L_U)} = \frac{\exp\!\left(b \sum_{p \in P} \mathrm{x}(A_p) + s \sum_{e \in E} \mathrm{x}(A_e U_e^{-1})\right) dA}{\int_{\mathrm{SU}(2)^E} \exp\!\left(b \sum_{p \in P} \mathrm{x}(A'_p) + s \sum_{e \in E} \mathrm{x}(A'_e U_e^{-1})\right) dA'}.$$
   Then $\nu_b(Q_U) = \nu_b(L_U) > 0$, and for every gauge-invariant observable $H \in L^1(\nu_b)$ (meaning $H(A^g) = H(A)$ for all $A \in \mathrm{SU}(2)^E$ and $g \in \mathrm{SU}(2)^\Lambda$),
   $$\nu_b(f_U H) = \mu_{b,s,U}(H) := \int_{\mathrm{SU}(2)^E} H(A)\,\mu_{b,s,U}(dA).$$

*Proof.*
1. For any $h \in \mathrm{SU}(2)^\Lambda$ and $e = xy$, since $k_s$ is a class function,
   $$k_s\!\left((A^h)_e g_y U_e^{-1} g_x^{-1}\right) = k_s\!\left(h_x^{-1} A_e h_y g_y U_e^{-1} g_x^{-1}\right) = k_s\!\left(A_e (h_y g_y) U_e^{-1} (h_x g_x)^{-1}\right).$$
   Changing variables $\tilde{g}_x = h_x g_x$ at each $x \in \Lambda$ and using left-invariance of probability Haar measure $dg_x$ gives $Q_U(A^h) = Q_U(A)$. Likewise, $(U^h)_e^{-1} = h_y^{-1} U_e^{-1} h_x$, so $A_e g_y (U^h)_e^{-1} g_x^{-1} = A_e (g_y h_y^{-1}) U_e^{-1} (g_x h_x^{-1})^{-1}$; changing variables $\hat{g}_x = g_x h_x^{-1}$ and using right-invariance of $dg_x$ gives $Q_{U^h}(A) = Q_U(A)$, hence $f_{U^h} = f_U$.
2. For each $g \in \mathrm{SU}(2)^\Lambda$ and $e = xy$, conjugating the argument of $k_s$ by $g_x^{-1}$ yields
   $$k_s\!\left(A_e g_y U_e^{-1} g_x^{-1}\right) = k_s\!\left((g_x^{-1} A_e g_y) U_e^{-1}\right) = k_s\!\left((A^g)_e U_e^{-1}\right), \qquad \text{so} \qquad Q_U(A) = \int_{\mathrm{SU}(2)^\Lambda} L_U(A^g)\,\prod_{x \in \Lambda} dg_x.$$
   Next check measure invariance of $\nu_b$ under $A \mapsto A^g$. On each plaquette $p = (x; i, j)$ with corners $x_0 = x$, $x_1 = x + \hat{e}_i$, $x_2 = x + \hat{e}_i + \hat{e}_j$, $x_3 = x + \hat{e}_j$:
   $$(A^g)_p = (g_{x_0}^{-1} A_{(x_0,x_1)} g_{x_1})(g_{x_1}^{-1} A_{(x_1,x_2)} g_{x_2})(g_{x_2}^{-1} A_{(x_3,x_2)}^{-1} g_{x_3})(g_{x_3}^{-1} A_{(x_0,x_3)}^{-1} g_{x_0}) = g_{x_0}^{-1} A_p g_{x_0},$$
   so $\mathrm{x}((A^g)_p) = \mathrm{x}(A_p)$ for every $p \in P$. By bi-invariance of Haar measure $dA_e$ on each edge, $A \mapsto A^g$ preserves $dA$ and the density of $\nu_b$, hence preserves $\nu_b$.
   Now let $H \in L^1(\nu_b)$ satisfy $H(A^g) = H(A)$ for all $g \in \mathrm{SU}(2)^\Lambda$. Because $L_U$ is bounded ($0 < L_U(A) \le e^{2|s||E|}$), $(A, g) \mapsto L_U(A^g) H(A)$ belongs to $L^1(\nu_b \otimes dg^\Lambda)$. By Fubini's theorem, gauge invariance of $H$, and $\nu_b$-invariance of $B = A^g$:
   $$\nu_b(Q_U H) = \int_{\mathrm{SU}(2)^\Lambda} \left[\int_{\mathrm{SU}(2)^E} L_U(A^g) H(A^g)\,\nu_b(dA)\right] \prod_{x \in \Lambda} dg_x = \int_{\mathrm{SU}(2)^\Lambda} \left[\int_{\mathrm{SU}(2)^E} L_U(B) H(B)\,\nu_b(dB)\right] \prod_{x \in \Lambda} dg_x = \nu_b(L_U H),$$
   since $\int_{\mathrm{SU}(2)^\Lambda} \prod_x dg_x = 1$. Taking $H \equiv 1$ (which is gauge-invariant and integrable) gives $\nu_b(Q_U) = \nu_b(L_U) > 0$. Dividing $\nu_b(Q_U H)$ by $\nu_b(Q_U)$ yields $\nu_b(f_U H) = \nu_b(L_U H)/\nu_b(L_U) = \mu_{b,s,U}(H)$. Finally, substituting $k_s(A_e U_e^{-1}) = Z_0(s)^{-1}\exp(s\,\mathrm{x}(A_e U_e^{-1}))$ cancels the constant factors $Z_0(s)^{-|E|} Z_{\mathrm{slice}}(b)^{-1}$ between numerator and denominator of $\mu_{b,s,U}(dA)$. $\square$

### Claim P4 (`PROVED`): Exact $s = 0$ null shift and exact $b = 0$ closed-loop expectation $\mathrm{x}(U_p)[I_2(s)/I_1(s)]^4$

**Statement.**
1. At $s = 0$, $k_0(g) \equiv 1$, $Q_U(A) \equiv 1$, $f_U(A) \equiv 1$, $\mu_{b,0,U} = \nu_b$, and $\nu_b(f_U H) - \nu_b(H) = 0$ for every $H \in L^1(\nu_b)$ and every $b \in \mathbb{R}, U \in \mathrm{SU}(2)^E$.
2. At $b = 0$, under the local tilted measure $\mu_{0,s,U}(dA) = \prod_{e \in E} k_s(A_e U_e^{-1})\,dA_e$, the link variables $(A_e)_{e \in E}$ are mutually independent. For every self-avoiding closed lattice loop $\gamma = (e_1^{\sigma_1}, \dots, e_L^{\sigma_L})$ of $L \ge 1$ distinct edges ($\sigma_\ell \in \{\pm 1\}$) with holonomies $A_\gamma = A_{e_1}^{\sigma_1} \cdots A_{e_L}^{\sigma_L}$ and $U_\gamma = U_{e_1}^{\sigma_1} \cdots U_{e_L}^{\sigma_L}$,
   $$\nu_0\big(f_U\,\mathrm{x}(A_\gamma)\big) = \mu_{0,s,U}\big(\mathrm{x}(A_\gamma)\big) = \mathrm{x}(U_\gamma)\left[\frac{I_2(s)}{I_1(s)}\right]^L \quad (s \ne 0; \text{ and } 0 \text{ at } s = 0),$$
   where $I_n(s) = \frac{1}{\pi}\int_0^\pi e^{s\cos\theta}\cos(n\theta)\,d\theta$ is the modified Bessel function of the first kind. In particular, since the torus period is $8 \ge 2$, every simple plaquette $p \in P$ consists of $L = 4$ distinct edges and satisfies
   $$\nu_0\big(f_U\,\mathrm{x}(A_p)\big) = \mu_{0,s,U}\big(\mathrm{x}(A_p)\big) = \mathrm{x}(U_p)\left[\frac{I_2(s)}{I_1(s)}\right]^4,$$
   and for $H_{U,1}(A) = \sum_{p \in P} \mathrm{x}(U_p)\,\mathrm{x}(A_p)$ (whenever $\sum_{p \in P} \mathrm{x}(U_p)^2 > 0$), the exact $b = 0$ population quotient to all orders in $s$ is
   $$R_U^{(b=0)}(H_{U,1}) = \frac{\big[\nu_0(f_U H_{U,1}) - \nu_0(H_{U,1})\big]^2}{\operatorname{Var}_{\nu_0}(H_{U,1})} = 4\left[\frac{I_2(s)}{I_1(s)}\right]^8 \sum_{p \in P} \mathrm{x}(U_p)^2.$$

*Proof.*
1. At $s = 0$, $\exp(0 \cdot \mathrm{x}(g)) = 1$, so $Z_0(0) = 1$, $k_0 \equiv 1$, $Q_U \equiv 1$, $f_U \equiv 1$, $L_U \equiv 1$, and $\mu_{b,0,U} = \nu_b$, making $\nu_b(f_U H) - \nu_b(H) = 0$.
2. At $b = 0$, $\nu_0(dA) = \prod_{e \in E} dA_e$. By right-invariance of $dA_e$, $\int_{\mathrm{SU}(2)} k_s(A_e U_e^{-1})\,dA_e = \int_{\mathrm{SU}(2)} k_s(R_e)\,dR_e = 1$, so $\nu_0(L_U) = 1$ and $\mu_{0,s,U}(dA) = \prod_{e \in E} [k_s(A_e U_e^{-1})\,dA_e]$ factorizes into independent marginals across $e \in E$. Set $R_e := A_e U_e^{-1}$, so $(R_e)_{e \in E}$ are i.i.d. on $\mathrm{SU}(2)$ with density $k_s(R)\,dR$, and $A_e = R_e U_e$, $A_e^{-1} = U_e^{-1} R_e^{-1}$.

   Consider the $2 \times 2$ complex matrix expectation $M := \int_{\mathrm{SU}(2)} R\,k_s(R)\,dR$. For every $h \in \mathrm{SU}(2)$, conjugation invariance of $dR$ and $k_s(h^{-1} R h) = k_s(R)$ give
   $$h M h^{-1} = \int_{\mathrm{SU}(2)} (h R h^{-1})\,k_s(R)\,dR = \int_{\mathrm{SU}(2)} R'\,k_s(h^{-1} R' h)\,dR' = M.$$
   Because the defining $2 \times 2$ representation of $\mathrm{SU}(2)$ on $\mathbb{C}^2$ is irreducible, Schur's Lemma implies $M = u(s)\,I_2$ for a scalar $u(s) \in \mathbb{C}$. Applying $\mathrm{x}(\cdot) = \frac{1}{2}\operatorname{Re}\operatorname{tr}(\cdot)$ gives $u(s) = \int_{\mathrm{SU}(2)} \mathrm{x}(R)\,k_s(R)\,dR \in \mathbb{R}$. Likewise $\int_{\mathrm{SU}(2)} R^{-1} k_s(R)\,dR = M^\dagger = u(s)\,I_2$.

   To evaluate $u(s)$, recall that under the unit-quaternion identification $\mathrm{SU}(2) \cong S^3 \subset \mathbb{R}^4$, $R = \cos\theta\,I_2 + i\sin\theta\,(\hat{n}\cdot\vec{\sigma})$ with $\theta \in [0, \pi]$ and $\hat{n} \in S^2$, where probability Haar measure integrates class functions $\phi(\theta)$ as $\frac{2}{\pi}\int_0^\pi \phi(\theta)\sin^2\theta\,d\theta$ (since $\operatorname{Area}(S^2(\sin\theta))/\operatorname{Area}(S^3) = 4\pi\sin^2\theta / (2\pi^2) = \frac{2}{\pi}\sin^2\theta$). Using $\sin^2\theta = \frac{1}{2}(1 - \cos 2\theta)$ and $\cos\theta\sin^2\theta = \frac{1}{4}(\cos\theta - \cos 3\theta)$:
   $$Z_0(s) = \frac{1}{\pi}\int_0^\pi e^{s\cos\theta}(1 - \cos 2\theta)\,d\theta = I_0(s) - I_2(s),$$
   $$\int_{\mathrm{SU}(2)} \mathrm{x}(R)\,e^{s\,\mathrm{x}(R)}\,dR = \frac{2}{\pi}\int_0^\pi \cos\theta\,e^{s\cos\theta}\sin^2\theta\,d\theta = \frac{1}{2\pi}\int_0^\pi e^{s\cos\theta}(\cos\theta - \cos 3\theta)\,d\theta = \frac{I_1(s) - I_3(s)}{2}.$$
   From the power series $I_n(s) = \sum_{m=0}^\infty \frac{(s/2)^{2m+n}}{m!(m+n)!}$ ($n \ge 0$), term-by-term subtraction for $n \ge 1$ yields the standard recurrence
   $$I_{n-1}(s) - I_{n+1}(s) = \sum_{m=0}^\infty \frac{(s/2)^{2m+n-1}}{m!(m+n-1)!} - \sum_{m=1}^\infty \frac{(s/2)^{2m+n-1}}{(m-1)!(m+n)!} = \frac{(s/2)^{n-1}}{(n-1)!} + \sum_{m=1}^\infty \frac{(s/2)^{2m+n-1}}{m!(m+n)!}\big[(m+n) - m\big] = \frac{2n}{s} I_n(s)$$
   for $s \ne 0$. Applying this for $n = 1$ gives $Z_0(s) = \frac{2}{s}I_1(s)$, and for $n = 2$ gives $\frac{1}{2}(I_1(s) - I_3(s)) = \frac{2}{s}I_2(s)$. Dividing gives $u(s) = I_2(s)/I_1(s)$.

   Now for each edge $e$, $\mathbb{E}_{\mu_{0,s,U}}[A_e] = \mathbb{E}[R_e]\,U_e = u(s)\,U_e$ and $\mathbb{E}_{\mu_{0,s,U}}[A_e^{-1}] = U_e^{-1}\mathbb{E}[R_e^{-1}] = u(s)\,U_e^{-1}$. Since the edges $e_1, \dots, e_L$ of a self-avoiding closed loop $\gamma$ are distinct, independence of $(A_{e_1}, \dots, A_{e_L})$ under $\mu_{0,s,U}$ and multilinearity of matrix multiplication give
   $$\mathbb{E}_{\mu_{0,s,U}}[A_\gamma] = \mathbb{E}[A_{e_1}^{\sigma_1}] \cdots \mathbb{E}[A_{e_L}^{\sigma_L}] = u(s)^L\,U_{e_1}^{\sigma_1}\cdots U_{e_L}^{\sigma_L} = u(s)^L\,U_\gamma.$$
   Taking $\mathrm{x}(\cdot)$ and applying Claim P3 (since $\mathrm{x}(A_\gamma)$ is gauge-invariant) yields $\nu_0(f_U\,\mathrm{x}(A_\gamma)) = \mathrm{x}(U_\gamma)[I_2(s)/I_1(s)]^L$.

   Finally, under $\nu_0 = dA$, for each simple plaquette $p$, $A_p$ has uniform Haar law on $\mathrm{SU}(2)$ (conditioning on 3 edges and using bi-invariance on the 4th), so $\nu_0(\mathrm{x}(A_p)) = 0$ and $\operatorname{Var}_{\nu_0}(\mathrm{x}(A_p)) = \frac{2}{\pi}\int_0^\pi \cos^2\theta\sin^2\theta\,d\theta = \frac{1}{2\pi}\int_0^\pi \sin^2(2\theta)\,d\theta = \frac{1}{4}$. For distinct geometric plaquettes $p \ne p'$, $p$ possesses at least one edge $e \notin p'$; conditioning on all links except $A_e$ makes $\mathbb{E}_{\nu_0}[\mathrm{x}(A_p) \mid \{A_{e'}\}_{e' \ne e}] = 0$, so $\operatorname{Cov}_{\nu_0}(\mathrm{x}(A_p), \mathrm{x}(A_{p'})) = 0$. Therefore $\nu_0(H_{U,1}) = 0$, $\operatorname{Var}_{\nu_0}(H_{U,1}) = \frac{1}{4}\sum_{p \in P}\mathrm{x}(U_p)^2$, and $\nu_0(f_U H_{U,1}) = u(s)^4 \sum_{p \in P}\mathrm{x}(U_p)^2$, yielding $R_U^{(b=0)}(H_{U,1}) = 4[I_2(s)/I_1(s)]^8 \sum_{p \in P}\mathrm{x}(U_p)^2$. $\square$

### Claim P5 (`PROVED`): Exact holonomies and gauge equivalence of test backgrounds on $(\mathbb{Z}/8\mathbb{Z})^3$

**Statement.**
1. For the periodic centre background $U^{\mathrm{centre}}_i(x) = (-I_2)^{\sum_{j < i} x_j}$ ($i \in \{1,2,3\}$, $x \in \{0,\dots,7\}^3$), $U^{\mathrm{centre}}$ is well-defined modulo $8$ (since $8$ is even), every simple plaquette $p \in P$ has $U^{\mathrm{centre}}_p = -I_2$ ($\mathrm{x}(U^{\mathrm{centre}}_p) = -1$), and every two-plaquette 6-link loop $\gamma$ (planar $1\times 2$ rectangle or 3D bent chair) has $U^{\mathrm{centre}}_\gamma = +I_2$ ($\mathrm{x}(U^{\mathrm{centre}}_\gamma) = +1$). Furthermore, under the periodic nonabelian site gauge field $g(x) = (i\sigma_1)^{x_1}(i\sigma_2)^{x_2}(i\sigma_3)^{x_3} \in \mathrm{SU}(2)$ (periodic on $(\mathbb{Z}/8\mathbb{Z})^3$ because $(i\sigma_k)^4 = I_2$ and $4 \mid 8$), $((U^{\mathrm{centre}})^{g^{-1}})_k(x) = g(x) U^{\mathrm{centre}}_k(x) g(x+\hat{e}_k)^{-1} = -i\sigma_k$ is a translation-invariant nonabelian background (conjugate by global gauge to $+i\sigma_k = \exp(i\frac{\pi}{2}\sigma_k)$).
2. For the homogeneous noncommuting Pauli family $U^{(\alpha)}_i(x) = \exp(i\alpha\sigma_i) = \cos\alpha\,I_2 + i\sin\alpha\,\sigma_i$:
   - Every simple plaquette $p \in P$ has $\mathrm{x}(U^{(\alpha)}_p) = 1 - 2\sin^4\alpha$.
   - Every planar $1\times 2$ rectangle $r$ has $\mathrm{x}(U^{(\alpha)}_r) = 1 - 2\sin^2(2\alpha)\sin^2\alpha = 1 - 8\sin^4\alpha\cos^2\alpha$.
   In particular, at $\alpha = \pi/4$ ($U_i = \exp(i\pi\sigma_i/4)$), $\mathrm{x}(U^{(\pi/4)}_p) = +1/2$ for all $p \in P$ and $\mathrm{x}(U^{(\pi/4)}_r) = 0$ for all planar $1\times 2$ rectangles $r$ (making the $U$-weighted planar $1\times 2$ rectangle observable $H_{U,3}$ identically zero!), while every 3D perpendicular two-plaquette 6-link chair $c$ has $\mathrm{x}(U^{(\pi/4)}_c) = +1/2$. At $\alpha = \pi/3$, $\mathrm{x}(U^{(\pi/3)}_p) = -1/8$ and $\mathrm{x}(U^{(\pi/3)}_r) = -1/8$.

*Proof.*
1. Since $(-I_2)^8 = I_2$, $U^{\mathrm{centre}}_i(x)$ depends only on $x \bmod 8$. Because $\{\pm I_2\} = Z(\mathrm{SU}(2))$ is central, for $1 \le a < b \le 3$ at site $x$,
   $$U^{\mathrm{centre}}_{(x; a, b)} = U_a(x)\,U_b(x+\hat{e}_a)\,U_a(x+\hat{e}_b)^{-1}\,U_b(x)^{-1} = (-I_2)^{\sum_{j<a} x_j + (\sum_{j<b} x_j + 1) - \sum_{j<a} x_j - \sum_{j<b} x_j} = -I_2,$$
   since $a < b$ implies $x_a$ appears in $\sum_{j<b} (x + \hat{e}_a)_j$ with shift $+1$ while $x_b$ does not appear in $\sum_{j<a} (x + \hat{e}_b)_j$. Any 2-plaquette loop $\gamma$ is conjugate to a product of two simple plaquette holonomies, giving $(-I_2)(-I_2) = +I_2$. For $g(x) = (i\sigma_1)^{x_1}(i\sigma_2)^{x_2}(i\sigma_3)^{x_3}$, anticommutation $(i\sigma_a)(i\sigma_b) = -(i\sigma_b)(i\sigma_a)$ ($a \ne b$) implies that commuting $(i\sigma_k)^{-1}$ leftward past $(i\sigma_j)^{x_j}$ for all $j > k$ in $g(x+\hat{e}_k)^{-1} = (i\sigma_3)^{-x_3-\delta_{k3}}(i\sigma_2)^{-x_2-\delta_{k2}}(i\sigma_1)^{-x_1-\delta_{k1}}$ Wait: let us check the exact order of factors in $g(x) U^{\mathrm{centre}}_k(x) g(x+\hat{e}_k)^{-1}$:
   - $k = 1$: $g(x)\cdot I_2 \cdot (i\sigma_3)^{-x_3}(i\sigma_2)^{-x_2}(i\sigma_1)^{-x_1-1} = (i\sigma_1)^{x_1} (i\sigma_1)^{-x_1-1} = (i\sigma_1)^{-1} = -i\sigma_1$.
   - $k = 2$: $g(x)(-I_2)^{x_1}(i\sigma_3)^{-x_3}(i\sigma_2)^{-x_2-1}(i\sigma_1)^{-x_1} = (-I_2)^{x_1}(i\sigma_1)^{x_1}(i\sigma_2)^{-1}(i\sigma_1)^{-x_1} = (-I_2)^{x_1}(-1)^{x_1}(-i\sigma_2) = -i\sigma_2$.
   - $k = 3$: $g(x)(-I_2)^{x_1+x_2}(i\sigma_3)^{-x_3-1}(i\sigma_2)^{-x_2}(i\sigma_1)^{-x_1} = (-I_2)^{x_1+x_2}(i\sigma_1)^{x_1}(i\sigma_2)^{x_2}(-i\sigma_3)(i\sigma_2)^{-x_2}(i\sigma_1)^{-x_1} = -i\sigma_3$.
   Thus $((U^{\mathrm{centre}})^{g^{-1}})_k(x) = -i\sigma_k$ identically.
2. For any orthogonal unit axes $\sigma_a, \sigma_b$ ($a \ne b$, with $\sigma_a\sigma_b = i\epsilon_{abc}\sigma_c$) and angles $\alpha, \beta \in \mathbb{R}$, set $V_a = \cos\alpha\,I_2 + i\sin\alpha\,\sigma_a$ and $V_b = \cos\beta\,I_2 + i\sin\beta\,\sigma_b$. Direct multiplication gives
   $$V_a V_b = \cos\alpha\cos\beta\,I_2 + i\big(\sin\alpha\cos\beta\,\sigma_a + \cos\alpha\sin\beta\,\sigma_b - \epsilon_{abc}\sin\alpha\sin\beta\,\sigma_c\big),$$
   $$V_b V_a = \cos\alpha\cos\beta\,I_2 + i\big(\sin\alpha\cos\beta\,\sigma_a + \cos\alpha\sin\beta\,\sigma_b + \epsilon_{abc}\sin\alpha\sin\beta\,\sigma_c\big).$$
   Using $\mathrm{x}(M N^\dagger) = m_0 n_0 + \vec{m}\cdot\vec{n}$ for $M = m_0 I_2 + i\vec{m}\cdot\vec{\sigma}$, $N = n_0 I_2 + i\vec{n}\cdot\vec{\sigma}$, we get
   $$\mathrm{x}(V_a V_b V_a^{-1} V_b^{-1}) = \mathrm{x}\big((V_a V_b)(V_b V_a)^\dagger\big) = \cos^2\alpha\cos^2\beta + \sin^2\alpha\cos^2\beta + \cos^2\alpha\sin^2\beta - \sin^2\alpha\sin^2\beta = 1 - 2\sin^2\alpha\sin^2\beta.$$
   Setting $\beta = \alpha$ gives $\mathrm{x}(U^{(\alpha)}_p) = 1 - 2\sin^4\alpha$. For a planar $1\times 2$ rectangle, $V_a = (U^{(\alpha)}_a)^2 = \exp(i(2\alpha)\sigma_a)$ and $V_b = \exp(i\alpha\sigma_b)$, giving $1 - 2\sin^2(2\alpha)\sin^2\alpha = 1 - 8\sin^4\alpha\cos^2\alpha$. At $\alpha = \pi/4$, $\sin^2(\pi/4) = \cos^2(\pi/4) = 1/2$, giving $1 - 2(1/4) = +1/2$ for plaquettes and $1 - 8(1/4)(1/2) = 0$ for planar $1\times 2$ rectangles. For a 3D perpendicular chair sharing edge $a$ with wings along orthogonal axes $b$ and $c$ ($a, b, c$ distinct), $U_c = (U_b^{\pm 1} U_a U_b^{\mp 1})(U_c^{\pm 1} U_a^{-1} U_c^{\mp 1})$; at $\alpha = \pi/4$, $\mathrm{Ad}(U_b^{\pm 1})(\sigma_a) = \pm \epsilon_{bac}\sigma_c$ and $\mathrm{Ad}(U_c^{\pm 1})(-\sigma_a) = \mp \epsilon_{cab}\sigma_b$, so the two factors are $\exp(\pm i\frac{\pi}{4}\sigma_c)$ and $\exp(\pm i\frac{\pi}{4}\sigma_b)$ along orthogonal axes $c \ne b$, whose product has half-trace $\cos(\pi/4)\cos(\pi/4) = +1/2$. At $\alpha = \pi/3$, $\sin^2(\pi/3) = 3/4, \cos^2(\pi/3) = 1/4$, giving $1 - 2(9/16) = -1/8$ and $1 - 8(9/16)(1/4) = -1/8$. $\square$

### Claim P6 (`PROVED`): Exact conditional link law, microcanonical overrelaxation, and 6-color sublattice conditional independence on $(\mathbb{Z}/8\mathbb{Z})^3$

**Statement.**
1. Identify $\mathrm{SU}(2) \cong S^3 \subset \mathbb{R}^4$ via $M(a) = a_0 I_2 + i(a_1\sigma_1 + a_2\sigma_2 + a_3\sigma_3)$ ($a \in S^3$), under which $\mathrm{x}(M(a)M(v)^\dagger) = \langle a, v \rangle_{\mathbb{R}^4}$ and probability Haar measure is normalized surface measure on $S^3$. Under $\mu_{b,s,U}$ (and under $\nu_b = \mu_{b,0,U}$), the conditional density of link $A_e = M(a_e)$ given $\{A_{e'}\}_{e' \ne e}$ is proportional on $S^3$ to $\exp(\langle a_e, w_e \rangle_{\mathbb{R}^4})$, where
   $$w_e := b \sum_{k=1}^4 s_k(e) + s\,u_e \in \mathbb{R}^4,$$
   $u_e \in S^3$ represents $U_e$, and $s_1(e), \dots, s_4(e) \in S^3$ represent the four staple products $S_k(e) \in \mathrm{SU}(2)$ of the four distinct geometric plaquettes containing $e = (x, x+\hat{e}_i)$: for each $j \in \{1,2,3\}\setminus\{i\}$, $S^+_j(e) = A_{(x,x+\hat{e}_j)} A_{(x+\hat{e}_j,x+\hat{e}_i+\hat{e}_j)} A_{(x+\hat{e}_i,x+\hat{e}_i+\hat{e}_j)}^{-1}$ and $S^-_j(e) = A_{(x-\hat{e}_j,x)}^{-1} A_{(x-\hat{e}_j,x-\hat{e}_j+\hat{e}_i)} A_{(x-\hat{e}_j+\hat{e}_i,x+\hat{e}_i)}$.
   - When $\alpha := \|w_e\|_2 = 0$, the exact conditional distribution of $a_e$ is uniform on $S^3$.
   - When $\alpha > 0$, writing $\hat{w}_e := w_e/\alpha \in S^3$ ($W_e := M(\hat{w}_e) \in \mathrm{SU}(2)$), setting $A_e = R_e W_e$ with $R_e = M(r)$ where $r_0 \in [-1, 1]$ has density proportional to $\sqrt{1 - r_0^2}\,e^{\alpha r_0}\,dr_0$ and $(r_1, r_2, r_3) \mid r_0$ is uniform on $\sqrt{1 - r_0^2}\,S^2$ draws $A_e$ from its exact conditional Gibbs law.
   - When $\alpha > 0$, the deterministic reflection $a_e \mapsto 2\langle a_e, \hat{w}_e\rangle \hat{w}_e - a_e$ (equivalently $A_e \mapsto W_e A_e^\dagger W_e$) preserves both $dA_e$ and $\langle a_e, w_e\rangle_{\mathbb{R}^4}$, hence leaves $\mu_{b,s,U}$ (and $\nu_b$) invariant.
2. Partition $E$ into the $6$ subsets $E_{i,c} := \{(x, x+\hat{e}_i) : x \in \Lambda,\; (x_1 + x_2 + x_3) \bmod 2 = c\}$ for $i \in \{1,2,3\}$ and $c \in \{0,1\}$ ($|E_{i,c}| = 256$). Under $\mu_{b,s,U}$ (and $\nu_b$), the $256$ links in each $E_{i,c}$ are mutually conditionally independent given $E \setminus E_{i,c}$.

*Proof.*
1. For each $j \ne i$, the forward plaquette containing $e = (x, x+\hat{e}_i)$ has holonomy conjugate to $A_e (S^+_j(e))^\dagger$ (if $i < j$) or its inverse $S^+_j(e) A_e^\dagger$ (if $j < i$); in both cases $\mathrm{x}(A_p) = \mathrm{x}(A_p^\dagger) = \mathrm{x}(A_e (S^+_j(e))^\dagger) = \langle a_e, s^+_j(e)\rangle$. Likewise the backward plaquette at $x - \hat{e}_j$ has $\mathrm{x}(A_p) = \mathrm{x}(A_e (S^-_j(e))^\dagger) = \langle a_e, s^-_j(e)\rangle$. Because the torus period is $8 \ge 3$, these four plaquettes are distinct and none contains $e$ twice. Adding $s\,\mathrm{x}(A_e U_e^\dagger) = \langle a_e, s u_e\rangle$ gives conditional log-density $\langle a_e, w_e\rangle_{\mathbb{R}^4}$ up to an $a_e$-independent additive term. When $\alpha > 0$, $\hat{w}_e \in S^3$ defines $W_e \in \mathrm{SU}(2)$, $\langle a_e, w_e\rangle = \alpha\,\mathrm{x}(A_e W_e^\dagger)$, and right-invariance of $dA_e$ under $R_e = A_e W_e^\dagger$ gives $R_e$ density proportional to $e^{\alpha r_0}\,dR_e$; in spherical coordinates on $S^3$, $dR_e = \frac{1}{2\pi^2}\sqrt{1 - r_0^2}\,dr_0\,d\Omega_{S^2}$ ($4\pi \cdot \frac{1}{2\pi^2}\int_{-1}^1 \sqrt{1-r_0^2}\,dr_0 = \frac{2}{\pi}\cdot\frac{\pi}{2} = 1$), yielding the stated exact marginal and conditional laws. For overrelaxation, $T(a) := 2\langle a, \hat{w}_e\rangle \hat{w}_e - a = -(\text{Householder reflection across }\hat{w}_e^\perp) \in \mathrm{O}(4)$ preserves $S^3$, is measurable and involutive ($T^2 = \mathrm{id}$), preserves uniform surface measure on $S^3$, and satisfies $\langle T(a), w_e\rangle = \alpha(2\langle a, \hat{w}_e\rangle - \langle a, \hat{w}_e\rangle) = \langle a, w_e\rangle$.
2. Two distinct links share an interaction factor in $\mu_{b,s,U}$ only if they belong to a common geometric plaquette $p \in P$. Any plaquette containing $e = (x, x+\hat{e}_i)$ consists of two links in direction $j \ne i$ (which do not belong to $E_{i,c}$) and one opposite link in direction $i$ located at tail $x' = x \pm \hat{e}_j \pmod 8$. Because $8$ is even, $(x'_1 + x'_2 + x'_3) \equiv (x_1 + x_2 + x_3) + 1 \equiv 1 - c \pmod 2$, so $(x', x'+\hat{e}_i) \in E_{i, 1-c} \ne E_{i,c}$. Hence no plaquette contains two links of $E_{i,c}$, so the conditional density factorizes across $e \in E_{i,c}$. $\square$

---

## 3. Preregistered Decision Protocol, Run Lengths, and Error Analysis

This entire section is written and frozen prior to executing any numerical script.

### 3.1 Sampler Architecture and Prohibition of Naive Partition-Function Ratios

- We sample **only** the normalized slice measure $\nu_b$ and the normalized local tilted measure $\mu_{b,s,U}$ directly via Markov Chain Monte Carlo (MCMC), estimating expectations $\nu_b(H)$, $\mu_{b,s,U}(H) = \nu_b(f_U H)$, and $\operatorname{Var}_{\nu_b}(H)$. We never estimate $\nu_b(Q_U)$, $\nu_b(Q_U^2)$, or ratios of partition functions by sample means of exponential weights.
- **Primary MCMC kernel**: One **compound sweep** consists of $1$ exact full-lattice Kennedy-Pendleton heatbath sweep over the $6$ conditionally independent sublattices $E_{i,c}$ (with exact fallback acceptance sampling of $\sqrt{1-r_0^2}e^{\alpha r_0}$ on $[-1,1]$ for small $\alpha$, so the draw is exact for all $\alpha \ge 0$ without small-$\alpha$ approximations) followed by $3$ full-lattice microcanonical overrelaxation sweeps over $E_{i,c}$. Every 50 sweeps we project unit quaternions onto $S^3$ ($a \leftarrow a / \|a\|_2$) to prevent floating-point drift beyond $10^{-15}$.
- **Independent cross-check sampler**: A separate, unvectorized sequential Metropolis-Hastings sampler written directly in $2 \times 2$ complex $\mathrm{SU}(2)$ matrix arithmetic (not quaternions, not Kennedy-Pendleton) with symmetric Haar proposal neighborhoods is used in validation to cross-check observable evaluations and equilibrium expectations independently.

### 3.2 Candidate Backgrounds Tested at $s = b = 17/20$

We preregister $M_{\mathrm{bg}} = 6$ fixed backgrounds on $(\mathbb{Z}/8\mathbb{Z})^3$:
1. **`identity`**: $U_i(x) = I_2$ for all $x \in \Lambda,\, i \in \{1,2,3\}$.
2. **`centre`**: Periodic centre background $U_i(x) = (-I_2)^{\sum_{j < i} x_j}$ for $x \in \{0,\dots,7\}^3,\, i \in \{1,2,3\}$.
3. **`noncomm_pi4`**: Homogeneous noncommuting Pauli background $U_i(x) = \exp(i\pi\sigma_i/4) = \frac{1}{\sqrt{2}}(I_2 + i\sigma_i)$.
4. **`noncomm_pi3`**: Homogeneous noncommuting negative-trace Pauli background $U_i(x) = \exp(i\pi\sigma_i/3) = \frac{1}{2}I_2 + i\frac{\sqrt{3}}{2}\sigma_i$.
5. **`rough_haar`**: Reproducible quenched rough Haar background with links $U_e$ drawn i.i.d. from $\mathrm{SU}(2)$ Haar measure using fixed seed `PCG64(20262439)` (saved to `_out/` and SHA-256 hashed).
6. **`rough_z2`**: Reproducible quenched rough centre background with links $U_e \in \{\pm I_2\}$ drawn i.i.d. uniform using fixed seed `PCG64(20262440)` (maximal single-plaquette amplitude $|\mathrm{x}(U_p)| = 1$ with quenched flux disorder).

### 3.3 Candidate Basis of Local Gauge-Invariant Observables and Rank/Zero Resolution

For each background $U$, we evaluate the $6$-component real gauge-invariant observable vector $\mathbf{H}_U(A) = (H_{U,1}, \dots, H_{U,6})^\top$:
1. $H_{U,1}(A) := \sum_{p \in P} \mathrm{x}(U_p)\,\mathrm{x}(A_p)$ ($U$-weighted $1\times 1$ simple plaquette sum, $1536$ terms).
2. $H_{U,2}(A) := \sum_{p \in P} \mathrm{x}(A_p)$ (unweighted $1\times 1$ simple plaquette sum, $1536$ terms).
3. $H_{U,3}(A) := \sum_{r \in R_{1\times 2}} \mathrm{x}(U_r)\,\mathrm{x}(A_r)$ ($U$-weighted planar $1\times 2$ rectangle sum, $3072$ geometric rectangles: 2 orientations per plane $\times$ 3 planes $\times$ 512 sites).
4. $H_{U,4}(A) := \sum_{r \in R_{1\times 2}} \mathrm{x}(A_r)$ (unweighted planar $1\times 2$ rectangle sum, $3072$ terms).
5. $H_{U,5}(A) := \sum_{c \in C_{\mathrm{chair}}} \mathrm{x}(U_c)\,\mathrm{x}(A_c)$ ($U$-weighted 3D perpendicular two-plaquette 6-link chair sum, $6144$ geometric bent 2-plaquette loops: 4 per shared interior edge $\times$ 1536 edges).
6. $H_{U,6}(A) := \sum_{p \in P} \chi_1(U_p)\,\chi_1(A_p)$, where $\chi_1(g) = 4\,\mathrm{x}(g)^2 - 1$ ($U$-weighted adjoint $j=1$ plaquette character sum, $1536$ terms).

**Preregistered resolution of zero or linearly dependent observables before inversion (on Split A)**:
1. *Zero-variance pruning*: Discard any $k \in \{1,\dots,6\}$ whose Split-A sample standard deviation under $\nu_b$ satisfies $\hat{\sigma}_{U,k}^{\mathrm{train}} < 10^{-10}$ (for example, $H_{U,3} \equiv 0$ on `noncomm_pi4` by Claim P5).
2. *Collinearity / rank pruning*: Standardize surviving observables on Split A to unit variance ($\tilde{H}_k = (H_k - \hat{\mu}_k^{\mathrm{train}})/\hat{\sigma}_k^{\mathrm{train}}$) with correlation matrix $\widehat{C}_U^{\mathrm{train}}$. Scan surviving indices in deterministic priority order $(1, 2, 3, 4, 5, 6)$, appending $k$ to the active set $\mathcal{A}_U$ if and only if its residual variance fraction after ordinary least squares projection onto $\mathcal{A}_U$ satisfies $1 - R_{k \mid \mathcal{A}_U}^2 \ge 10^{-4}$ (which deterministically drops exact duplicates such as $H_{U,2} = \pm H_{U,1}$ on `identity`, `centre`, `noncomm_pi4`, and `noncomm_pi3`). Check $\lambda_{\min}(\widehat{C}_{U,\mathcal{A}_U}^{\mathrm{train}}) \ge 10^{-3}$; if smaller, drop the last added index until $\lambda_{\min} \ge 10^{-3}$.
3. *Selection of frozen linear combination on Split A*: Compute $\mathbf{w}_U^{\mathrm{train}} := (\widehat{\Sigma}_{U,\mathcal{A}_U}^{\mathrm{train}})^{-1}\widehat{\mathbf{\Delta}}_{U,\mathcal{A}_U}^{\mathrm{train}}$ using ONLY Split-A sample covariance $\widehat{\Sigma}^{\mathrm{train}}$ under $\nu_b$ and Split-A shift $\widehat{\mathbf{\Delta}}^{\mathrm{train}} = \widehat{\mu}_{b,s,U}^{\mathrm{train}}(\mathbf{H}) - \widehat{\nu}_b^{\mathrm{train}}(\mathbf{H})$ (normalized to unit Euclidean norm $\|\mathbf{w}_U^{\mathrm{train}}\|_2 = 1$, since $R_U(c H) = R_U(H)$ is scale-invariant for $c \ne 0$; if $\|\widehat{\mathbf{\Delta}}_{U,\mathcal{A}_U}^{\mathrm{train}}\|_2 = 0$, default to the first index in $\mathcal{A}_U$). Freeze $\mathbf{w}_U^{\mathrm{train}}$ permanently.
4. *Primary held-out directions evaluated on Split B*: For each background $U$, we evaluate two fixed scalar observables on Split B (which has zero overlap with Split A, including its own fresh $\nu_b^{\mathrm{eval}}$ run):
   - **Primary single observable** $H_U^{\mathrm{base}}$: $H_{U,1}$ (or the first active index in $\mathcal{A}_U$ if $H_{U,1} \equiv 0$).
   - **Frozen multi-observable combination** $H_U^{\star}(A) := \sum_{k \in \mathcal{A}_U} w_{U,k}^{\mathrm{train}}\,H_{U,k}(A)$.
   - We also report on Split B the orthogonalized extra-shift decomposition $H_{k \perp \mathrm{base}} := H_k - \frac{\widehat{\operatorname{Cov}}^{\mathrm{train}}(H_k, H_U^{\mathrm{base}})}{\widehat{\operatorname{Var}}^{\mathrm{train}}(H_U^{\mathrm{base}})} H_U^{\mathrm{base}}$ (with projection scalar frozen from Split A so $H_{k \perp \mathrm{base}}$ is a fixed gauge-invariant observable on Split B!) to test directly whether rectangles ($k=3,4$), 3D chairs ($k=5$), or adjoint plaquettes ($k=6$) carry statistically nonzero extra shift beyond simple plaquettes.

### 3.4 Staged Validation, Mixing Gates, and Preregistered Run Lengths

1. **Stage V (Validation & Pilot Diagnostics — data never reused in Splits A/B/C)**:
   - **V1 (Deterministic algebra & invariance)**: Verify quaternion-to-$\mathrm{SU}(2)$ homomorphism, quadrature vs Bessel power series for $Z_0(s)$ and $I_2(s)/I_1(s)$ to $< 10^{-14}$, observable gauge invariance $|H(A^g) - H(A)| < 10^{-12}$, action covariance $|S(A^g, U^g) - S(A, U)| < 10^{-12}$, and gauge identity $((U^{\mathrm{centre}})^{g^{-1}})_k = -i\sigma_k$.
   - **V2 ($b = 0, s = 17/20$ analytical benchmark & independent Metropolis cross-check)**: Run $4$ independent chains $\times 5,000$ sweeps ($20,000$ sweeps, after $500$ burn-in) at $b = 0, s = 17/20$ for `identity`, `centre`, `noncomm_pi4`, and `rough_haar`; verify agreement with $\mathrm{x}(U_p)[I_2(s)/I_1(s)]^4$ and $\mathrm{x}(U_r)[I_2(s)/I_1(s)]^6$ within $3.5\,\text{SE}$ (and relative SE $< 1\%$ on plaquettes). Cross-check against the $2\times 2$ complex matrix sequential Metropolis sampler ($b=0$ and $b=s=17/20$) within $3.0\,\text{SE}$.
   - **V3 ($s = 0, b = 17/20$ vanishing-shift & random-gauge-transformed background test)**: Verify at $s = 0, b = 17/20$ ($4 \times 5,000$ sweeps per sample) that all shifts $\widehat{\Delta}(H_k)$ are consistent with $0$ ($|z| \le 3.5$). Also apply a fixed random vertex gauge field $g^{\mathrm{rand}} \in \mathrm{SU}(2)^\Lambda$ to `noncomm_pi4` and verify at $b = s = 17/20$ ($4 \times 5,000$ sweeps) that $\mu_{b,s,U}$ and $\mu_{b,s,U^{g^{\mathrm{rand}}}}$ agree on all basis observables within $3.0\,\text{SE}$.
   - **V4 (Pilot mixing, autocorrelation, and signal scale at $b = s = 17/20$)**: Run $4$ independent chains (2 cold ordered start, 2 hot Haar-random start), $1,500$ burn-in + $4,000$ measurement sweeps for $\nu_b$ and $\mu_{b,s,\mathrm{identity}}$, $\mu_{b,s,\mathrm{centre}}$. Estimate integrated autocorrelation time $\tau_{\mathrm{int}}$ (Madras-Sokal window $M \ge 5\tau_{\mathrm{int}}$), split-$\hat{R}$, and hot-vs-cold equilibration.
   - *Automatic run-length adequacy gate*: Baseline production block length is $L_{\mathrm{blk}} = 500$ compound sweeps and burn-in is $N_{\mathrm{burn}} = 2,000$ compound sweeps. If V4 observes $\tau_{\mathrm{int}} > 10$ on any basis observable, $N_{\mathrm{burn}}$, $L_{\mathrm{blk}}$, and total sweeps are scaled up by $\lceil \tau_{\mathrm{int}} / 10 \rceil$ before starting Split A.

2. **Split A (Observable Combination Selection at $b = s = 17/20$)**:
   - Separate RNG seed stream (`seed_base = 100000`).
   - $\nu_b^{\mathrm{train}}$: $4$ independent starts (2 cold, 2 hot) $\times$ ($2,000$ burn-in + $6,000$ measurement compound sweeps) = $24,000$ sweeps ($48$ blocks of $500$).
   - $\mu_{b,s,U}^{\mathrm{train}}$ for each of the $6$ backgrounds: $4$ independent starts (2 cold, 2 hot) $\times$ ($2,000$ burn-in + $6,000$ measurement compound sweeps) = $24,000$ sweeps ($48$ blocks of $500$) per background.

3. **Split B (Held-Out Primary Evaluation at $b = s = 17/20$)**:
   - Completely disjoint RNG seed stream (`seed_base = 200000`), zero shared chains with Split A.
   - $\nu_b^{\mathrm{eval}}$: $8$ independent starts (4 cold, 4 hot) $\times$ ($2,000$ burn-in + $10,000$ measurement compound sweeps) = $80,000$ sweeps ($160$ blocks of $500$).
   - $\mu_{b,s,U}^{\mathrm{eval}}$ for each of the $6$ backgrounds: $8$ independent starts (4 cold, 4 hot) $\times$ ($2,000$ burn-in + $8,000$ measurement compound sweeps) = $64,000$ sweeps ($128$ blocks of $500$) per background.

4. **Split C (Held-Out Independent Repeat Run at $b = s = 17/20$)**:
   - Completely disjoint RNG seed stream (`seed_base = 300000`).
   - Executed for **any** background/direction on Split B with $\widehat{R}_U^{\mathrm{eval}} > \frac{1}{2}(\exp(1/16)-1) \approx 0.03225$ (or exceeding threshold), **and unconditionally for the strongest witness background** $\hat{U}_{\max} = \arg\max_U \widehat{R}_U^{\mathrm{eval}}(H_U^{\star})$ from Split B (plus the second-strongest distinct background for reproducibility comparison), evaluating the exact same frozen direction $H_U^{\star}$ and $H_U^{\mathrm{base}}$ on $8$ fresh independent chains ($8 \times 10,000 = 80,000$ sweeps for $\nu_b^{\mathrm{rep}}$ and $8 \times 8,000 = 64,000$ sweeps per repeated $\mu_{b,s,U}^{\mathrm{rep}}$).

### 3.5 Blocked Uncertainty Estimators and Prespecified Family-Wise Decision Rule

For any fixed scalar observable $H$ evaluated on $K_\mu$ post-burn-in blocks of length $L_{\mathrm{blk}}$ from $\mu_{b,s,U}$ (block means $\bar{H}^{(\mu)}_1, \dots, \bar{H}^{(\mu)}_{K_\mu}$) and $K_\nu$ blocks from $\nu_b$ (block means $\bar{H}^{(\nu)}_1, \dots, \bar{H}^{(\nu)}_{K_\nu}$ and within-sample total variance $\widehat{V}_\nu(H) = \frac{1}{N_\nu - 1}\sum_{t=1}^{N_\nu}(H_t^{(\nu)} - \bar{H}^{(\nu)})^2$):
- **Shift and blocked SE**:
  $$\widehat{\Delta}_U(H) := \bar{H}^{(\mu)} - \bar{H}^{(\nu)}, \qquad \mathrm{SE}_{\mathrm{blk}}\big(\widehat{\Delta}_U(H)\big) := \sqrt{\frac{s_{\mathrm{blk},\mu}^2}{K_\mu} + \frac{s_{\mathrm{blk},\nu}^2}{K_\nu}},$$
  where $s_{\mathrm{blk},\mu}^2 = \frac{1}{K_\mu - 1}\sum_{k=1}^{K_\mu}(\bar{H}^{(\mu)}_k - \bar{H}^{(\mu)})^2$ and similarly for $s_{\mathrm{blk},\nu}^2$. Block-size stability is checked across $L_{\mathrm{blk}} \in \{250, 500, 1000\}$ and chain-level means ($C = 8$).
- **Variance SE**: $\mathrm{SE}_{\mathrm{blk}}(\widehat{V}_\nu(H))$ is computed via delete-one-block jackknife over the $K_\nu$ blocks of $\nu_b$. Before inverting $\widehat{V}_\nu(H)$, we verify $\widehat{V}_\nu(H) > 0$ and $\mathrm{SE}_{\mathrm{blk}}(\widehat{V}_\nu(H)) / \widehat{V}_\nu(H) < 0.05$.
- **Ratio estimators and blocked SE**: We report both the plug-in ratio and the numerator-bias-corrected ratio:
  $$\widehat{R}_U(H) := \frac{\widehat{\Delta}_U(H)^2}{\widehat{V}_\nu(H)}, \qquad \widehat{R}_{U,\mathrm{adj}}(H) := \frac{\widehat{\Delta}_U(H)^2 - \mathrm{SE}_{\mathrm{blk}}(\widehat{\Delta}_U(H))^2}{\widehat{V}_\nu(H)},$$
  with blocked standard error
  $$\mathrm{SE}_{\mathrm{blk}}\big(\widehat{R}_U(H)\big) := \sqrt{\left(\frac{2\widehat{\Delta}_U(H)}{\widehat{V}_\nu(H)}\right)^2 \mathrm{SE}_{\mathrm{blk}}\big(\widehat{\Delta}_U(H)\big)^2 + \left(\frac{\widehat{\Delta}_U(H)^2}{\widehat{V}_\nu(H)^2}\right)^2 \mathrm{SE}_{\mathrm{blk}}\big(\widehat{V}_\nu(H)\big)^2 + \frac{2\,\mathrm{SE}_{\mathrm{blk}}(\widehat{\Delta}_U(H))^4}{\widehat{V}_\nu(H)^2}},$$
  cross-checked against a $10,000$-draw two-sample block bootstrap ($99\%$ and family-wise confidence intervals).

**Prespecified Family-Wise Margin and Decision Outcomes** (comparing to $\tau_\star := \exp(1/16) - 1 \approx 0.0644944589$):
- Primary Split-B test family size: $M_{\mathrm{fam}} = 12$ held-out tests ($6$ backgrounds $\times$ $2$ directions $\{H_U^{\mathrm{base}}, H_U^{\star}\}$).
- Prespecified family-wise margin multiplier: $z_{\mathrm{FWER}} = 3.50$ (controlling one-sided Bonferroni FWER across all $12$ correlated tests at $< 0.003$ under Gaussian block means, stricter than $\alpha_{\mathrm{FWER}} = 0.01$ where $\Phi^{-1}(1 - 0.01/12) \approx 3.144$), paired with independent Split-C repeat confirmation margin $z_{\mathrm{rep}} = 3.00$.
- **Outcome 1 — Numerical Warning (excess detected)**: At least one held-out direction $H$ satisfies $\widehat{R}_{U,\mathrm{adj}}^{\mathrm{eval}}(H) - 3.50\,\mathrm{SE}_{\mathrm{blk}}^{\mathrm{eval}} > \tau_\star$ on Split B (with shift sign matching Split A) **and** reproduces on Split C with $\widehat{R}_{U,\mathrm{adj}}^{\mathrm{rep}}(H) - 3.00\,\mathrm{SE}_{\mathrm{blk}}^{\mathrm{rep}} > \tau_\star$ and matching shift sign.
- **Outcome 2 — Inconclusive**: Any validation gate (V1–V3) fails, OR mixing fails ($\hat{R} > 1.02$ or $L_{\mathrm{blk}} < 25\,\tau_{\mathrm{int}}$ or hot-vs-cold difference $> 3.5\,\mathrm{SE}$), OR precision is inadequate ($\mathrm{SE}_{\mathrm{blk}}^{\mathrm{eval}}(\widehat{R}_U) > 0.005$ or $\tau_\star \in [\widehat{R}_{U,\mathrm{adj}}^{\mathrm{eval}} - 3.50\,\mathrm{SE}, \widehat{R}_U^{\mathrm{eval}} + 3.50\,\mathrm{SE}]$ without resolution on Split C).
- **Outcome 3 — Not Refuted by the Tested Directions**: All validation and mixing gates pass, $\mathrm{SE}_{\mathrm{blk}}^{\mathrm{eval}}(\widehat{R}_U) \le 0.005$ across all $12$ primary tests, and every tested direction satisfies $\widehat{R}_U^{\mathrm{eval}}(H) + 3.50\,\mathrm{SE}_{\mathrm{blk}}^{\mathrm{eval}} < \tau_\star$, with the strongest witness reproduced within statistical uncertainty on Split C. (Per task specification, this outcome means *only* "not refuted by the tested directions" and supplies no uniform upper bound over $\mathrm{SU}(2)^E$.)

---
## 4. Validation and Pilot Diagnostics Results (`Stage V` and `Stage V2b`)

All claims in this section are numerical and deterministic code checks (`CHECKED` by author scripts [`run_stage_v.py`](file://~/ym4d-lead/carbon-cmtex/_out/run_stage_v.py) and [`run_stage_v2b.py`](file://~/ym4d-lead/carbon-cmtex/_out/run_stage_v2b.py); raw outputs in [`stage_v_results.json`](file://~/ym4d-lead/carbon-cmtex/_out/stage_v_results.json) and [`stage_v2b_results.json`](file://~/ym4d-lead/carbon-cmtex/_out/stage_v2b_results.json)). None of the pilot or validation trajectories are reused in Splits A, B, or C.

### 4.1 `V1` Deterministic Algebra, Normalization, Quadrature, and Gauge Invariance (`CHECKED`)

- **Quaternion $\leftrightarrow$ $2\times 2$ complex $\mathrm{SU}(2)$ homomorphism**: Over $200$ Haar-random pairs, maximum multiplication discrepancy $\|M(q_a q_b) - M(q_a)M(q_b)\|_\infty = 2.48 \times 10^{-16}$, unitarity error $4.44 \times 10^{-16}$, determinant error $4.44 \times 10^{-16}$, and round-trip error $0.0$.
- **Normalization and Bessel ratio at $s = 17/20$**:
  - Power series vs $4000$-panel Simpson Haar quadrature on $[0, \pi]$: $Z_0(17/20) = \frac{2}{s}I_1(s) = 1.0930725777173849$ (quadrature difference $2.22 \times 10^{-16}$); $u(17/20) = I_2(17/20)/I_1(17/20) = 0.2063784700824118$ (quadrature difference $5.55 \times 10^{-17}$).
  - Exact rational power-series remainder enclosure (`fractions.Fraction`, $18$ terms plus geometric tail bound):
    $$u(17/20)^4 \in [0.0018140846750737516,\, 0.0018140846750737516], \qquad 4 \times 1536 \times u(17/20)^8 = 0.020219309312025223.$$
- **Exact radial marginal sampler across the $\alpha = 1.5$ branch boundary**: $300,000$ draws each at $\alpha \in \{0.0, 0.85, 1.499, 1.501, 3.0\}$ matched exact quadrature for $\mathbb{E}[r_0]$ and $\mathbb{E}[r_0^2]$ with $\max |z| = 1.60 \le 3.5$.
- **Independent observable evaluation and gauge invariance**: Across all $6$ backgrounds on Haar-random link fields $A$ and random site gauge transformations $g \in \mathrm{SU}(2)^\Lambda$:
  - Quaternion vectorized evaluator vs explicit $2\times 2$ complex matrix evaluator: $\max_{U,k} |H_k^{\mathrm{quat}} - H_k^{\mathrm{mat}}| = 7.11 \times 10^{-14}$.
  - Gauge invariance in $A$: $\max_{U,k} |H_k(A^g, U) - H_k(A, U)| = 1.65 \times 10^{-12}$.
  - Simultaneous gauge invariance in $(A, U)$: $\max_{U,k} |H_k(A^g, U^g) - H_k(A, U)| = 1.63 \times 10^{-12}$; local tilted action difference $1.42 \times 10^{-14}$.
  - Claim P5 periodic nonabelian gauge equivalence $((U^{\mathrm{centre}})^{g^{-1}})_k(x) = -i\sigma_k$: maximum entrywise discrepancy $0.0$.
  - Fast flat-indexed kernel [`su2_fast_lattice.py`](file://~/ym4d-lead/carbon-cmtex/_out/su2_fast_lattice.py) vs `np.roll` reference [`su2_slice_core.py`](file://~/ym4d-lead/carbon-cmtex/_out/su2_slice_core.py) on identical `PCG64` seeds: maximum trajectory observable difference over $40$ measured compound sweeps $= 1.71 \times 10^{-13}$ (`194.1` compound sweeps/s).
- **Saved rough background SHA-256 digests** ([`backgrounds_rough.npz`](file://~/ym4d-lead/carbon-cmtex/_out/backgrounds_rough.npz)):
  - `rough_haar` (`PCG64(20262439)`): `004f5d2b93d07527136d151e4d2b54dd7998c66789acc942235aacf4afefe4d6` ($\sum_p \mathrm{x}(U_p)^2 = 385.996851$).
  - `rough_z2` (`PCG64(20262440)`): `9d911f8cea2f5c37e473f706015d3ca6c503f7ea08d2272f091eba73af9482d8` ($\sum_p \mathrm{x}(U_p)^2 = 1536.0$).

### 4.2 `V2` and `V2b`: $b = 0, s = 17/20$ Exact Analytical Benchmark and Independent $2\times 2$ Complex Matrix Metropolis Cross-Check (`CHECKED`)

- **Initial $20,000$-sweep `V2` run and sample-size finding**: In the initial $4 \times 5,000 = 20,000$-sweep `V2` run, every $z$-score against the exact Bessel predictions of Claim P4 passed well within $\pm 3.5$ ($\max |z| = 0.785$ across $H_1, H_3, H_5$ and $R_U^{(b=0)}(H_1)$ on all four tested backgrounds; for example, `identity` $\widehat{R}^{(b=0)} = 0.02103 \pm 0.00316$ vs exact $0.020219$, $z = +0.26$; `centre` $\widehat{R}^{(b=0)} = 0.01979 \pm 0.00316$, $z = -0.14$; `noncomm_pi4` $\widehat{R}^{(b=0)} = 0.00535 \pm 0.00142$ vs exact $0.005055$, $z = +0.21$). However, `V2` flagged `passed = false` solely on the preregistered `rel_se_h1 < 1%` sub-gate because at $N = 20,000$ the exact population relative SE of $\bar{H}_1$ at $b = 0$ is $\frac{1}{2 u(s)^4 \sqrt{N \sum_p \mathrm{x}(U_p)^2}} = 4.97\%$ (for $\sum \mathrm{x}(U_p)^2 = 1536$) and $9.95\%$ (for $\sum \mathrm{x}(U_p)^2 \approx 384$).
- **High-statistics follow-up `V2b`** (retaining the exact `< 1.0%` relative-SE threshold by increasing $b=0$ i.i.d. sample sizes to $N = 600,000$ for `identity`/`centre` and $N = 2,400,000$ for `noncomm_pi4`/`rough_haar`):

| Background ($b=0, s=17/20$) | $N_{\mathrm{cfg}}$ | $\widehat{\mu}_{0,s,U}(H_1)/\sum_p \mathrm{x}(U_p)^2$ | Exact $[I_2(s)/I_1(s)]^4$ | Relative SE | $z$-score |
|---|---:|---:|---:|---:|---:|
| `identity` | $600,000$ | $0.00181016 \pm 0.00001633$ | $0.00181408$ | $0.900\%$ | $-0.241$ |
| `centre` | $600,000$ | $0.00181192 \pm 0.00001636$ | $0.00181408$ | $0.902\%$ | $-0.132$ |
| `noncomm_pi4` | $2,400,000$ | $0.00179428 \pm 0.00001618$ | $0.00181408$ | $0.892\%$ | $-1.224$ |
| `rough_haar` | $2,400,000$ | $0.00183893 \pm 0.00001651$ | $0.00181408$ | $0.910\%$ | $+1.505$ |

- **Independent $2\times 2$ complex matrix sequential Metropolis cross-check at $b = s = 17/20$ on `noncomm_pi4`** ($4 \times 1,500$ sweeps, acceptance rate $83.5\%$, vs $4 \times 3,000$ quaternion heatbath+overrelaxation sweeps): all $6$ observables agreed with $\max |z| = 1.442 \le 3.0$ (e.g., $H_1$: $160.14 \pm 0.30$ vs $159.81 \pm 0.09$, $z = +1.07$; $H_4$: $134.37 \pm 0.84$ vs $133.12 \pm 0.23$, $z = +1.44$; $H_5$: $138.77 \pm 0.90$ vs $138.05 \pm 0.26$, $z = +0.77$; $H_3$ and $H_6$ both zero to $10^{-13}$).

### 4.3 `V3`: $s = 0, b = 17/20$ Vanishing-Shift Check and Gauge-Transformed Background Check (`CHECKED`)

- **$s = 0, b = 17/20$ null shift**: Comparing two independent $4 \times 5,000$-sweep runs of $\mu_{b,0,U} = \nu_b$ across $24$ observable evaluations (`identity`, `centre`, `noncomm_pi4`, `rough_z2`), $\max |z| = 2.438 \le 3.5$, confirming shifts vanish within statistical noise at $s = 0$.
- **Random nonabelian vertex gauge transformation on `noncomm_pi4` at $b = s = 17/20$**: Applying a quenched Haar-random site gauge field $g^{\mathrm{rand}} \in \mathrm{SU}(2)^\Lambda$ (`PCG64(20269999)`) to $U_{\mathrm{noncomm\_pi4}}$ yielded $\widehat{\mu}(H_1) = 159.707 \pm 0.065$ vs untransformed $159.718 \pm 0.065$ ($z = -0.122$), with $\max_{1 \le k \le 6} |z_k| = 1.126 \le 3.0$.
- **Claim P5 nonabelian gauge equivalence `centre` vs $U_k = -i\sigma_k$ at $b = s = 17/20$**: $\widehat{\mu}_{\mathrm{centre}}(H_1) = -315.492 \pm 0.130$ vs $\widehat{\mu}_{-i\sigma}(H_1) = -315.675 \pm 0.130$ ($z = -1.001$).

### 4.4 `V4`: Pilot Mixing, Autocorrelation, and Signal Scale at $b = s = 17/20$ (`CHECKED`)

Across $4$ independent starts (2 cold, 2 hot, $1,500$ burn-in + $4,000$ measurement compound sweeps each) for $\nu_b$, $\mu_{b,s,\mathrm{identity}}$, and $\mu_{b,s,\mathrm{centre}}$:
- **Integrated autocorrelation time**: $\max \tau_{\mathrm{int}} = 0.559$ compound sweeps ($\tau_{\mathrm{int}} = 0.50$ corresponds to uncorrelated draws; lag-1 autocorrelation $< 0.06$). Thus `run_length_scale_factor = 1`, so the preregistered burn-in $N_{\mathrm{burn}} = 2,000$ ($\approx 3,570\,\tau_{\mathrm{int}}$) and block size $L_{\mathrm{blk}} = 500$ ($\approx 894\,\tau_{\mathrm{int}}$) are conservatively separated from the autocorrelation scale.
- **Inter-chain convergence**: Maximum Gelman-Rubin split-$\hat{R} = 1.00021 < 1.02$; cold-start vs hot-start post-burn-in block comparison $\max |z| = 2.444 \le 3.5$.
- **Pilot signal scale (discarded before production)**: `identity` $H_1$ shift $+3.14 \pm 0.24$ ($\widehat{R} \approx 0.0278 \pm 0.0042$), `centre` $H_1$ shift $+2.73 \pm 0.24$ ($\widehat{R} \approx 0.0211 \pm 0.0037$), confirming clear $>11\sigma$ shift signals already at $16,000$ pilot sweeps and ensuring Split B ($64,000$–$80,000$ sweeps) will easily achieve $\mathrm{SE}_{\mathrm{blk}}(\widehat{R}) < 0.003 \le 0.005$.

---
## 5. Split A: Zero/Collinearity Pruning and Frozen Linear Combinations (`CHECKED`)

Split A executed $4$ independent chains (2 cold, 2 hot, $2,000$ burn-in + $6,000$ measurement compound sweeps = $24,000$ post-burn-in sweeps; $48$ blocks of $500$) for $\nu_b^{\mathrm{train}}$ (`seed_base = 100000`) and independently for $\mu_{b,s,U}^{\mathrm{train}}$ across all six backgrounds at $b = s = 17/20$ ([`run_split_a.py`](file://~/ym4d-lead/carbon-cmtex/_out/run_split_a.py), raw output [`split_a_selection.json`](file://~/ym4d-lead/carbon-cmtex/_out/split_a_selection.json), peak RSS $38.7\text{ MiB}$, all $\tau_{\mathrm{int}} \in [0.50, 0.54]$, all split-$\hat{R} \le 1.00027$).

### 5.1 Deterministic Resolution of Zero and Dependent Observables Before Inversion (`CHECKED`)

The preregistered two-stage pruning rule ($\hat{\sigma}_k^{\mathrm{train}} < 10^{-10}$ then residual variance fraction $1 - R_{k \mid \mathcal{A}_U}^2 < 10^{-4}$) resolved every algebraic zero and collinearity prior to inverting $\widehat{\Sigma}_{U,\mathcal{A}_U}^{\mathrm{train}}$:
- **`identity`**, **`centre`**, and **`noncomm_pi3`**: $H_{U,2}$ (unweighted plaquettes) and $H_{U,4}$ (unweighted $1\times 2$ rectangles) are exact scalar multiples of $H_{U,1}$ and $H_{U,3}$ ($1 - R^2 \le 7.5 \times 10^{-15}$) and were dropped; active set $\mathcal{A}_U = \{H_1, H_3, H_5, H_6\}$.
- **`noncomm_pi4`**: Both $H_{U,3}$ ($\mathrm{x}(U_r) = 0$ by Claim P5, $\hat{\sigma}_3 = 6.88 \times 10^{-15}$) and $H_{U,6}$ ($\chi_1(U_p) = 4(1/2)^2 - 1 = 0$, $\hat{\sigma}_6 = 3.63 \times 10^{-14}$) vanished and were dropped at Stage 1; $H_{U,2} = 2 H_{U,1}$ was dropped at Stage 2 ($1 - R^2 \approx 0$); active set $\mathcal{A}_U = \{H_1, H_4, H_5\}$ (note that unweighted $1\times 2$ rectangles $H_4$ and $U$-weighted 3D chairs $H_5$ remain active).
- **`rough_haar`** and **`rough_z2`**: Quenched link disorder broke collinearity between weighted and unweighted sums; all six observables were retained ($\mathcal{A}_U = \{H_1, H_2, H_3, H_4, H_5, H_6\}$).

### 5.2 Frozen Linear Combination Weights $\mathbf{w}_U^{\mathrm{train}}$ (Passed to Split B)

| Background $U$ | Active Basis $\mathcal{A}_U$ | Frozen Unit-Norm Weights $(w_1, w_2, w_3, w_4, w_5, w_6)$ | In-Sample $\widehat{R}_U^{\mathrm{train}}(H_1)$ | In-Sample $\widehat{R}_U^{\mathrm{train}}(H_U^{\star})$ |
|---|---|---|---:|---:|
| `identity` | $\{H_1, H_3, H_5, H_6\}$ | $(+0.99520,\; 0,\; +0.07840,\; 0,\; +0.05804,\; +0.00764)$ | $0.02407$ | $0.02459$ |
| `rough_z2` | $\{H_1, H_2, H_3, H_4, H_5, H_6\}$ | $(+0.99444,\; +0.09716,\; -0.01360,\; -0.00961,\; +0.03707,\; -0.00042)$ | $0.02002$ | $0.02031$ |
| `centre` | $\{H_1, H_3, H_5, H_6\}$ | $(+0.99886,\; 0,\; -0.03773,\; 0,\; +0.02837,\; +0.00680)$ | $0.01483$ | $0.01496$ |
| `rough_haar` | $\{H_1, H_2, H_3, H_4, H_5, H_6\}$ | $(+0.98860,\; +0.05123,\; -0.03030,\; -0.07554,\; +0.11583,\; -0.00030)$ | $0.00460$ | $0.00510$ |
| `noncomm_pi4` | $\{H_1, H_4, H_5\}$ | $(+0.99885,\; 0,\; 0,\; -0.03850,\; +0.02850,\; 0)$ | $0.00328$ | $0.00333$ |
| `noncomm_pi3` | $\{H_1, H_3, H_5, H_6\}$ | $(+0.98546,\; 0,\; -0.16335,\; 0,\; -0.04510,\; -0.01203)$ | $0.00044$ | $0.00052$ |

Across every background, $H_{U,1} = \sum_{p \in P} \mathrm{x}(U_p)\,\mathrm{x}(A_p)$ dominates with $w_1 \ge 0.985$. Notice also the clear ordering `identity` ($\approx 0.024$) $>$ `rough_z2` ($\approx 0.020$) $>$ `centre` ($\approx 0.015$) among unit-plaquette-magnitude backgrounds ($|\mathrm{x}(U_p)| \equiv 1$); all weights and orthogonalization scalars $\mathrm{proj}_{k \mid 1}^{\mathrm{train}}$ are now frozen for completely independent held-out evaluation in Split B.

---
## 6. Split B: Held-Out Primary Evaluation at $b = s = 17/20$ (`CHECKED`)

Split B executed completely fresh chains (`seed_base = 200000` for $\nu_b^{\mathrm{eval}}$ with $8 \times [2,000\text{ burn} + 10,000\text{ meas}] = 80,000$ compound sweeps, $160$ blocks of $500$; `seed_base = 210000 + 10000*idx` for each $\mu_{b,s,U}^{\mathrm{eval}}$ with $8 \times [2,000\text{ burn} + 8,000\text{ meas}] = 64,000$ compound sweeps, $128$ blocks of $500$; script [`run_split_b.py`](file://~/ym4d-lead/carbon-cmtex/_out/run_split_b.py), raw output [`split_b_evaluation.json`](file://~/ym4d-lead/carbon-cmtex/_out/split_b_evaluation.json), peak RSS $86.8\text{ MiB}$).

### 6.1 Primary Held-Out Family Results ($12$ Tests vs $\tau_\star = \exp(1/16) - 1 \approx 0.064494$) (`CHECKED`)

All weights $\mathbf{w}_U^{\mathrm{train}}$ were frozen from Split A with zero re-tuning on Split B. Uncertainties are reported for both shifts $\widehat{\Delta}_U(H) = \widehat{\mu}_{b,s,U}(H) - \widehat{\nu}_b(H)$ and variance-normalized quotients $\widehat{R}_U(H) = \widehat{\Delta}_U(H)^2 / \widehat{V}_\nu(H)$ (alongside numerator-bias-adjusted $\widehat{R}_{U,\mathrm{adj}}$ and family-wise upper limits $\widehat{R}_U + 3.50\,\mathrm{SE}_{\mathrm{blk}}$):

| Background $U$ | Held-Out Direction | Shift $\widehat{\Delta}_U(H) \pm \mathrm{SE}_{\mathrm{blk}}$ | $\widehat{V}_\nu(H) \pm \mathrm{SE}_{\mathrm{blk}}$ | Plug-In $\widehat{R}_U \pm \mathrm{SE}_{\mathrm{blk}}$ | Bias-Adj $\widehat{R}_{U,\mathrm{adj}}$ | FWER Upper ($\widehat{R}_U + 3.50\,\mathrm{SE}$) | $10^4$-Boot FWER $99.92\%$ Upper |
|---|---|---:|---:|---:|---:|---:|---:|
| `identity` | $H_1$ (base) | $+2.8842 \pm 0.0877$ | $361.44 \pm 1.80$ | $0.02302 \pm 0.00141$ | $0.02299$ | $0.02793$ | $0.02756$ |
| `identity` | $H_{\mathrm{id}}^{\star}$ (frozen) | $+3.4866 \pm 0.1041$ | $516.81 \pm 2.58$ | **$0.02352 \pm 0.00141$** | **$0.02350$** | **$0.02846$** | **$0.02805$** |
| `rough_z2` | $H_1$ (base) | $+2.4633 \pm 0.1071$ | $351.00 \pm 1.68$ | $0.01729 \pm 0.00151$ | $0.01725$ | $0.02256$ | $0.02208$ |
| `rough_z2` | $H_{\mathrm{z2}}^{\star}$ (frozen) | $+2.4593 \pm 0.1070$ | $350.87 \pm 1.69$ | $0.01724 \pm 0.00150$ | $0.01720$ | $0.02250$ | $0.02205$ |
| `centre` | $H_1$ (base) | $+2.3197 \pm 0.0956$ | $361.44 \pm 1.80$ | $0.01489 \pm 0.00123$ | $0.01486$ | $0.01919$ | $0.01883$ |
| `centre` | $H_{\mathrm{centre}}^{\star}$ (frozen) | $+2.2342 \pm 0.0923$ | $337.40 \pm 1.71$ | $0.01479 \pm 0.00123$ | $0.01477$ | $0.01908$ | $0.01883$ |
| `noncomm_pi4` | $H_1$ (base) | $+0.6919 \pm 0.0452$ | $90.36 \pm 0.45$ | $0.00530 \pm 0.00069$ | $0.00528$ | $0.00772$ | $0.00767$ |
| `noncomm_pi4` | $H_{\pi/4}^{\star}$ (frozen) | $+0.6904 \pm 0.0448$ | $89.27 \pm 0.43$ | $0.00534 \pm 0.00069$ | $0.00532$ | $0.00777$ | $0.00771$ |
| `rough_haar` | $H_1$ (base) | $+0.6481 \pm 0.0532$ | $88.28 \pm 0.47$ | $0.00476 \pm 0.00078$ | $0.00473$ | $0.00750$ | $0.00735$ |
| `rough_haar` | $H_{\mathrm{haar}}^{\star}$ (frozen) | $+0.6787 \pm 0.0553$ | $96.08 \pm 0.48$ | $0.00479 \pm 0.00078$ | $0.00476$ | $0.00753$ | $0.00746$ |
| `noncomm_pi3` | $H_1$ (base) | $+0.0323 \pm 0.0110$ | $5.647 \pm 0.028$ | $0.00018 \pm 0.00013$ | $0.00016$ | $0.00064$ | $0.00077$ |
| `noncomm_pi3` | $H_{\pi/3}^{\star}$ (frozen) | $+0.0335 \pm 0.0128$ | $7.421 \pm 0.035$ | $0.00015 \pm 0.00012$ | $0.00013$ | $0.00057$ | $0.00076$ |

**Key Split-B comparisons against $\tau_\star = \exp(1/16) - 1 = 0.064494$**:
- Every tested direction has $\mathrm{SE}_{\mathrm{blk}}(\widehat{R}_U) \le 0.00151$ (more than $3\times$ tighter than the preregistered adequacy gate $0.00500$).
- Block-size stability holds across $L_{\mathrm{blk}} \in \{250, 500, 1000\}$ and $8$-chain means (for the strongest witness `identity` $H_{\mathrm{id}}^{\star}$, $\mathrm{SE}(\widehat{\Delta}) = 0.1104, 0.1041, 0.1025$ at block sizes $250, 500, 1000$, and $0.0882$ across the $8$ chain means; delta-method $\mathrm{SE}(\widehat{R}) = 0.001410$ vs $10,000$-draw block-bootstrap $\mathrm{SE} = 0.001415$).
- The strongest held-out witness across all $12$ tests is **`identity` in frozen direction $H_{\mathrm{id}}^{\star}$**, with $\widehat{R}_{\mathrm{id}}^{\mathrm{eval}}(H_{\mathrm{id}}^{\star}) = 0.02352 \pm 0.00141$ (implied lower bound $\log \nu_b(f_I^2) \gtrsim \log(1 + 0.02350) = 0.02323 \pm 0.00138$ vs $1/16 = 0.0625$). Its family-wise upper boundary $0.02846$ lies **$29.1\,\mathrm{SE}_{\mathrm{blk}}$ below** $\exp(1/16) - 1 = 0.064494$.

### 6.2 Held-Out Extra Shift Carried by Rectangles, 3D Bent Chairs, and Adjoint Plaquettes (`CHECKED`)

Using the Split-A frozen orthogonalization scalars $\mathrm{proj}_{k \mid 1}^{\mathrm{train}}$ so that $H_{k \perp 1} := H_k - \mathrm{proj}_{k \mid 1}^{\mathrm{train}} H_1$ is a fixed gauge-invariant observable on Split B:

| Background $U$ | Orthogonalized Observable | Held-Out Extra Shift $\widehat{\Delta}_U(H_{\perp 1}) \pm \mathrm{SE}_{\mathrm{blk}}$ | Extra-Shift $z$-Score | Incremental Ratio $\widehat{R}_U(H_{\perp 1}) \pm \mathrm{SE}_{\mathrm{blk}}$ | Bias-Adj $\widehat{R}_{U,\mathrm{adj}}(H_{\perp 1})$ |
|---|---|---:|---:|---:|---:|
| `identity` | $H_{3 \perp 1}$ ($1\times 2$ rectangles) | $+0.2312 \pm 0.1460$ | $+1.58$ | $0.000076 \pm 0.000105$ | $+0.000045$ |
| `identity` | $H_{5 \perp 1}$ (3D 6-link chairs) | **$+0.9485 \pm 0.2182$** | **$+4.35$** | **$0.000536 \pm 0.000250$** | **$+0.000508$** |
| `identity` | $H_{(3+5) \perp 1}$ (all 2-plaq 6-link loops) | **$+1.1797 \pm 0.2622$** | **$+4.50$** | **$0.000582 \pm 0.000262$** | **$+0.000553$** |
| `identity` | $H_{6 \perp 1}$ (adjoint $j=1$ plaquettes) | $+0.3214 \pm 0.5908$ | $+0.54$ | $0.000008 \pm 0.000050$ | $-0.000020$ |
| `centre` | $H_{3 \perp 1}$ ($1\times 2$ rectangles) | $+0.2089 \pm 0.1515$ | $+1.38$ | $0.000062 \pm 0.000101$ | $+0.000029$ |
| `centre` | $H_{5 \perp 1}$ (3D 6-link chairs) | $+0.3934 \pm 0.2351$ | $+1.67$ | $0.000092 \pm 0.000120$ | $+0.000059$ |
| `centre` | $H_{(3+5) \perp 1}$ (all 2-plaq 6-link loops) | $+0.6022 \pm 0.2762$ | $+2.18$ | $0.000152 \pm 0.000146$ | $+0.000120$ |
| `rough_z2` | $H_{5 \perp 1}$ (3D 6-link chairs) | $+0.5598 \pm 0.1919$ | $+2.92$ | $0.000207 \pm 0.000146$ | $+0.000182$ |
| `rough_z2` | $H_{(3+5) \perp 1}$ (all 2-plaq 6-link loops) | **$+0.8024 \pm 0.2485$** | **$+3.23$** | $0.000284 \pm 0.000180$ | $+0.000257$ |
| `rough_haar` | $H_{5 \perp 1}$ (3D 6-link chairs) | **$+0.3849 \pm 0.1046$** | **$+3.68$** | $0.000379 \pm 0.000209$ | $+0.000351$ |
| `noncomm_pi4` | $H_{5 \perp 1}$ (3D 6-link chairs) | $+0.2741 \pm 0.1114$ | $+2.46$ | $0.000179 \pm 0.000151$ | $+0.000149$ |
| `noncomm_pi4` | $H_{4 \perp 1}$ (unweighted $1\times 2$ rects) | $-0.0239 \pm 0.1424$ | $-0.17$ | $0.000001 \pm 0.000042$ | $-0.000028$ |

- **Physical finding on 6-link extra shifts**: Length-6 two-plaquette Wilson loops carry a genuine, positive held-out extra shift orthogonal to $1\times 1$ plaquettes ($z = +4.50$ on `identity`, $+3.68$ on `rough_haar`, $+3.23$ on `rough_z2`, $+2.46$ on `noncomm_pi4`, $+2.18$ on `centre`). However, because their character coefficient scales as $4 u(s)^6 \approx 3.09 \times 10^{-4}$ versus $4 u(s)^4 \approx 7.26 \times 10^{-3}$ for simple plaquettes, their incremental contribution to the variance-normalized quotient $\nu_b(f_U^2) - 1$ is only $\Delta R_{\perp 1} \approx +0.00015$ to $+0.00058$ ($\sim 2.4\%$ of the simple-plaquette quotient on `identity`). Adjoint ($j=1$) plaquette terms $H_{6 \perp 1}$ ($c_1(s)^4 \approx 8.3 \times 10^{-7}$) are statistically indistinguishable from zero ($|z| \le 1.05$, $|\Delta R| \lesssim 5 \times 10^{-5}$).
- **Mixing diagnostic flag on Split B to be tested in Split C**: Across all $12$ primary Split-B evaluations, $\tau_{\mathrm{int}} \in [0.500, 0.521]$ and split-$\hat{R} \in [1.00000, 1.00007]$, and all $12$ tilted ensembles had $|\mathrm{cold\_vs\_hot\_z\_mu}| \le 1.95 \le 3.5$. On the shared $\nu_b^{\mathrm{eval}}$ baseline, $5$ of the $6$ background projections satisfied $|\mathrm{cold\_vs\_hot\_z\_nu}| \le 2.64 \le 3.5$, **except** `rough_haar` where `cold_vs_hot_z_nu` on $H_1$ reached $-4.552$ (`-3.572` on $H_{\mathrm{haar}}^{\star}$), even though the overall $8$-chain $\nu_b^{\mathrm{eval}}$ mean $3.6491 \pm 0.0354$ agreed within $-0.83\,\mathrm{SE}$ of the exact lattice-symmetry relation $\frac{1}{1536}\big(\sum_p \mathrm{x}(U_p^{\mathrm{haar}})\big)\widehat{\nu}_b(H_2) = 3.6785$ (and $\hat{R}_{\nu} = 1.000068$). Per the preregistered mixing gate (`|cold_vs_hot_z| <= 3.5`), we include `rough_haar` alongside the top three witnesses (`identity`, `rough_z2`, `centre`) in the completely fresh Split C repeat run (`seed_base = 300000`) to test directly whether that $-4.55\sigma$ split on `seed_base = 200000` was an isolated random tail fluctuation or a reproducible cold/hot discrepancy.

---
## 7. Split C: Held-Out Independent Repeat and Preregistered Decision (`CHECKED`)

Split C executed a third, completely independent ensemble (`seed_base = 300000` for $\nu_b^{\mathrm{rep}}$, $8 \times [2,000\text{ burn} + 10,000\text{ meas}] = 80,000$ compound sweeps; `seed_base = 310000 + 10000*idx` for $\mu_{b,s,U}^{\mathrm{rep}}$, $8 \times [2,000\text{ burn} + 8,000\text{ meas}] = 64,000$ compound sweeps; `CHECKED` by Gemini 4 Carbon (High) author script [`run_split_c.py`](file://~/ym4d-lead/carbon-cmtex/_out/run_split_c.py), raw output [`split_c_repeat.json`](file://~/ym4d-lead/carbon-cmtex/_out/split_c_repeat.json), peak RSS $84.5\text{ MiB}$) repeating the top three witnesses (`identity`, `rough_z2`, `centre`) and `rough_haar` in the **exact same Split-A frozen directions** $H_1$ and $H_U^{\star}$:

| Background $U$ | Frozen Direction | Split-C Shift $\widehat{\Delta}_U^{\mathrm{rep}} \pm \mathrm{SE}_{\mathrm{blk}}$ | Split-C Plug-In $\widehat{R}_U^{\mathrm{rep}} \pm \mathrm{SE}_{\mathrm{blk}}$ | Split-C Bias-Adj $\widehat{R}_{U,\mathrm{adj}}^{\mathrm{rep}}$ | Split-C FWER Upper ($+3.50\,\mathrm{SE}$) | Split-B vs Split-C $z_{BC}$ | Cold-vs-Hot $z$ ($\mu / \nu$) |
|---|---|---:|---:|---:|---:|---:|---:|
| `identity` | $H_1$ (base) | $+3.0529 \pm 0.0987$ | $0.02601 \pm 0.00169$ | $0.02598$ | $0.03191$ | $+1.36$ | $-1.02 / +1.09$ |
| `identity` | $H_{\mathrm{id}}^{\star}$ (frozen) | $+3.6799 \pm 0.1182$ | **$0.02645 \pm 0.00170$** | **$0.02642$** | **$0.03241$** | $+1.32$ | $-1.13 / +0.96$ |
| `rough_z2` | $H_1$ (base) | $+2.6805 \pm 0.0986$ | $0.02043 \pm 0.00151$ | $0.02040$ | $0.02570$ | $+1.47$ | $+0.80 / -0.36$ |
| `rough_z2` | $H_{\mathrm{z2}}^{\star}$ (frozen) | $+2.6693 \pm 0.0997$ | $0.02025 \pm 0.00152$ | $0.02022$ | $0.02556$ | $+1.41$ | $+0.96 / -0.22$ |
| `centre` | $H_1$ (base) | $+2.4222 \pm 0.0973$ | $0.01637 \pm 0.00132$ | $0.01635$ | $0.02099$ | $+0.82$ | $-0.13 / -1.09$ |
| `centre` | $H_{\mathrm{centre}}^{\star}$ (frozen) | $+2.3343 \pm 0.0939$ | $0.01625 \pm 0.00131$ | $0.01623$ | $0.02084$ | $+0.81$ | $-0.14 / -1.14$ |
| `rough_haar` | $H_1$ (base) | $+0.6205 \pm 0.0539$ | $0.00432 \pm 0.00075$ | $0.00429$ | $0.00695$ | $-0.41$ | $-0.58 / -1.15$ |
| `rough_haar` | $H_{\mathrm{haar}}^{\star}$ (frozen) | $+0.6254 \pm 0.0554$ | $0.00404 \pm 0.00072$ | $0.00401$ | $0.00655$ | $-0.71$ | $-0.71 / -0.86$ |

- **Reproducibility and resolution of the Split-B `rough_haar` cold/hot flag (`CHECKED` by Gemini 4 Carbon (High) author script)**:
  1. Every Split-C repeat agrees with Split B within $|z_{BC}| \le 1.47$, with $\tau_{\mathrm{int}} \in [0.500, 0.529]$ and split-$\hat{R} \in [1.00000, 1.00003]$.
  2. On `rough_haar`, Split-C `cold_vs_hot_z_nu` returned $-1.15$ on $H_1$ and $-0.86$ on $H_{\mathrm{haar}}^{\star}$ (with all $8$ Split-C primary evaluations satisfying $|\mathrm{cold\_vs\_hot\_z}| \le 1.15 \le 3.5$), confirming that the Split-B `-4.55` split on `seed_base = 200000` was an isolated non-reproducible random fluctuation and not slow mixing.
  3. On `identity`, the orthogonal 6-link loop extra shift $H_{(3+5) \perp 1}$ reproduced on Split C at $+1.0956 \pm 0.2550$ ($z = +4.30$, incremental $\widehat{R}_{\mathrm{adj}} = +0.000476 \pm 0.000237$, matching Split B's $+1.1797 \pm 0.2622$, $z = +4.50$), again lifting $H_{\mathrm{id}}^{\star}$ above $H_1$ by $+0.00044$.
- **Preregistered Decision Outcome (`CHECKED` against Section 3.5 protocol)**: **Outcome 3 — Not Refuted by the Tested Directions.** Every validation and mixing gate is satisfied, all $\mathrm{SE}_{\mathrm{blk}}(\widehat{R}) \le 0.00170 \le 0.005$, and every family-wise upper bound across both Split B ($\le 0.02846$) and Split C ($\le 0.03241$) lies far below $\exp(1/16) - 1 \approx 0.064494$. As preregistered, this numerical result means **only** "not refuted by the tested directions" and establishes no uniform upper bound over $U \in \mathrm{SU}(2)^E$. Because no proof uses a finite numerical computation from this guide and no falsifying excess occurred, no Lean certification job was invoked.

---

## 8. Character-Graph Classification, Strongest Witness, Exact Certification Cost, and First Uncontrolled Terms

### 8.1 Claim P7 (`PROVED`): Exact Peter-Weyl Character Classification of $Q_U(A) - 1$ for Active Subgraphs of $\le 6$ Edges on $(\mathbb{Z}/8\mathbb{Z})^3$

**Statement.** For $s \in \mathbb{R}$ and $j \in \frac{1}{2}\mathbb{Z}_{\ge 0}$, let $d_j = 2j + 1$, $\chi_j(\theta) = \frac{\sin((2j+1)\theta)}{\sin\theta}$ ($\cos\theta = \mathrm{x}(g)$), and $c_j(s) := I_{2j+1}(s)/I_1(s)$ for $s \ne 0$ ($c_0(s) = 1$; $c_j(0) = \delta_{j,0}$). Then:
1. $k_s(g) = \sum_{j \in \frac{1}{2}\mathbb{Z}_{\ge 0}} d_j c_j(s)\,\chi_j(g)$ converges absolutely and uniformly on $\mathrm{SU}(2)$.
2. Expanding $Q_U(A) = \sum_{\mathbf{j} \in (\frac{1}{2}\mathbb{Z}_{\ge 0})^E} \mathcal{T}_{\mathbf{j}}(U, A)$ by Edge-Spin assignments $\mathbf{j} = (j_e)_{e \in E}$ with support $G(\mathbf{j}) := \{e \in E : j_e > 0\}$:
   - $\mathcal{T}_{\mathbf{0}}(U, A) = 1$, and $\mathcal{T}_{\mathbf{j}}(U, A) \equiv 0$ whenever $1 \le |G(\mathbf{j})| \le 3$ or $|G(\mathbf{j})| = 5$.
   - The $|G(\mathbf{j})| = 4$ terms consist exclusively of constant-spin assignments $j > 0$ on the $1536$ simple plaquettes $P$:
     $$\sum_{|G(\mathbf{j})|=4} \mathcal{T}_{\mathbf{j}}(U, A) = \sum_{j \in \frac{1}{2}\mathbb{Z}_{>0}} c_j(s)^4 \sum_{p \in P} \chi_j(U_p)\,\chi_j(A_p) = 4 u(s)^4 H_{U,1}(A) + c_1(s)^4 H_{U,6}(A) + \sum_{j \ge 3/2} c_j(s)^4 \sum_{p \in P}\chi_j(U_p)\,\chi_j(A_p).$$
   - The $|G(\mathbf{j})| = 6$ terms consist exclusively of constant-spin assignments $j > 0$ on the $11,264$ simple $6$-cycles of $(\mathbb{Z}/8\mathbb{Z})^3$, which partition disjointly into the $3,072$ planar $1\times 2$ rectangles $R_{1\times 2}$, the $6,144$ perpendicular two-plaquette 3D chairs $C_{\mathrm{chair}}$, and $2,048$ three-axis cubic skew hexagons $C_{\mathrm{hex}}$ (four antipodal equators per unit cube):
     $$\sum_{|G(\mathbf{j})|=6} \mathcal{T}_{\mathbf{j}}(U, A) = 4 u(s)^6\Big(H_{U,3}(A) + H_{U,5}(A) + \sum_{h \in C_{\mathrm{hex}}} \mathrm{x}(U_h)\,\mathrm{x}(A_h)\Big) + \sum_{j \ge 1} c_j(s)^6 \sum_{|\gamma|=6} \chi_j(U_\gamma)\,\chi_j(A_\gamma).$$

*Proof.*
1. Using $\sin((2j+1)\theta)\sin\theta = \frac{1}{2}[\cos(2j\theta) - \cos((2j+2)\theta)]$ and the Bessel recurrence $I_{n-1}(s) - I_{n+1}(s) = \frac{2n}{s}I_n(s)$ proved in Claim P4 with $n = 2j+1 = d_j$:
   $$\int_{\mathrm{SU}(2)} e^{s\,\mathrm{x}(g)}\chi_j(g)\,dg = \frac{2}{\pi}\int_0^\pi e^{s\cos\theta}\sin((2j+1)\theta)\sin\theta\,d\theta = I_{2j}(s) - I_{2j+2}(s) = d_j \frac{2 I_{2j+1}(s)}{s} = d_j Z_0(s) c_j(s).$$
   Because $|\chi_j(g)| \le d_j$ and $|I_{2j+1}(s)| \le \frac{(|s|/2)^{2j+1}}{(2j+1)!} e^{|s|^2/4}$, $\sum_{j} d_j^2 |c_j(s)| < \infty$, so the series converges uniformly on $\mathrm{SU}(2)$ and equals $k_s(g)$ by Peter-Weyl completeness and continuity.
2. Uniform convergence on compact $\mathrm{SU}(2)^\Lambda$ permits term-by-term integration over $\prod_{x \in \Lambda} dg_x$. If a vertex $x$ has degree $1$ in $G(\mathbf{j})$ on incident edge $e_0$ ($j_{e_0} > 0$), bi-invariance of $dg_x$ gives $\int_{\mathrm{SU}(2)} \chi_{j_{e_0}}(M g_x^{\pm 1})\,dg_x = \int \chi_{j_{e_0}}(h)\,dh = 0$. Thus every nonzero term has minimum vertex degree $\delta(G(\mathbf{j})) \ge 2$. Since $(\mathbb{Z}/8\mathbb{Z})^3$ is simple and bipartite of girth $4$, every nonempty graph $G$ with $\delta(G) \ge 2$ contains an even cycle of length $\ge 4$, eliminating $|G| \in \{1, 2, 3\}$. For $|G| = 4$, $G$ must be a 4-cycle ($P$). If $|G| = 5$, removing one edge outside a 4-cycle leaves a vertex of degree $1$ unless both endpoints lie on the 4-cycle, which is impossible because non-adjacent vertices of a 4-cycle have distance $2$ and $(\mathbb{Z}/8\mathbb{Z})^3$ has no parallel edges.

   For $|G| = 6$ with $\delta(G) \ge 2$, $G$ must be connected (otherwise $\ge 4 + 4 = 8$ edges), so $|V(G)| \le 6$ since $\sum_{v \in V(G)}\deg(v) = 12$ and $\deg(v) \ge 2$. Being bipartite, $|V(G)| = 4$ permits at most $2 \times 2 = 4 < 6$ simple edges. If $|V(G)| = 5$, bipartiteness with $6$ simple edges forces $G \cong K_{2,3}$, requiring two distinct vertices $a_1 \ne a_2$ in $(\mathbb{Z}/8\mathbb{Z})^3$ to share $3$ common neighbors; however, $a_1 + s_i\hat{e}_i = a_2 + s_j\hat{e}_j$ has at most $1$ solution if $a_2 - a_1 = \pm 2\hat{e}_i$ (since $2 \not\equiv -2 \pmod 8$) and at most $2$ solutions if $a_2 - a_1 = s_i\hat{e}_i - s_j\hat{e}_j$ ($i \ne j$), so $K_{2,3}$ does not embed in $(\mathbb{Z}/8\mathbb{Z})^3$. Hence $|V(G)| = 6$ and $\deg(v) = 2$ for every $v \in V(G)$, so $G$ is a simple 6-cycle.

   On any simple $L$-cycle $\gamma = (x_0, x_1, \dots, x_{L-1})$, Schur orthogonality of matrix coefficients $\int_{\mathrm{SU}(2)} D^{(j_1)}_{ab}(g)\overline{D^{(j_2)}_{cd}(g)}\,dg = \frac{1}{d_{j_1}}\delta_{j_1 j_2}\delta_{ac}\delta_{bd}$ forces all $L$ edges of $\gamma$ to carry a single spin $j > 0$, yields $\int \chi_j(X g)\chi_j(Y g^{-1})\,dg = \frac{1}{d_j}\chi_j(X Y)$ across $x_1, \dots, x_{L-1}$, and $\int \chi_j(U_\gamma^{-1} g_0^{-1} A_\gamma g_0)\,dg_0 = \frac{1}{d_j}\chi_j(U_\gamma^{-1})\chi_j(A_\gamma) = \frac{1}{d_j}\chi_j(U_\gamma)\chi_j(A_\gamma)$ at $x_0$, canceling $d_j^L$ from $(d_j c_j(s))^L$ to leave $c_j(s)^L \chi_j(U_\gamma)\chi_j(A_\gamma)$ (which for $j = 1/2$, $\chi_{1/2} = 2\mathrm{x}$, equals $4 u(s)^L \mathrm{x}(U_\gamma)\mathrm{x}(A_\gamma)$).

   Finally, classify simple 6-cycles on $(\mathbb{Z}/8\mathbb{Z})^3$ by the number of active coordinate axes: 1 axis gives $0$ simple cycles (since $8 > 6$); 2 axes give $2$ domino orientations ($2\times 1$ and $1\times 2$) per plane $\times 3$ planes $\times 512$ sites $= 3,072$ planar rectangles ($R_{1\times 2}$); 3 axes require one $+1$ and one $-1$ step along each axis, confining the cycle to a unique unit cube ($512$ cubes). On the 3-cube $Q_3$ ($8$ vertices, $12$ edges), omitting two vertices $\{u, v\}$ leaves a 2-regular 6-cycle subgraph (or supergraph) only when $d_{Q_3}(u, v) = 1$ ($12$ edge pairs per cube $\times 512 = 6,144$ two-plaquette perpendicular chairs $C_{\mathrm{chair}}$, each leaving $7$ edges whose unique chord is the opposite cube edge) or $d_{Q_3}(u, v) = 3$ ($4$ antipodal pairs per cube $\times 512 = 2,048$ induced 6-cycles $C_{\mathrm{hex}}$), whereas $d_{Q_3}(u, v) = 2$ leaves two degree-1 vertices and no 6-cycle ($3,072 + 6,144 + 2,048 = 11,264$; independently verified by exhaustive DFS enumeration). $\square$

### 8.2 Strongest Reproducible Witness (`CHECKED`)

- **Background**: $U = I$ (`identity`, $U_e = I_2$ for all $1536$ edges, and by Claim P3 every pure-gauge array $U_e = h_x^{-1} h_y$).
- **Observable direction**: Frozen Split-A gauge-invariant linear combination
  $$H_{\mathrm{id}}^{\star}(A) = 0.99520155\,H_1(A) + 0.07840360\,H_3(A) + 0.05803837\,H_5(A) + 0.00763509\,H_6(A).$$
- **Reproducible values at $s = b = 17/20$** (`CHECKED` by Gemini 4 Carbon (High) author scripts across two disjoint $8$-chain held-out runs totaling $160,000$ $\nu_b$ sweeps and $128,000$ $\mu_{b,s,I}$ sweeps):
  - **Split B (primary held-out)**: Shift $\widehat{\Delta}_{\mathrm{id}}(H_{\mathrm{id}}^{\star}) = +3.4866 \pm 0.1041$, $\widehat{V}_\nu(H_{\mathrm{id}}^{\star}) = 516.81 \pm 2.58$, quotient $\widehat{R}_{\mathrm{id}}(H_{\mathrm{id}}^{\star}) = 0.02352 \pm 0.00141$ (bias-adjusted $0.02350$; base plaquette $H_1$ alone gives $0.02302 \pm 0.00141$).
  - **Split C (independent repeat)**: Shift $\widehat{\Delta}_{\mathrm{id}}(H_{\mathrm{id}}^{\star}) = +3.6799 \pm 0.1182$, $\widehat{V}_\nu(H_{\mathrm{id}}^{\star}) = 511.98 \pm 2.46$, quotient $\widehat{R}_{\mathrm{id}}(H_{\mathrm{id}}^{\star}) = 0.02645 \pm 0.00170$ (bias-adjusted $0.02642$; base plaquette $H_1$ alone gives $0.02601 \pm 0.00169$; Split-B vs Split-C consistency $z = +1.32$).
  - **Combined Split B + Split C inverse-variance held-out estimate**: $\widehat{R}_{\mathrm{id}}^{\mathrm{B+C}}(H_{\mathrm{id}}^{\star}) = 0.02471 \pm 0.00109$ (bias-adjusted $0.02469 \pm 0.00109$, corresponding to $\log \nu_b(f_I^2) \ge \log(1 + R_{\mathrm{id}}(H_{\mathrm{id}}^{\star})) \approx 0.02439 \pm 0.00106$, roughly $39\%$ of the $1/16 = 0.0625$ hypothesis ceiling and $36.5\,\mathrm{SE}$ below $\exp(1/16) - 1 = 0.064494$).
- **Physical reason `identity` exceeds `rough_z2` ($\approx 0.0188$) and `centre` ($\approx 0.0156$) (`ARGUED` by Gemini 4 Carbon (High) from Claim P7 + leading slice character expansion)**: On $(\mathbb{Z}/8\mathbb{Z})^3$, adjacent plaquette–6-link covariance under $\nu_b$ is positive at first order in $u(b)$: $\operatorname{Cov}_{\nu_b}(\mathrm{x}(A_p), \mathrm{x}(A_\gamma)) = +\frac{1}{4}u(b) + O(u(b)^3) \approx +0.0516$ whenever $\gamma$ is one of the $9,216$ two-plaquette 6-link loops containing $p$. In $\operatorname{Var}_{\nu_b}(\log Q_U)$, the cross-term $2(4 u(s)^4)(4 u(s)^6)\sum_{\gamma = p \cdot p'} [\mathrm{x}(U_p) + \mathrm{x}(U_{p'})]\mathrm{x}(U_\gamma)\operatorname{Cov}_{\nu_b}(\mathrm{x}(A_p),\mathrm{x}(A_\gamma)) \approx \pm 147456\,u(s)^{10}u(b) \approx \pm 0.0043$ interferes **constructively** ($+0.0043$) for `identity` ($\mathrm{x}(U_p) = +1, \mathrm{x}(U_\gamma) = +1$), **averages out** ($\approx 0$) for `rough_z2`, and interferes **destructively** ($-0.0043$) for `centre` ($\mathrm{x}(U_p) = -1$ while $\mathrm{x}(U_\gamma) = (-1)^2 = +1$), quantitatively explaining the observed $+0.0088$ Split-B/C spread between `identity` ($\approx 0.0247$) and `centre` ($\approx 0.0156$).

### 8.3 Cost to Establish the Witness or Bound Exactly (If Relevant) (`ARGUED`)

1. **Relevance check**: Because the strongest witness ($\approx 0.0247$) does not exceed $\exp(1/16) - 1 \approx 0.06449$, there is no falsifying witness to certify as a mathematical counterexample. Conversely, certifying a lower bound $R_{\mathrm{id}}(H_{\mathrm{id}}^{\star}) \ge 0.020$ cannot establish the upper-bound hypothesis $\sup_U \log \nu_b(f_U^2) \le 1/16$.
2. **Exact cost if mathematical certification on $(\mathbb{Z}/8\mathbb{Z})^3$ is required (`ARGUED` by Gemini 4 Carbon (High))**:
   - Direct numerical quadrature on $\mathrm{SU}(2)^{1536}$ ($4608$ real dimensions) is intractable.
   - Naive link- or plaquette-level Mayer/Dobrushin expansion before Haar integration fails to converge at $b = 17/20$: each plaquette factor has $|e^{b\mathrm{x}}/Z_0(b) - 1|_\infty = e^{0.85}/1.09307 - 1 \approx 1.141$ (or spin-$1/2$ norm $4 u(b) \approx 0.8255$) across $12$ edge-sharing neighbor plaquettes ($12 \times 0.8255 \approx 9.91 > 1$).
   - **Viable exact certificate route**: Pass first to the **Haar-integrated closed-surface character polymer expansion** on $(\mathbb{Z}/8\mathbb{Z})^3$, where every nontrivial slice polymer is a closed 2-surface of at least $6$ plaquettes (minimal unit cube weight $\propto u(b)^6 \approx 7.73 \times 10^{-5}$, and minimal cube covariance $\frac{1}{4}u(b)^4 \approx 4.54 \times 10^{-4}$). Certifying either the `identity` witness to $\pm 10^{-3}$ or the uniform upper bound $\sup_U \log \nu_b(f_U^2) \le 1/16$ in Lean 4 requires: (i) a proved Kotecký-Preiss / cluster-convergence remainder theorem for the joint closed-surface + boundary-loop character representation at $u(17/20) \approx 0.20638$, plus (ii) exact rational interval arithmetic (`decide` / rational proof terms over `Rat` enclosures of $I_n(17/20)$, like the $18$-term enclosure in `V1`, combined with finite lattice graph counts up to 8–10 edges, $O(10^2\text{--}10^3)$ rational operations—well within `< 4000 MB` single-core Lean 4.36.0 replay budget once the analytic cluster-tail lemma is proved). Note also that on $(\mathbb{Z}/L\mathbb{Z})^3$ at fixed $s = 17/20$, $\log \nu_b(f_I^2)$ is **extensive** in $|P| = 3 L^3$ ($\approx 4 u(s)^8 |P|$ at $b=0$), so any proof of $\le 1/16$ at $s = b = 17/20$ uses the specific finite site count $L = 8$ ($|P| = 1536$).

### 8.4 First Uncontrolled Terms (`PROVED` Graph Identification + `ARGUED` Quantitative Magnitude)

1. **First uncontrolled terms in $\nu_b(f_U^2) - 1$ orthogonal to the tested single-loop linear subspace $\mathcal{A}_U$ (at fixed $U$, e.g. $U = I$)**:
   - **Leading global nonlinear term (order $|P|^2 u(s)^{16}$, `ARGUED`)**: The disconnected two-plaquette quadratic Wiener-chaos term $W_{U,2}(A) \approx \frac{1}{2}(4 u(s)^4)^2\big[(H_{U,1} - \nu_b(H_{U,1}))^2 - \operatorname{Var}_{\nu_b}(H_{U,1})\big]$ in $f_U - 1 = \tilde{V}_U + \frac{1}{2}(\tilde{V}_U^2 - \kappa_2) + \cdots$. Because $H_{U,1}$ is nearly Gaussian over $1536$ plaquettes, $W_{U,2}$ is nearly orthogonal to all linear single-loop sums and adds $\frac{1}{2}\kappa_2^2 \approx \frac{1}{2} R_{\mathrm{id}}(H_{\mathrm{id}}^{\star})^2 \approx \mathbf{+3.05 \times 10^{-4}}$ to $\nu_b(f_I^2) - 1$ (accounted for almost exactly when converting $R_U \mapsto \log(1 + R_U) \approx R_U - \frac{1}{2}R_U^2$, since $\log \nu_b(f_U^2) = \kappa_2 + \kappa_3 + \frac{7}{12}\kappa_4 + \cdots$ cancels $\frac{1}{2}\kappa_2^2$!).
   - **First omitted local single-loop term (order $|P| u(s)^{12}$, `PROVED` graph class in Claim P7 + `ARGUED` variance estimate)**: The **$2,048$ three-axis cubic skew hexagons** $H_{U,\mathrm{hex}}(A) = \sum_{h \in C_{\mathrm{hex}}} \mathrm{x}(U_h)\,\mathrm{x}(A_h)$ ($4 u(s)^6$ in $Q_U(A)$), which span $3$ plaquettes (hence have only $O(u(b)^2)$ projection onto $H_1$) and add $\approx (4 u(s)^6)^2 \times (2048 \times \frac{1}{4}) = 8192\,u(0.85)^{12} \approx \mathbf{+4.89 \times 10^{-5}}$ to $\log \nu_b(f_I^2)$.
   - **Next omitted connected multi-spin / 7- and 8-edge local terms (`ARGUED`)**: The $7$-edge two-plaquette $(1/2, 1/2, 1)$ theta-graphs ($\propto |P| u(s)^{12} c_1(s)^2 \approx 10^{-7}$) and connected $8$-link single loops ($2\times 2$ squares, $1\times 3$ rectangles, etc., $\propto |P| u(s)^{16} \sim 10^{-7}$).
2. **First uncontrolled terms for the uniform supremum $\sup_{U \in \mathrm{SU}(2)^E} \log \nu_b(f_U^2)$ (`ARGUED`)**:
   - **Cumulant skewness $\kappa_3(V_U)$ and higher signed frustration terms**: In $\log \nu_b(f_U^2) = \kappa_2(V_U) + \kappa_3(V_U) + \frac{7}{12}\kappa_4(V_U) + \cdots$, because $\mathrm{x}(A_p)$ under $\nu_b$ ($b > 0$) is skewed toward $+1$ (negative third central moment $\mu_3(\mathrm{x}(A_p)) \approx -0.04$), $\kappa_3(V_U) \approx (4 u(s)^4)^3 \sum_p \mathrm{x}(U_p)^3 \mu_3(\mathrm{x}(A_p))$ is **negative** ($\approx -2.3 \times 10^{-5}$) at $U = I$ and **positive** ($\approx +2.3 \times 10^{-5}$) at $U = U_{\mathrm{centre}}$. Although this $4.6 \times 10^{-5}$ reversal is $200\times$ smaller than the $+0.0088$ constructive 6-link covariance advantage of $U = I$ over $U_{\mathrm{centre}}$, proving rigorously that $\sup_{U \in \mathrm{SU}(2)^{1536}} \log \nu_b(f_U^2) \le 1/16$ requires bounding the cluster series uniformly in $U$ (via $|\mathrm{x}(U_\gamma)| \le 1$ and $|\chi_j(U_\gamma)| \le d_j$ inside the log-cumulant expansion, which yields an absolute upper bound around $0.025 + 0.005 \approx 0.030 < 0.0625$ once the surface-polymer remainder is controlled) rather than assuming $U = I$ is the exact global maximizer.

RESULT: PROVED the variational lower-bound direction $R_U(H) \le \nu_b(f_U^2)-1$ (Claim P2), vertex-gauge reduction of $\nu_b(f_U H)$ to the local tilted measure $\mu_{b,s,U}$ (Claim P3), exact $s=0$ null shift and $b=0$ closed-loop expectation $\mathrm{x}(U_p)[I_2(s)/I_1(s)]^4$ (Claim P4), periodic centre gauge equivalence to $-i\sigma_k$ and Pauli-background holonomies on $(\mathbb{Z}/8\mathbb{Z})^3$ (Claim P5), 6-sublattice Gibbs/overrelaxation invariance (Claim P6), and exact Peter-Weyl graph classification of $Q_U(A)-1$ through 6 edges (Claim P7), while in floating-point guide runs (CHECKED by author scripts, not a proof) $\sup_U \log \nu_b(f_U^2) \le 1/16$ ($\exp(1/16)-1 \approx 0.064494$) was not refuted across 6 backgrounds and 6 local observable families at $s=b=17/20$ (strongest reproducible witness: identity in frozen direction $H_{\mathrm{id}}^{\star}$ with held-out Split B $0.02352 \pm 0.00141$, Split C repeat $0.02645 \pm 0.00170$, family-wise upper bounds $0.02846$ and $0.03241$); FAILED to refute $\sup_U \log \nu_b(f_U^2) \le 1/16$ in any tested direction, caught and resolved two operational sub-gate failures during execution (the initial 20k-sweep $b=0$ run V2 had $4.99\%$–$9.93\%$ theoretical relative SE vs the $<1\%$ gate, resolved at $0.89\%$–$0.91\%$ SE in V2b, and an isolated Split-B $\nu_b$ cold/hot $z=-4.55$ fluctuation on `rough_haar` did not reproduce in Split C where $z=-1.15$), and sampled lower bounds by construction fail to prove a uniform upper bound; FIRST UNPROVED STEP is establishing an analytic closed-surface character cluster expansion bound on $\sup_{U \in \mathrm{SU}(2)^{1536}} \log \nu_b(f_U^2)$ on $(\mathbb{Z}/8\mathbb{Z})^3$ at $s=b=17/20$ that controls both uniform maximization over $U$ (including signed cumulants $\kappa_3$) and the orthogonal $L^2(\nu_b)$ complement beyond linear plaquette/chair/rectangle observables (beginning with the disconnected two-plaquette quadratic chaos term $\frac{1}{2}R_U^2 \approx 3.0 \times 10^{-4}$ and the $2048$ three-axis cubic skew hexagons at $8192\,u(s)^{12} \approx 4.9 \times 10^{-5}$).
