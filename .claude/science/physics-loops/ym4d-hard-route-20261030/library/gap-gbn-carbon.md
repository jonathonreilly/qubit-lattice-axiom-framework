# Theorem G-BN Hypothesis (a): Frame-Reduced Super-Bochner Contraction, Rational Curl-Stein Fields, and Sharp Obstructions Above 1011/1000

- **Queue item:** Q3 (`briefs/agy/QUEUE.md`), row 2040 (`FINISH.md`)
- **Session:** Carbon (`agy/carbon/high`, `4da3c42c-c27b-4764-b286-75af5f45c12f`)
- **Date:** 2026-12-01
- **Code / scripts / Lean:** `agy-q3/verify_gbn_carbon.py`, `agy-q3/GBNCarbon.lean`

## 0. Setup, Credit, and Reading Log

Merged `origin/claude/ym4d-hard-route` (`184212dbf`) into `agy/ym4d-queue` before starting (`FINISH.md` through row 2040).

**Credit.** The four-dimensional lattice Yang–Mills consumer, one-link Bessel convolution (GL3), temporal Haar projection (GL8), and conditional layer law (GL13–14) are the work of Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text), building on Tadeusz Balaban's renormalization-group papers. The temporal-gauge slice recursion is row 1992 (Fable, check 1993) and row 1995 (Fable, check 2004). Theorem G-BN, Corollary G-BN-N, and Proposition MARGIN are row 2005 (Fable, check 2007). The free-base reduction, every-limit orbit-pin extension, Schatten and local-score obstructions, $\beta^4/128$ leading term, and criteria (12)/(15) are row 2009 (Astra, check 2013). The dual-norm / posterior / Fisher-information forms and `Proposition BASE` ($\beta < 1/11$) are row 2011 (Fable). The pointwise $\Gamma_2$ curvature and six-cycle Kotecký–Preiss obstructions are row 2014 (Astra, check 2020). The signed winding suppression and finite lifted Bochner–corrector test (7)–(8) are row 2015 (Astra, unchecked). Carbon's planar block-cover note is row 2016 (checks 2017 and 2018 by Astra). The large-coupling refutation ($\bar a_G > 51/100$ for $\beta \ge 2^{23}$) is row 2028 (Astra, unchecked). The metric-general and neutral-sector extensions are row 2033 (Fable, unchecked).

**Labels.** **PROVED** (complete proof in this file; author status only until checked by another provider), **CITED** (with exact row/file and check status), **ARGUED** (reasoning with a named unclosed step), **GUESSED**. No `native_decide` is used. `agy-q3/GBNCarbon.lean` is not called Lean-checked until replayed by the lead on Lean 4.36.0.

## 1. Exact Problem Statement and Standing Map (CITED)

Let $\Lambda = (\mathbb Z/n_1\mathbb Z)\times(\mathbb Z/n_2\mathbb Z)\times(\mathbb Z/n_3\mathbb Z)$ be a finite rectangular three-dimensional spatial torus with all periods $n_i$ even and $n_i \ge n_0$, vertex count $N = n_1 n_2 n_3$, positively oriented edge set $E$ ($|E| = 3N$), slice space $M = \mathrm{SU}(2)^E$ with normalized product Haar measure $\sigma$ and product unit-round $S^3$ metric, and vertex gauge group $G = \mathrm{SU}(2)^\Lambda$ acting isometrically via $(w^h)_{zz'} = h_z w_{zz'} h_{z'}^{-1}$ with normalized Haar measure $dh$. Identify $\mathrm{SU}(2) \cong S^3 \subset \mathbb H \cong \mathbb R^4$ via $q = q_0 + q_1 i + q_2 j + q_3 k$, with Euclidean inner product $\langle p, q\rangle = \operatorname{Re}(\bar p q) = \operatorname{Re}(p\bar q)$. At each $q \in S^3$, the left-translated imaginary units $\{q\tau_1, q\tau_2, q\tau_3\}$ ($\tau_1=i, \tau_2=j, \tau_3=k$) form an orthonormal basis of $T_q S^3$. Let $F_P(w) = \operatorname{Re} w_P$ for each elementary spatial plaquette $P$ (counted once), $S(w) = \sum_P F_P(w)$, and
$$
k(x, w) := \int_G \exp\bigl(\beta\langle x^g, w\rangle\bigr)\,dg, \qquad
\bar\nu_{x,y}(dw) := \frac{1}{\bar Z(x,y)}\,e^{\beta S(w)}\,k(x,w)\,k(y,w)\,\sigma(dw),
$$
where $\langle x, w\rangle = \sum_{e\in E}\langle x_e, w_e\rangle$. For $v \in T_x M$, put $s_{x,v}(w) := \partial_{x,v}\log k(x,w)$. **Hypothesis (a)** of Theorem G-BN at coupling $\beta > 0$ asks for one even $n_0$ and one constant $A < 1/2$ such that for all such $\Lambda$, all $(x,y) \in M\times M$, all unit $v \in T_x M$, and all non-constant $f \in C^\infty(M)^G$,
$$
\frac{\bigl|\operatorname{Cov}_{\bar\nu_{x,y}}(f, s_{x,v})\bigr|}{\bigl(\bar\nu_{x,y}|\nabla_w f|^2\bigr)^{1/2}} \;\le\; A \;<\; \frac12.
$$
By Theorem G-BN (row 2005, check 2007) and row 2009 §§1–2 (check 2013), uniform (a) at $\beta_1$ alone implies $b_G \le A/(1-A) < \kappa_+(A)$ and exponential time-clustering `(M-1r)` in every infinite-time Gibbs limit of four-dimensional tori with all four periods even and $\ge n_0$. Prior to this note, the only proved volume-uniform range for hypothesis (a) on file was $\beta < 1/11 \approx 0.0909$ (`Proposition BASE`, row 2011, citing Bakry–Émery). Q3 asks whether uniform (a) can be proved at a rational $\beta_1 > 1011/1000$, aiming as high in $\beta_1$ as our method reaches.

---

## 2. Frame-Reduced $4N$-Sphere Law and First-Principles Super-Bochner Identity

Instead of lifting $\bar\nu_{x,y}$ to the $5N$-sphere two-spin law $\pi_{x,y}(dw, dg, dh)$ of row 2015 (which carries two bilinear hopping families and score norm $|\nabla_{w,g} s_v| = 3\beta$ at flat links), we fix the near gauge $g = \mathbf 1$ by left invariance, cutting the spin variables in half and turning the near end into a purely 1-body external field with zero off-diagonal Hessian.

### Proposition FRAME-RED (PROVED)
For every finite torus $\Lambda$, every $\beta \in \mathbb R$, and every $(x,y) \in M \times M$, define the probability measure $\rho_{x,y}$ on $M \times G \cong (S^3)^{3N} \times (S^3)^N$ by
$$
\rho_{x,y}(dw, dh) := \frac{1}{Z_\rho(x,y)}\,\exp\bigl(U_{x,y}(w,h)\bigr)\,\sigma(dw)\,dh, \qquad
U_{x,y}(w, h) := \beta S(w) + \beta\langle x, w\rangle + \beta\langle y^h, w\rangle.
$$
Then $Z_\rho(x,y) = \bar Z(x,y)$, and for every $f \in C^\infty(M)^G$ (viewed on $M \times G$ via $(w,h) \mapsto f(w)$) and every $v \in T_x M$:
1. $\bar\nu_{x,y}(f) = \rho_{x,y}(f)$ and $\bar\nu_{x,y}(|\nabla_w f|^2) = \rho_{x,y}(|\nabla_w f|^2 + \eta|\nabla_h f|^2)$ for every $\eta > 0$.
2. $\operatorname{Cov}_{\bar\nu_{x,y}}(f, s_{x,v}) = \partial_{x,v}(\bar\nu_{x,y} f) = \beta\,\operatorname{Cov}_{\rho_{x,y}}\bigl(f,\, \langle v, w\rangle\bigr)$, with $|\nabla_w\langle v, w\rangle|^2 \le |v|^2$ and $\nabla_h\langle v, w\rangle \equiv 0$.
3. If the $\eta$-scaled Dirichlet form $\mathcal E_\rho^{(\eta)}(p) := \rho_{x,y}(|\nabla_w p|^2 + \eta|\nabla_h p|^2)$ satisfies $\gamma\,\operatorname{Var}_{\rho_{x,y}}(p) \le \mathcal E_\rho^{(\eta)}(p)$ for all $p \in C^\infty(M\times G)$ with $\gamma > 0$, then the invariant gap of $\bar\nu_{x,y}$ satisfies $\gamma_{x,y}^{\mathrm{inv}} \ge \gamma$ and $\bar a_G(\beta) \le \beta / \gamma$.

**Proof.** By Fubini's theorem, $\bar Z(x,y) = \int_G dg \int_{M\times G} e^{\beta S(w) + \beta\langle x^g, w\rangle + \beta\langle y^{g'}, w\rangle}\sigma(dw)\,dg'$. For each fixed $g \in G$, apply the Haar-measure-preserving diffeomorphism $(w, g') = (g\cdot \tilde w, g\tilde h)$ of $M \times G$, where $(g\cdot\tilde w)_{zz'} = g_z\tilde w_{zz'}g_{z'}^{-1}$. By gauge invariance of plaquettes $S(g\cdot\tilde w) = S(\tilde w)$, and by orthogonality of left/right unit-quaternion multiplication, $\langle x^g, g\cdot\tilde w\rangle = \langle x, \tilde w\rangle$ and $\langle y^{g\tilde h}, g\cdot\tilde w\rangle = \langle y^{\tilde h}, \tilde w\rangle$. Integrating $\int_G dg = 1$ gives $\bar Z(x,y) = Z_\rho(x,y)$ (also noted in row 2009 §6, check 2013). When $f \in C^\infty(M)^G$, $f(g\cdot\tilde w) = f(\tilde w)$ and $|\nabla_w f|^2(g\cdot\tilde w) = |\nabla_w f|^2(\tilde w)$ while $\nabla_h f \equiv 0$, proving (1). Differentiating $\bar\nu_{x,y}(f) = \rho_{x,y}(f)$ along $v \in T_x M$ hits only $\beta\langle x, w\rangle$ in $U_{x,y}$, giving $\partial_{x,v}(\rho_{x,y} f) = \beta\operatorname{Cov}_{\rho_{x,y}}(f, \langle v, w\rangle)$. At each edge $e$, $\nabla_{w_e}\langle v_e, w_e\rangle = v_e - \langle v_e, w_e\rangle w_e$ has squared norm $|v_e|^2 - \langle v_e, w_e\rangle^2 \le |v_e|^2$, proving (2). For (3), testing $p = f \in C^\infty(M)^G$ gives $\gamma\operatorname{Var}_{\bar\nu}(f) \le \bar\nu|\nabla_w f|^2$, and Cauchy–Schwarz with Poincaré on both entries of $\operatorname{Cov}_\rho(f, \langle v, w\rangle)$ (since $\mathcal E_\rho^{(\eta)}(\langle v, w\rangle) = \rho|\nabla_w\langle v,w\rangle|^2 \le |v|^2$) yields $|\operatorname{Cov}_{\bar\nu}(f, s_{x,v})| \le (\beta/\gamma)(\bar\nu|\nabla_w f|^2)^{1/2}|v|$. $\square$

### Lemma S3-TILT-GAP (PROVED — First-Principles Single-Sphere Tilted Gap)
For every $F \in \mathbb R^4$ ($\kappa := |F| \ge 0$), let $\mu_F(dq) = Z(\kappa)^{-1} e^{\langle F, q\rangle} dq$ on $S^3$ with generator $\mathcal L_{\mu_F} g = \Delta_{S^3} g + \langle \nabla_q\langle F,q\rangle, \nabla_q g\rangle$. For every $g \in C^\infty(S^3)$,
$$
\mu_F\bigl[(\mathcal L_{\mu_F} g)^2\bigr] \;\ge\; 3\,\mu_F\bigl(|\nabla_q g|^2\bigr) \;\ge\; 9\,\operatorname{Var}_{\mu_F}(g).
$$

**Proof.** Conjugating $-\mathcal L_{\mu_F}$ by $e^{\langle F,q\rangle/2}$ on $L^2(S^3, dq)$ yields the symmetric bounded perturbation $-\Delta_{S^3} + \frac{3}{2}\langle F,q\rangle + \frac{1}{4}|\nabla_q\langle F,q\rangle|^2$, which has compact resolvent, smooth eigenfunctions, and simple bottom eigenvalue $0$ on constants. Since $\mu_F|\nabla_q g|^2 = \mu_F[g(-\mathcal L_{\mu_F} g)]$, both inequalities follow once every positive eigenvalue $\lambda > 0$ of $-\mathcal L_{\mu_F}$ satisfies $\lambda \ge 3$. For $\kappa = 0$, the eigenvalues of $-\Delta_{S^3}$ are $\ell(\ell+2) \ge 3$ ($\ell \ge 1$). Assume $\kappa > 0$, rotate $S^3$ so $F = \kappa e_0$, and write $q = (s, \sqrt{1-s^2}\,\omega)$ with $s \in (-1,1)$, $\omega \in S^2$. In polar coordinates, $\mathcal L_{\mu_F} = (1-s^2)\partial_s^2 + (-3s + \kappa(1-s^2))\partial_s + (1-s^2)^{-1}\Delta_{S^2}$, which commutes with $\Delta_{S^2}$. Expanding an eigenfunction in $S^2$-harmonics $Y_m(\omega)$ ($-\Delta_{S^2} Y_m = m(m+1)Y_m$, $m \ge 0$), a non-zero component $g(q) = (1-s^2)^{m/2} u(s) Y_m(\omega)$ with $u \in C^\infty([-1,1])$ occurs for some $m \ge 0$:
- **Case $m \ge 1$:** Using $\Delta_{S^3}((1-s^2)^{m/2} Y_m) = -m(m+2)(1-s^2)^{m/2} Y_m$, $u$ satisfies $\mathcal A^{(m)} u = \lambda u$ on $[-1,1]$, where
  $$
  \mathcal A^{(m)} u := -(1-s^2) u'' + \bigl((2m+3)s - \kappa(1-s^2)\bigr) u' + \bigl(m(m+2) + m\kappa s\bigr) u = -\frac{1}{\rho_m}\bigl((1-s^2)\rho_m u'\bigr)' + \bigl(m(m+2) + m\kappa s\bigr)u
  $$
  with $\rho_m(s) := (1-s^2)^{m+1/2} e^{\kappa s}$. Set $w_m(s) := \exp\bigl(-\frac{m\kappa}{2m+3} s\bigr) > 0$ and write $u(s) = w_m(s)\eta(s)$ ($\eta \in C^\infty([-1,1])$). Because $(1-s^2)\rho_m(s) = (1-s^2)^{m+3/2} e^{\kappa s}$ vanishes at $s = \pm 1$, integrating by parts twice with zero boundary terms gives Jacobi's identity:
  $$
  \lambda\int_{-1}^1 u^2\rho_m\,ds = \int_{-1}^1 u(\mathcal A^{(m)} u)\rho_m\,ds = \int_{-1}^1 (1-s^2)w_m^2(\eta')^2\rho_m\,ds + \int_{-1}^1 \left(\frac{\mathcal A^{(m)} w_m}{w_m}\right) u^2\rho_m\,ds.
  $$
  Direct differentiation of $w_m = e^{-\alpha_m s}$ ($\alpha_m = \frac{m\kappa}{2m+3}$) cancels the linear $s$-term $(-(2m+3)\alpha_m + m\kappa)s = 0$ and gives
  $$
  \frac{(\mathcal A^{(m)} w_m)(s)}{w_m(s)} \;=\; m(m+2) + \frac{m(m+3)}{(2m+3)^2}\,\kappa^2(1-s^2) \;\ge\; m(m+2) \;\ge\; 3 \qquad \forall s \in [-1,1].
  $$
  Since $\int_{-1}^1 u^2\rho_m\,ds > 0$, $\lambda \ge 3$.
- **Case $m = 0$ (zonal):** Here $g(q) = u(s)$ is non-constant ($\lambda > 0$), so $v := u' \in C^\infty([-1,1])$ is not identically zero. Differentiating $-(1-s^2)u'' + (3s - \kappa(1-s^2))u' = \lambda u$ with respect to $s$ gives
  $$
  \mathcal A_0 v := -(1-s^2)v'' + \bigl(5s - \kappa(1-s^2)\bigr)v' + (3 + 2\kappa s)v = \lambda v \qquad \text{on } [-1,1],
  $$
  with weight $\rho_1(s) = (1-s^2)^{3/2} e^{\kappa s}$ satisfying $(1-s^2)\rho_1(\pm 1) = 0$. Applying the identical Jacobi identity with $w_0(s) := \exp(-\frac{2}{5}\kappa s) > 0$ cancels $(-5\cdot\frac{2}{5}\kappa + 2\kappa)s = 0$ and yields
  $$
  \frac{(\mathcal A_0 w_0)(s)}{w_0(s)} \;=\; 3 + \frac{6}{25}\,\kappa^2(1-s^2) \;\ge\; 3 \qquad \forall s \in [-1,1],
  $$
  whence $\lambda \ge 3$. $\square$

### Theorem SUPER-BOCHNER (PROVED — Multilinear Conditional Gap + Symmetrized Spectator Identity)
Assume all periods of $\Lambda$ satisfy $n_i \ge 4$. Index the $4N$ spheres of $M \times G$ by $s \in \mathcal S := E \sqcup \Lambda$, with metric weights $c_s = 1$ for $s \in E$ and $c_s = \eta > 0$ for $s \in \Lambda$. Write $q = (q_s)_{s\in\mathcal S} \in (S^3)^{\mathcal S}$, left-invariant orthonormal frame derivatives $X_{s,a}$ ($a \in \{1,2,3\}$) on sphere $s$, scaled derivatives $\tilde X_{s,a} := \sqrt{c_s} X_{s,a}$, and $\mathcal L^{(\eta)} := \sum_{s\in\mathcal S} c_s \mathcal L_s$, where $\mathcal L_s p := \Delta_s p + \langle \nabla_s U_{x,y}, \nabla_s p\rangle$.
1. Because every elementary plaquette has 4 distinct edges and every edge has 2 distinct endpoints ($n_i \ge 4$), $U_{x,y}(q)$ is multilinear of degree $\le 1$ in each sphere $q_s$: for every $s \in \mathcal S$, $U_{x,y}(q) = U_{\neq s}(q_{\neq s}) + \langle F_s(q_{\neq s}), q_s\rangle$ where $F_s(q_{\neq s}) \in \mathbb R^4$ does not depend on $q_s$ and satisfies $|F_s(q_{\neq s})| \le 6|\beta|$.
2. For every $p \in C^\infty(M\times G)$, setting $\tilde\alpha_{s,a} := \tilde X_{s,a} p$ and $\tilde H_{(r,c),(s,a)} := \tilde X_{r,c}\tilde X_{s,a} p = \tilde H_{(s,a),(r,c)}$ for $r \neq s$, we have the unconditional identity and lower bound
   $$
   \begin{aligned}
   \rho_{x,y}\bigl[(\mathcal L^{(\eta)} p)^2\bigr]
   &= \sum_{s\in\mathcal S} c_s^2\,\rho_{x,y}\bigl[(\mathcal L_s p)^2\bigr] + \sum_{r \neq s} \rho_{x,y}\bigl(|\tilde H_{r,s}|^2\bigr) - \sum_{s \neq t} \sqrt{c_s c_t}\,\rho_{x,y}\bigl\langle \tilde\alpha_s, (\operatorname{Hess}_{s,t} U_{x,y})\tilde\alpha_t\bigr\rangle \\
   &\ge \sum_{s\in\mathcal S} 3 c_s\,\rho_{x,y}\bigl(|\tilde\alpha_s|^2\bigr) + \sum_{r \neq s} \rho_{x,y}\bigl(|\tilde H_{r,s}|^2\bigr) - \sum_{s \neq t} \sqrt{c_s c_t}\,\rho_{x,y}\bigl\langle \tilde\alpha_s, (\operatorname{Hess}_{s,t} U_{x,y})\tilde\alpha_t\bigr\rangle.
   \end{aligned}
   $$
3. Suppose for each ordered pair $s \neq t$ and spectator $r \in \mathcal S \setminus \{s, t\}$ we choose smooth $3\times 3$ matrices $M_{r,c}^{(s,t)}(q)$ ($c \in \{1,2,3\}$) with $M_{r,c}^{(t,s)} = (M_{r,c}^{(s,t)})^{\mathsf T}$, set $M_{(r,c),(s,a),(t,b)} := (M_{r,c}^{(s,t)})_{ab}$ (zero if $r \in \{s,t\}$ or $s=t$), and symmetrize $W_{(r,c),(s,a),(t,b)} := \frac12\bigl(M_{(r,c),(s,a),(t,b)} + M_{(s,a),(r,c),(t,b)}\bigr)$. Then for every $p \in C^\infty(M\times G)$,
   $$
   \rho_{x,y}\bigl[(\mathcal L^{(\eta)} p)^2\bigr] \;\ge\; \rho_{x,y}\bigl\langle \tilde\alpha,\; B_{\mathrm{tot}}(q)\,\tilde\alpha\bigr\rangle,
   $$
   where $B_{\mathrm{tot}}(q)$ is the symmetric $12N \times 12N$ matrix defined by
   $$
   \langle \tilde\alpha, B_{\mathrm{tot}}(q)\tilde\alpha\rangle := \sum_{s\in\mathcal S} 3 c_s |\tilde\alpha_s|^2
   + \sum_{s \neq t} \Bigl\langle \tilde\alpha_s,\; \Bigl(-\sqrt{c_s c_t}\operatorname{Hess}_{s,t} U_{x,y} + \sum_{r \notin \{s,t\}} \frac{1}{\sqrt{c_r}}\operatorname{div}_{\mu_{F_r}}\bigl(M_r^{(s,t)}\bigr)\Bigr)\tilde\alpha_t\Bigr\rangle
   - \sum_{r \neq s}\sum_{c,a=1}^3 \Bigl(\sum_{t,b} W_{(r,c),(s,a),(t,b)}\tilde\alpha_{t,b}\Bigr)^2,
   $$
   with $\operatorname{div}_{\mu_{F_r}}(M_r^{(s,t)}) := \sum_{c=1}^3 \bigl(X_{r,c} M_{r,c}^{(s,t)} + (X_{r,c} U_{x,y}) M_{r,c}^{(s,t)}\bigr)$. If $B_{\mathrm{tot}}(q) \succeq \gamma\,I_{12N}$ pointwise for all $q \in (S^3)^{\mathcal S}$ with $\gamma > 0$, then $\gamma\,\operatorname{Var}_{\rho_{x,y}}(p) \le \mathcal E_\rho^{(\eta)}(p)$ for all $p \in C^\infty(M\times G)$.

**Proof.** Part (1): each link $w_e$ lies in 4 spatial plaquettes (each contributing a unit-norm staple) plus $\langle x_e, w_e\rangle$ and $\langle y_e^h, w_e\rangle$, so $|F_e| \le 6|\beta|$; each vertex $h_z$ touches 6 distinct edges $e \ni z$, so $|F_z| \le 6|\beta|$. Part (2): expand $(\sum_s c_s\mathcal L_s p)^2 = \sum_s c_s^2(\mathcal L_s p)^2 + \sum_{s \neq t} c_s c_t(\mathcal L_s p)(\mathcal L_t p)$. In the first sum, conditioning on $q_{\neq s}$ gives $\rho[(\mathcal L_s p)^2 \mid q_{\neq s}] = \mu_{F_s}[(\mathcal L_{\mu_{F_s}} p)^2] \ge 3\,\mu_{F_s}|\nabla_s p|^2 = 3 c_s^{-1}\mu_{F_s}|\tilde\alpha_s|^2$ by `Lemma S3-TILT-GAP`, eliminating both the classical Ricci deficit ($3$ vs $2$) and all diagonal Hessians $-\operatorname{Hess}_{s,s} U_{x,y}$. For $s \neq t$, frame derivatives on distinct spheres commute ($[X_{s,a}, X_{t,b}] = 0$) and have zero Haar divergence. Integrating by parts under $e^{U}\sigma\otimes dh$ twice (first moving $X_{s,a} + X_{s,a} U$ from $\mathcal L_s p$ onto $\mathcal L_t p$, then moving $X_{t,b} + X_{t,b} U$ onto $X_{s,a} p$) gives
$$
\rho\bigl[(\mathcal L_s p)(\mathcal L_t p)\bigr] = -\sum_{a=1}^3 \rho\bigl[(X_{s,a} p)\,X_{s,a}(\mathcal L_t p)\bigr]
= -\sum_{a=1}^3 \rho\bigl[(X_{s,a} p)\bigl(\mathcal L_t(X_{s,a} p) + \sum_{b=1}^3 (X_{s,a} X_{t,b} U)(X_{t,b} p)\bigr)\bigr]
= \sum_{a,b=1}^3 \rho\bigl[(X_{s,a} X_{t,b} p)^2\bigr] - \rho\langle \nabla_s p, (\operatorname{Hess}_{s,t} U)\nabla_t p\rangle.
$$
Multiplying by $c_s c_t$ gives (2). Part (3): for $r \notin \{s, t\}$, integrating $\operatorname{div}_{\mu_{F_r}}(M_r^{(s,t)})\tilde\alpha_s\otimes\tilde\alpha_t$ by parts on sphere $r$ (since $X_{r,c} U_{x,y} = X_{r,c}\langle F_r, q_r\rangle$) yields
$$
\frac{1}{\sqrt{c_r}}\,\rho\bigl\langle \tilde\alpha_s, \operatorname{div}_{\mu_{F_r}}(M_r^{(s,t)})\tilde\alpha_t\bigr\rangle
= -\sum_{c=1}^3 \rho\bigl\langle \tilde H_{(r,c), s},\, M_{r,c}^{(s,t)}\tilde\alpha_t\bigr\rangle - \sum_{c=1}^3 \rho\bigl\langle \tilde\alpha_s,\, M_{r,c}^{(s,t)}\tilde H_{(r,c), t}\bigr\rangle.
$$
Summing over all $s \neq t$ and using symmetry $\tilde H_{(r,c),(s,a)} = \tilde H_{(s,a),(r,c)}$ together with $M_{r,c}^{(t,s)} = (M_{r,c}^{(s,t)})^{\mathsf T}$, the linear cross term in $\tilde H$ equals $-2\sum_{r \neq s}\sum_{c,a} \tilde H_{(r,c),(s,a)} \sum_{t,b} W_{(r,c),(s,a),(t,b)}\tilde\alpha_{t,b}$. Completing the square in $\sum_{r \neq s} |\tilde H_{r,s}|^2$ drops the non-negative square $\sum_{r\neq s} |\tilde H_{r,s} - W_{r,s}\tilde\alpha|^2 \ge 0$ and leaves $-\sum_{r\neq s}|W_{r,s}\tilde\alpha|^2$, proving the displayed lower bound. Finally, if $B_{\mathrm{tot}}(q) \succeq \gamma I_{12N}$ everywhere, then $\rho[(\mathcal L^{(\eta)} p)^2] \ge \gamma\,\mathcal E_\rho^{(\eta)}(p)$ for all $p \in C^\infty(M\times G)$. Conjugating $-\mathcal L^{(\eta)}$ by $e^{U_{x,y}/2}$ on $L^2(M\times G, \sigma\otimes dh)$ gives a self-adjoint bounded perturbation of $-\Delta_w - \eta\Delta_h$ with compact resolvent, core $C^\infty(M\times G)$, and kernel consisting solely of constants (by connectedness of $(S^3)^{4N}$); every positive eigenvalue $\lambda$ satisfies $\lambda^2 \ge \gamma\lambda$, hence $\lambda \ge \gamma$ (same spectral step as row 2015 L177). $\square$

---

## 3. Singularity-Free Rational Curl-Stein Vector Field on Tilted $S^3$

To cancel $-\operatorname{Hess}_{s,t} U_{x,y}$ via spectator spheres $r \notin \{s,t\}$ without introducing Bessel functions or numerical grids, we construct a smooth rational curl-augmented Stein vector field $V^{(2)}(q, F, B)$ on $S^3$ whose tilted divergence is an exact polynomial over $\mathbb Q$.

### Theorem CURL-STEIN (PROVED)
For any $q \in S^3$, $F \in \mathbb R^4$, and $B \in \mathbb R^4$, write $u_B(q) := \nabla_q\langle B, q\rangle = B - \langle B, q\rangle q \in T_q S^3$ and $u_F(q) := \nabla_q\langle F, q\rangle = F - \langle F, q\rangle q \in T_q S^3$, and define the smooth tangent vector field
$$
V^{(2)}(q, F, B) \;:=\; \frac{\bigl(-(20 + |F|^2) + \langle F, q\rangle\bigr)\,u_B(q) \;+\; \bigl(4 - \langle F, q\rangle\bigr)\langle B, q\rangle\,u_F(q)}{60 + 6|F|^2} \;\in\; T_q S^3.
$$
1. **Exact polynomial tilted divergence:** Holding $F, B \in \mathbb R^4$ fixed as $q$ varies on $S^3$,
   $$
   \operatorname{div}_{\mu_F}\bigl(V^{(2)}(\cdot, F, B)\bigr)(q) \;=\; \langle B, q\rangle \;-\; \bigl\langle B,\; v_{\mathrm{rat}}^{(2)}(q, F)\bigr\rangle, \qquad
   v_{\mathrm{rat}}^{(2)}(q, F) := \frac{(15 + |F|^2)\,F \;-\; \langle F, q\rangle^3\,q}{60 + 6|F|^2}.
   $$
2. **Exact remainder norm bound:** For every $q \in S^3$ and $F \in \mathbb R^4$ with $\kappa := |F| \ge 0$,
   $$
   \bigl|v_{\mathrm{rat}}^{(2)}(q, F)\bigr|_{\mathbb R^4} \;\le\; \rho_2(\kappa) \;:=\; \frac{(15 + \kappa^2)\kappa}{60 + 6\kappa^2},
   $$
   and $\rho_2(\kappa)$ is strictly increasing on $[0, \infty)$.
3. **Exact global operator-norm bound via Sum of Squares:** Viewing $B \mapsto V^{(2)}(q, F, B)$ as a linear map $S_{\mathrm{op}}^{(2)}(q, F) : \mathbb R^4 \to T_q S^3$, its Euclidean operator norm satisfies for all $q \in S^3$ and all $F \in \mathbb R^4$:
   $$
   \bigl\|S_{\mathrm{op}}^{(2)}(q, F)\bigr\|_{\mathrm{op}} \;\le\; \frac{17}{50} \;=\; 0.34.
   $$

**Proof.** Every polynomial identity below is proved universally over any commutative ring in `agy-q3/GBNCarbon.lean` (`stein_par_div` through `stein_rem_norm_sos`) and verified in `agy-q3/verify_gbn_carbon.py`.

*(1) Divergence.* For $F = 0$, $V^{(2)}(q, 0, B) = -\frac{1}{3}\nabla_q\langle B, q\rangle$, whose Haar divergence is $-\frac{1}{3}\Delta_{S^3}\langle B, q\rangle = \langle B, q\rangle$ while $v_{\mathrm{rat}}^{(2)}(q, 0) = 0$. For $\kappa = |F| > 0$, put $e_0 := F/\kappa$, $s := \langle q, e_0\rangle \in [-1,1]$, $b_{\mathrm{par}} := \langle B, e_0\rangle$, and $B_\perp := B - b_{\mathrm{par}} e_0$ ($\langle B_\perp, e_0\rangle = 0$). Substituting $B = b_{\mathrm{par}} e_0 + B_\perp$, $F = \kappa e_0$, and $\langle B, q\rangle = b_{\mathrm{par}} s + \langle B_\perp, q\rangle$ into $V^{(2)}$ cancels all singular terms in $\kappa^{-1}$ and decomposes $V^{(2)}$ into its zonal and curl-transverse components with $D(\kappa) := 60 + 6\kappa^2$:
$$
V^{(2)}(q, F, B) = b_{\mathrm{par}} P(s)(e_0 - sq) + A(s)\bigl(B_\perp - \langle B_\perp, q\rangle q\bigr) + C(s)\langle B_\perp, q\rangle(e_0 - sq),
$$
where $D(\kappa)P(s) = -(20+\kappa^2) + 5\kappa s - \kappa^2 s^2$, $D(\kappa)A(s) = -(20+\kappa^2) + \kappa s$, and $D(\kappa)C(s) = 4\kappa - \kappa^2 s$. On $S^3$, $\nabla_q s = e_0 - sq$ has $|\nabla_q s|^2 = 1 - s^2$, $\Delta_{S^3} s = -3s$, $\langle \nabla_q s, \nabla_q\langle B_\perp, q\rangle\rangle = -s\langle B_\perp, q\rangle$, and $\Delta_{S^3}\langle B_\perp, q\rangle = -3\langle B_\perp, q\rangle$. Hence by the product rule for $\operatorname{div}_{\mu_F}(W) = \operatorname{div}_{\mathrm{Haar}}(W) + \kappa\langle e_0 - sq, W\rangle$:
- $\operatorname{div}_{\mu_F}(P(s)\nabla_q s) = \bigl((1-s^2)P'(s) + (-3s + \kappa(1-s^2))P(s)\bigr) =: D_{\mathrm{par}}(s)$,
- $\operatorname{div}_{\mu_F}\bigl(A(s)\nabla_q\langle B_\perp, q\rangle + C(s)\langle B_\perp, q\rangle\nabla_q s\bigr) = \bigl[-(sA'(s) + (3+\kappa s)A(s)) + (1-s^2)C'(s) + (-4s + \kappa(1-s^2))C(s)\bigr]\langle B_\perp, q\rangle =: D_\perp(s)\langle B_\perp, q\rangle$.

Expanding the polynomials in $s$ (`stein_par_div`, `stein_perp_div`) eliminates the $s^1, s^2, s^3$ remainder terms in $D_{\mathrm{par}}$ and the $s^0, s^1, s^2$ remainder terms in $D_\perp$:
$$
D(\kappa)\bigl(s - D_{\mathrm{par}}(s)\bigr) = 15\kappa + \kappa^3 - \kappa^3 s^4, \qquad
D(\kappa)\bigl(1 - D_\perp(s)\bigr) = -\kappa^3 s^3.
$$
Combining $b_{\mathrm{par}}(s - D_{\mathrm{par}}(s)) + \langle B_\perp, q\rangle(1 - D_\perp(s))$ and noting $\kappa^3 s^3(b_{\mathrm{par}} s + \langle B_\perp, q\rangle) = \langle F, q\rangle^3\langle B, q\rangle$ gives (1).

*(2) Remainder norm.* Since $\langle F, q\rangle = \kappa s$ with $s^2 \le 1$, expanding $|D(\kappa) v_{\mathrm{rat}}^{(2)}(q, F)|^2 = |(15+\kappa^2)F - \kappa^3 s^3 q|^2$ gives (`stein_rem_norm_sos`)
$$
\bigl((15 + \kappa^2)\kappa\bigr)^2 - \bigl|D(\kappa) v_{\mathrm{rat}}^{(2)}(q, F)\bigr|^2
= \kappa^4 s^4\bigl(30 + \kappa^2(2 - s^2)\bigr) \;\ge\; 0,
$$
proving $|v_{\mathrm{rat}}^{(2)}(q, F)| \le \rho_2(\kappa)$. Moreover $\rho_2'(\kappa) = \frac{900 + 90\kappa^2 + 6\kappa^4}{(60 + 6\kappa^2)^2} > 0$ for all $\kappa \ge 0$.

*(3) Operator norm.* At $F = 0$, $\|S_{\mathrm{op}}^{(2)}(q, 0)\|_{\mathrm{op}} = \frac{1}{3} < \frac{17}{50}$. For $\kappa > 0$ and $|s| < 1$, choose an orthonormal basis $(e_0, e_1, e_2, e_3)$ of $\mathbb R^4$ with $q = s e_0 + \sqrt{1-s^2}\,e_1$. Then $u_0 := (e_0 - sq)/\sqrt{1-s^2}$, $u_2 := e_2$, $u_3 := e_3$ form an orthonormal basis of $T_q S^3$, while $B = b_{\mathrm{par}} e_0 + b_1 e_1 + b_2 e_2 + b_3 e_3$ has $|B|^2 = b_{\mathrm{par}}^2 + b_1^2 + b_2^2 + b_3^2$. Since $e_1 - \sqrt{1-s^2}\,q = -s u_0$ and $\langle B_\perp, q\rangle = b_1\sqrt{1-s^2}$, the map $S_{\mathrm{op}}^{(2)}(q, F)$ is block-diagonal between $\operatorname{span}(e_0, e_1) \to \mathbb R u_0$ and $\operatorname{span}(e_2, e_3) \to \operatorname{span}(u_2, u_3)$:
$$
V^{(2)}(q, F, B) = \Bigl[\sqrt{1-s^2}\,P(s)\,b_{\mathrm{par}} + \bigl(-sA(s) + (1-s^2)C(s)\bigr)b_1\Bigr] u_0 + A(s) b_2 u_2 + A(s) b_3 u_3.
$$
By Cauchy–Schwarz on $(b_{\mathrm{par}}, b_1)$ (and continuity as $|s| \to 1$), $\|S_{\mathrm{op}}^{(2)}(q, F)\|_{\mathrm{op}} = \max\bigl(|A(s)|,\; D(\kappa)^{-1}\sqrt{N(\kappa, s)}\bigr)$, where $N(\kappa, s) := (1-s^2)(D P)^2 + (-s D A + (1-s^2)D C)^2$.
- For $|A(s)| \le \frac{17}{50}$: since $|s| \le 1$ and $\kappa \ge 0$, $|D(\kappa)A(s)| = |20 + \kappa^2 - \kappa s| \le 20 + \kappa + \kappa^2$, and (`stein_piece1_sos`)
  $$
  52\bigl(17(60 + 6\kappa^2) - 50(20 + \kappa + \kappa^2)\bigr) = (52\kappa - 25)^2 + 415 > 0.
  $$
- For $N(\kappa, s) \le (\frac{17}{50})^2 D(\kappa)^2 \iff 1156\,D(\kappa)^2 - 10000\,N(\kappa, s) \ge 0$: expanding $N(\kappa, s)$ (`stein_norm_poly`) cancels $s^5$ and $s^6$:
  $$
  N(\kappa, s) = 400 - 40\kappa s + 56\kappa^2 - 15\kappa^2 s^2 - 10\kappa^3 s + 8\kappa^3 s^3 + \kappa^4 + \kappa^4 s^2 - \kappa^4 s^4.
  $$
  For all $s \in [-1, 1]$ and $\kappa \ge 0$, we have $-10\kappa^3 s + 8\kappa^3 s^3 = 6\kappa^3 - \kappa^3\bigl[2(1-s)(2s+1)^2 + 4(1+s)\bigr] \le 6\kappa^3$ (`cubic_s_sos`) and $\kappa^4 + \kappa^4 s^2 - \kappa^4 s^4 = \frac{5}{4}\kappa^4 - \frac{1}{4}\kappa^4(2s^2 - 1)^2 \le \frac{5}{4}\kappa^4$ (`quartic_s_sos`). Split $\kappa \ge 0$ into two intervals:
  1. **$0 \le \kappa \le \frac{4}{3}$:** Since $1 + s \ge 0$, $1 - s \in [0, 2]$, and $40 - 15\kappa(1-s) \ge 40 - 30\kappa \ge 0$, the identity $(40\kappa - 15\kappa^2) - (-40\kappa s - 15\kappa^2 s^2) = \kappa(1+s)(40 - 15\kappa(1-s))$ (`linear_quad_split`) gives $-40\kappa s - 15\kappa^2 s^2 \le 40\kappa - 15\kappa^2$, so $N(\kappa, s) \le U_1(\kappa) := 400 + 40\kappa + 41\kappa^2 + 6\kappa^3 + \frac{5}{4}\kappa^4$. By `stein_case1_sos`,
     $$
     1156(60 + 6\kappa^2)^2 - 10000\,U_1(\kappa) = (615\kappa - 320)^2 + (40\kappa - 80)^2 + (150\kappa^2 - 200\kappa)^2 + 52800 + 2495\kappa^2 + 6616\kappa^4 > 0.
     $$
  2. **$\kappa \ge \frac{4}{3}$:** Write $\kappa = \frac{4}{3} + t$ with $t \ge 0$. Since $-40\kappa s - 15\kappa^2 s^2 \le 40\kappa$, we have $N(\kappa, s) \le U_2(\kappa) := 400 + 40\kappa + 56\kappa^2 + 6\kappa^3 + \frac{5}{4}\kappa^4$. Putting $k_3 = 3\kappa = 4 + 3t$, `stein_case2_shift` gives
     $$
     81\bigl(1156(60 + 6\kappa^2)^2 - 10000\,U_2(\kappa)\bigr) = 5037376 + 22862208\,t + 27774144\,t^2 + 7718112\,t^3 + 2358396\,t^4 > 0.
     $$
  Thus $\|S_{\mathrm{op}}^{(2)}(q, F)\|_{\mathrm{op}} \le \frac{17}{50}$ for all $q \in S^3$ and $F \in \mathbb R^4$. $\square$

---

## 4. Volume-Uniform Spectral Gap and Unconditional Bridge Contraction

We now insert `Theorem CURL-STEIN` into `Theorem SUPER-BOCHNER` at $\eta = 1$ across all plaquettes and hopping triangles of $\Lambda$.

### Theorem GAP-RHO & Theorem GBN-UNIF (PROVED)
Let $\Lambda$ be any rectangular three-torus with all periods $n_i$ even and $n_i \ge 4$, and let $(x, y) \in M \times M$ be any end pair. Put $\sigma_2 := \frac{17}{50}$ and $\rho_2(6\beta) := \frac{(15 + 36\beta^2)(6\beta)}{60 + 216\beta^2}$ for $\beta > 0$. Then for every $\gamma_{wg} > 0$, the unscaled ($\eta = 1$) joint spectral gap $\gamma_\rho(\beta)$ of $\rho_{x,y}$ — and hence the gauge-invariant bridge gap $\gamma_{x,y}^{\mathrm{inv}}(\beta)$ of $\bar\nu_{x,y}$ — satisfies
$$
\gamma_{x,y}^{\mathrm{inv}}(\beta) \;\ge\; \gamma_\rho(\beta) \;\ge\; \min\Bigl\{\,3 - \bigl(12 + \tfrac{2}{\gamma_{wg}}\bigr)\beta\,\rho_2(6\beta) - 14\beta^2\sigma_2^2,\;\; 3 - (6 + 6\gamma_{wg})\beta\,\rho_2(6\beta) - 12\beta^2\sigma_2^2\,\Bigr\}.
$$
In particular:
1. **Uniform spectral gap up to $\beta = \frac{19}{50} = 0.3800$ (`Theorem GAP-RHO`):** Choosing $\gamma_{wg} = \frac{13}{10}$, for every $\beta \in \bigl(0, \frac{19}{50}\bigr]$,
   $$
   \gamma_{x,y}^{\mathrm{inv}}(\beta) \;\ge\; \gamma_\rho\bigl(\tfrac{19}{50}\bigr) \;\ge\; \frac{97699869}{645312500} \;>\; \frac{3}{20} \;=\; 0.15.
   $$
2. **Unconditional volume-uniform Hypothesis (a) up to $\beta_1^* = \frac{17}{50} = 0.3400$ (`Theorem GBN-UNIF`):** Choosing $\gamma_{wg} = \frac{9}{7}$, for every $\beta \in \bigl(0, \frac{17}{50}\bigr]$,
   $$
   \gamma_{x,y}^{\mathrm{inv}}(\beta) \;\ge\; \gamma_\rho\bigl(\tfrac{17}{50}\bigr) \;\ge\; \frac{57472823209}{82978125000} \;>\; \frac{1731}{2500} \;>\; \frac{17}{25} \;=\; 2\beta_1^*,
   $$
   and Hypothesis (a) of Theorem G-BN holds uniformly over all such tori $\Lambda$ and all end pairs $(x, y) \in M \times M$ with
   $$
   \bar a_G(\beta) \;\le\; \frac{\beta}{\gamma_\rho(\beta)} \;\le\; \frac{28212562500}{57472823209} \;<\; \frac{850}{1731} \;<\; \frac12.
   $$
   *(This extends the proved volume-uniform range of Hypothesis (a) on file from $\beta < \frac{1}{11} \approx 0.0909$ of row 2011 by a factor of $\frac{187}{50} = 3.74$, with zero external citations.)*

**Proof.** Take $\eta = 1$ ($c_s = 1$ for all $s \in \mathcal S$) in `Theorem SUPER-BOCHNER`. Every off-diagonal Hessian $\operatorname{Hess}_{s,t} U_{x,y}$ is a sum of contributions from:
- **Spatial plaquettes $P = (e_0, e_1, e_2, e_3)$:** For each ordered link pair $(e_p, e_q)$ in $P$, there are two spectator links $e_r \in P \setminus \{e_p, e_q\}$. For each such $e_r$, write $\operatorname{Hess}_{e_p, e_q}(\beta F_P(w))_{ab} = \langle B_{pq, ab}^{(P,r)}, q_{e_r}\rangle_{\mathbb R^4}$, where for any unit tangent vectors $\xi_p = \sum_a u_a(q_{e_p}\tau_a) \in T_{q_{e_p}} S^3$ and $\xi_q = \sum_b v_b(q_{e_q}\tau_b) \in T_{q_{e_q}} S^3$, the vector $B_{pq}^{(P,r)}(u, v) = \sum_{a,b} u_a v_b B_{pq,ab}^{(P,r)} \in \mathbb R^4$ is $\beta$ times the product of $\xi_p$, $\xi_q$, and the fourth unit link $q_{e_s}^{\pm 1}$ in cyclic order; by unit-quaternion isometry, $|B_{pq}^{(P,r)}(u, v)|_{\mathbb R^4} = \beta|u|\,|v|$. Assign each of the two spectators $e_r \in P\setminus\{e_p, e_q\}$ weight $\frac{1}{2}$ using $V^{(2)}$:
  $$
  \bigl(M_{e_r, c}^{(e_p, e_q), P}\bigr)_{ab} := \frac12\,\bigl\langle V^{(2)}\bigl(q_{e_r}, F_{e_r}, B_{pq, ab}^{(P, r)}\bigr),\; q_{e_r}\tau_c\bigr\rangle.
  $$
- **Hopping triangles $T_e = (h_z, h_{z'}, w_e)$ on each edge $e = (z, z') \in E$:** For each of the 6 ordered pairs $(s, t)$ among $\{h_z, h_{z'}, w_e\}$, there is a unique third sphere $r \in \{h_z, h_{z'}, w_e\} \setminus \{s, t\}$, and $\operatorname{Hess}_{s,t}(\beta\langle y_e^h, w_e\rangle)_{ab} = \langle B_{st, ab}^{(e)}, q_r\rangle_{\mathbb R^4}$ with $|B_{st}^{(e)}(u, v)|_{\mathbb R^4} = \beta|u|\,|v|$ (since $y_e \in S^3$ is unit). Assign weight $1$ to spectator $r$:
  $$
  \bigl(M_{r, c}^{(s, t), e}\bigr)_{ab} := \bigl\langle V^{(2)}\bigl(q_r, F_r, B_{st, ab}^{(e)}\bigr),\; q_r\tau_c\bigr\rangle.
  $$

Now bound each term of $\langle \tilde\alpha, B_{\mathrm{tot}}(q)\tilde\alpha\rangle$:
1. **Cancellation of $-\operatorname{Hess}_{s,t} U_{x,y}$ and remainder bound:** By `Theorem CURL-STEIN`(1)–(2) and $|F_r| \le 6\beta$, the $\langle B, q_r\rangle$ terms cancel $-\operatorname{Hess}_{s,t} U_{x,y}$ identically ($\frac12 + \frac12 = 1$ on plaquettes; $1$ on hopping triangles), leaving for each plaquette pair $(e_p, e_q)$ a remainder $3\times 3$ block of operator norm at most $\frac12\beta(|v_{\mathrm{rat}}^{(2)}(q_{r_1}, F_{r_1})| + |v_{\mathrm{rat}}^{(2)}(q_{r_2}, F_{r_2})|) \le \beta\rho_2(6\beta)$, and for each hopping pair $(s, t)$ a remainder block of operator norm at most $\beta\rho_2(6\beta)$.
   - Each link $w_e$ belongs to 4 plaquettes $\times$ 3 partner links $= 12$ plaquette pairs: by $2|\langle \tilde\alpha_{e_p}, R\tilde\alpha_{e_q}\rangle| \le \|R\|_{\mathrm{op}}(|\tilde\alpha_{e_p}|^2 + |\tilde\alpha_{e_q}|^2)$, plaquette remainders subtract at most $12\beta\rho_2(6\beta)|\tilde\alpha_e|^2$.
   - Each vertex spin $h_z$ has 6 neighbour spins $h_{z'}$: spin–spin hopping remainders subtract at most $6\beta\rho_2(6\beta)|\tilde\alpha_z|^2$.
   - On each edge $e = (z, z')$, there are two link–spin pairs $\{w_e, h_z\}$ and $\{w_e, h_{z'}\}$. By weighted Young's inequality $2|\langle \tilde\alpha_e, R\tilde\alpha_z\rangle| \le \beta\rho_2(6\beta)(\gamma_{wg}^{-1}|\tilde\alpha_e|^2 + \gamma_{wg}|\tilde\alpha_z|^2)$, each link $w_e$ (2 endpoints) pays $\frac{2}{\gamma_{wg}}\beta\rho_2(6\beta)|\tilde\alpha_e|^2$ and each vertex $h_z$ (6 incident edges) pays $6\gamma_{wg}\beta\rho_2(6\beta)|\tilde\alpha_z|^2$.
2. **Symmetrized spectator cost $\sum_{r\neq s}|W_{r,s}\tilde\alpha|^2$:** Because all torus periods satisfy $n_i \ge 4$, any two distinct edges $\{e_1, e_2\}$ lie in **at most one** elementary plaquette $P$, any two distinct vertices $\{z, z'\}$ are joined by **at most one** edge $e$, and any incident pair $\{w_e, h_z\}$ lies in **only** the hopping triangle $T_e$. By `Theorem CURL-STEIN`(3) ($\|S_{\mathrm{op}}^{(2)}\|_{\mathrm{op}} \le \sigma_2 = \frac{17}{50}$) and $|B(u, v)| = \beta|u|\,|v|$:
   - **Link–link slots $\{e_1, e_2\} \subset P$:** For ordered $(e_1, e_2)$ in $P = \{e_1, e_2, e_3, e_4\}$, both $M_{e_1}^{(e_2, t)}$ and $M_{e_2}^{(e_1, t)}$ are supported solely on $t \in \{e_3, e_4\}$, each block having operator norm $\le \frac12\beta\sigma_2$, so their average $W_{e_1, e_2, t}$ also has operator norm $\le \frac12\beta\sigma_2$. By Cauchy–Schwarz on the 2 targets $\{e_3, e_4\}$, $|W_{e_1, e_2}\tilde\alpha|^2 \le 2(\frac12\beta\sigma_2)^2(|\tilde\alpha_{e_3}|^2 + |\tilde\alpha_{e_4}|^2) = \frac12\beta^2\sigma_2^2(|\tilde\alpha_{e_3}|^2 + |\tilde\alpha_{e_4}|^2)$. Summing over the 12 ordered pairs $(e_1, e_2)$ in $P$, each link $e_3 \in P$ lies outside 6 ordered pairs, paying $6\cdot\frac12\beta^2\sigma_2^2 = 3\beta^2\sigma_2^2$ per plaquette $\times$ 4 plaquettes $= 12\beta^2\sigma_2^2|\tilde\alpha_e|^2$.
   - **Spin–spin slots $\{h_z, h_{z'}\}$ on $e = (z, z')$:** Both $M_{h_z}^{(h_{z'}, t)}$ and $M_{h_{z'}}^{(h_z, t)}$ hit only the single target $t = w_e$ with norm $\le \beta\sigma_2$, so $|W_{h_z, h_{z'}}\tilde\alpha|^2 + |W_{h_{z'}, h_z}\tilde\alpha|^2 \le 2\beta^2\sigma_2^2|\tilde\alpha_{w_e}|^2$. Thus each link $w_e$ pays $(12 + 2)\beta^2\sigma_2^2 = 14\beta^2\sigma_2^2$.
   - **Link–spin slots $\{w_e, h_z\}$ on $e = (z, z')$:** Both $M_{w_e}^{(h_z, t)}$ and $M_{h_z}^{(w_e, t)}$ hit only the single opposite spin $t = h_{z'}$, each with norm $\le \beta\sigma_2$, so $|W_{w_e, h_z}\tilde\alpha|^2 + |W_{h_z, w_e}\tilde\alpha|^2 \le 2\beta^2\sigma_2^2|\tilde\alpha_{h_{z'}}|^2$. Since each vertex $z'$ is the opposite endpoint of 6 incident edges, each spin $h_{z'}$ pays $6\cdot 2\beta^2\sigma_2^2 = 12\beta^2\sigma_2^2|\tilde\alpha_{h_{z'}}|^2$.

Combining (1) and (2) gives $B_{\mathrm{tot}}(q) \succeq \min(\gamma_w(\beta), \gamma_h(\beta))\,I_{12N}$, proving the displayed gap bound by `Theorem SUPER-BOCHNER`(3) and `Proposition FRAME-RED`(3). Because $\beta\rho_2(6\beta)$ and $\beta^2$ are strictly increasing in $\beta > 0$, $\gamma_\rho(\beta)$ is strictly decreasing on $(0, \infty)$ and $\beta/\gamma_\rho(\beta)$ is strictly increasing where $\gamma_\rho(\beta) > 0$. Evaluating at $\beta = \frac{19}{50}, \gamma_{wg} = \frac{13}{10}$ and at $\beta_1^* = \frac{17}{50}, \gamma_{wg} = \frac{9}{7}$ gives the exact fractions in (1) and (2) (`gbn_unif_17_50` and `gap_rho_19_50` in `agy-q3/GBNCarbon.lean`; `agy-q3/verify_gbn_carbon.py`). $\square$

---

## 5. Exact $h$-Free Two-Step Factored Score Corrector on $\rho_{x,y}$

On the two-spin lift $\pi_{x,y}$ of row 2015, the first-order scalar gauge corrector failed pointwise at $\beta = 51/50$ for every multiplier $\lambda$ (`gap-gbntool-astra62.md` eq. (10)) because its residual had $g$-derivative cost $\frac{32}{9}\beta^4$ and total norm $b_0^2 \ge \frac{18}{5} > \frac{9}{4}$. On $\rho_{x,y}$, infinitesimal left vertex gauges annihilate $f \in C^\infty(M)^G$, $S(w)$, and $\langle y^h, w\rangle$ simultaneously, generating an $h$-free Casimir corrector hierarchy whose second step already breaks well below $\frac{9}{4}$ at $\beta = 51/50$.

### Theorem SCORE-2 (PROVED)
Assume all periods of $\Lambda$ satisfy $n_i \ge 4$. For each $z \in \Lambda$ and $a \in \{1,2,3\}$, let $X_{z,a}$ be the vector field on $M \times G$ generating $(w, h) \mapsto (g_{z,a}(t)\cdot w, g_{z,a}(t) h)$ with $(g_{z,a}(t))_u = \exp(t\tau_a)$ for $u = z$ and $\mathbf 1$ for $u \neq z$, and put $\Delta_{\mathrm{gauge}} := \sum_{z\in\Lambda}\sum_{a=1}^3 X_{z,a}^2$. At each vertex $z \in \Lambda$, orient the 6 incident edges $e \in E_z$ away from $z$ by setting $(x_e^{(z)}, w_e^{(z)}, v_e^{(z)}) := (x_e, w_e, v_e)$ if $z$ is the source of $e$ and $(\bar x_e, \bar w_e, \bar v_e)$ if $z$ is the target of $e$, and define the vertex star sums
$$
A_z(w) := \sum_{e \in E_z} w_e^{(z)}\,\overline{x_e^{(z)}}, \qquad
B_z(w, v) := \sum_{e \in E_z} w_e^{(z)}\,\overline{v_e^{(z)}} \qquad (v \in T_x M).
$$
1. For every $f \in C^\infty(M)^G$, $(x, y) \in M \times M$, and $v \in T_x M$ ($\langle x_e, v_e\rangle = 0$ for all $e \in E$),
   $$
   \operatorname{Cov}_{\bar\nu_{x,y}}(f, s_{x,v}) \;=\; \operatorname{Cov}_{\rho_{x,y}}\bigl(f,\, R_v^{(1)}(w)\bigr) \;=\; \operatorname{Cov}_{\rho_{x,y}}\bigl(f,\, R_v^{(2)}(w)\bigr),
   $$
   where both $R_v^{(1)}$ and $R_v^{(2)}$ are independent of $h$ ($\nabla_h R_v^{(k)} \equiv 0$), given by
   $$
   R_v^{(1)}(w) := \frac{\beta^2}{6}\sum_{z\in\Lambda}\sum_{a=1}^3 \bigl(X_{z,a}\langle x, w\rangle\bigr)\bigl(X_{z,a}\langle v, w\rangle\bigr) = \frac{\beta^2}{6}\sum_{z\in\Lambda}\bigl\langle \operatorname{Im} A_z(w),\, \operatorname{Im} B_z(w, v)\bigr\rangle,
   $$
   $$
   u^{(2)}(w) := \frac{\beta^2}{336}\sum_{e\in E}\langle x_e, w_e\rangle\langle v_e, w_e\rangle + \frac{\beta^2}{84}\sum_{z\in\Lambda}\bigl(2\langle A_z(w), B_z(w, v)\rangle - \operatorname{Re} A_z(w)\,\operatorname{Re} B_z(w, v)\bigr),
   $$
   $$
   R_v^{(2)}(w) := \beta\sum_{z\in\Lambda}\sum_{a=1}^3 \bigl(X_{z,a}\langle x, w\rangle\bigr)\bigl(X_{z,a} u^{(2)}(w)\bigr), \qquad \text{with } -\Delta_{\mathrm{gauge}} u^{(2)}(w) = R_v^{(1)}(w).
   $$
2. On row 2015's obstruction witness ($x = y = \mathbf 1$, $w_{z,\cdot} = (1, -1, 1)$, $v_{z,\cdot} = (-1)^{z_1+z_2+z_3}(1, -1, 0)i$), $|\nabla_w R_v^{(2)}(w)|^2 / |v|^2 = \frac{32}{147}\beta^6$; at $\beta = \frac{51}{50}$, this equals $\frac{5865429267}{23925781250} < \frac{1}{4} \ll \frac{9}{4}$.

**Proof.** Every quaternion identity below is proved universally in `agy-q3/GBNCarbon.lean` (`single_edge_quad` through `two_edge_casimir_8`, `score2_casimir_weights`, `score2_witness_51_50`).

*(1)* For each $z, a$, the flow $(g_{z,a}(t)\cdot w, g_{z,a}(t)h)$ preserves $\sigma\otimes dh$, $f \in C^\infty(M)^G$, $S(w)$, and $\langle y^h, w\rangle$, so $X_{z,a} f = 0$ and $X_{z,a} U_{x,y} = \beta X_{z,a}\langle x, w\rangle$. Hence for any $\psi \in C^\infty(M)$, integration by parts gives $\rho_{x,y}[f(w)(X_{z,a}\psi + \beta(X_{z,a}\langle x, w\rangle)\psi)] = 0$. Since each edge $e = (z_+, z_-)$ has $z_+ \neq z_-$ and $-\sum_{a=1}^3 X_{z_\pm, a}^2\langle v_e, w_e\rangle = 3\langle v_e, w_e\rangle$, we have $-\Delta_{\mathrm{gauge}}\langle v, w\rangle = 6\langle v, w\rangle$. Setting $\psi_{z,a}^{(1)} = \frac{\beta}{6} X_{z,a}\langle v, w\rangle$ cancels $\beta\langle v, w\rangle$ and gives $\operatorname{Cov}_\rho(f, \beta\langle v,w\rangle) = \operatorname{Cov}_\rho(f, R_v^{(1)})$.

To invert $-\Delta_{\mathrm{gauge}}$ on $R_v^{(1)}(w)$, expand $X_{z,a}\langle x, w\rangle = \sum_{e\in E_z}\langle x_e^{(z)}, \tau_a w_e^{(z)}\rangle = -\operatorname{Im}_a A_z(w)$ and $X_{z,a}\langle v, w\rangle = -\operatorname{Im}_a B_z(w, v)$ into diagonal ($e_1 = e_2$) and distinct-edge ($e_1 \neq e_2$) pairs:
- **Single-edge harmonic ($\lambda = 16$):** Since $|w_e| = 1$ and $\langle x_e, v_e\rangle = 0$ (`v \in T_x M`), `single_edge_quad` gives $\sum_{z\in\partial e}\sum_{a=1}^3 (X_{z,a}\langle x_e, w_e\rangle)(X_{z,a}\langle v_e, w_e\rangle) = -2\langle x_e, w_e\rangle\langle v_e, w_e\rangle =: -2 P_e(w_e)$, so $R_{v,\mathrm{diag}}^{(1)} = -\frac{\beta^2}{3}\sum_e P_e(w_e)$. By `single_edge_casimir_16`, $-\Delta_{\mathrm{gauge}} P_e = 16 P_e$, so $(-\Delta_{\mathrm{gauge}})^{-1} R_{v,\mathrm{diag}}^{(1)} = -\frac{\beta^2}{48}\sum_e P_e(w_e)$.
- **Two-edge star terms ($\lambda \in \{6, 14\}$):** Fix $z \in \Lambda$ and $e_1 \neq e_2$ in $E_z$. Because $n_i \ge 4$, the outer endpoints $u_1 \neq u_2$ of $e_1, e_2$ are distinct from $z$ and from each other, and each outer endpoint contributes $+3$ to $-\Delta_{\mathrm{gauge}}$ on functions bilinear in $(w_{e_1}, w_{e_2})$. At the middle vertex $z$, `two_edge_decomp` gives
  $$
  Q_{z, e_1, e_2}(w) := \sum_{a=1}^3 \bigl\langle x_1, \tau_a w_1\bigr\rangle\bigl\langle v_2, \tau_a w_2\bigr\rangle = T_0 - T_{\mathrm{prod}}, \qquad
  T_0 := \langle \bar x_1 v_2, \bar w_1 w_2\rangle,\;\; T_{\mathrm{prod}} := \langle x_1, w_1\rangle\langle v_2, w_2\rangle.
  $$
  By `two_edge_spin0_invariance`, $T_0$ is invariant under $(w_1, w_2) \mapsto (g w_1, g w_2)$ for $g \in S^3$, so $-\Delta_z T_0 = 0$ and $-\Delta_{\mathrm{gauge}} T_0 = (3 + 0 + 3)T_0 = 6 T_0$. By `two_edge_casimir_8`, $S_1 := T_{\mathrm{prod}} - \frac{1}{4} T_0$ satisfies $-\Delta_z S_1 = 8 S_1$, hence $-\Delta_{\mathrm{gauge}} S_1 = (3 + 8 + 3)S_1 = 14 S_1$. Writing $Q_{z, e_1, e_2} = \frac{3}{4} T_0 - S_1$ gives $(-\Delta_{\mathrm{gauge}})^{-1} Q_{z, e_1, e_2} = \frac{3/4}{6} T_0 - \frac{1}{14}(T_{\mathrm{prod}} - \frac{1}{4} T_0) = \frac{1}{7} T_0 - \frac{1}{14} T_{\mathrm{prod}}$.

Summing over $e_1 \neq e_2$ in $E_z$ by completing the full square $\sum_{e_1, e_2 \in E_z}$ and subtracting $e_1 = e_2$ (where $\langle \bar x_e v_e, \mathbf 1\rangle = \langle x_e, v_e\rangle = 0$ while $-T_{\mathrm{prod}}$ subtracts $-\sum_{e\in E_z} P_e$, adding $+2\sum_{e\in E} P_e$ across $\Lambda$), the diagonal coefficient becomes $(-\frac{1}{48} + \frac{2}{84})\beta^2 = +\frac{\beta^2}{336}$ and the star coefficient is $\frac{1}{6}\cdot\frac{1}{14}\beta^2 = \frac{\beta^2}{84}$, yielding the factored formula for $u^{(2)}(w)$. Setting $\psi_{z,a}^{(2)} := X_{z,a} u^{(2)}$ cancels $R_v^{(1)}$ and gives $R_v^{(2)}$.

*(2)* At $x = \mathbf 1$, $w_{z,j} = \tau_j \in \{1, -1, 1\}$, and $v_{z,j} = \epsilon_z c_j i$ ($\epsilon_z = (-1)^{z_1+z_2+z_3}$, $c = (1, -1, 0)$), we have $X_{z,a}\langle \mathbf 1, w\rangle = 0$ for all $z, a$, so by the product rule $d_w R_v^{(2)} = \beta\sum_{z,a} (d_w X_{z,a}\langle \mathbf 1, w\rangle)(X_{z,a} u^{(2)}(w))$. At $w = \tau$, $A_z = 2\mathbf 1$ and $B_z = -4\epsilon_z i$. On $u_{\mathrm{diag}}^{(2)}$, $X_{z,a}$ vanishes by $c_1 + c_2 = 0$; on $u_{\mathrm{fact}}^{(2)}$, $X_{z,2} u^{(2)} = X_{z,3} u^{(2)} = 0$, while for $a = 1$ the center vertex contributes $\frac{\beta^2}{84}(-8\epsilon_z)$ (`<A_z, B_z>` is invariant at $z$) and the 6 neighbours $z' \sim z$ ($\epsilon_{z'} = -\epsilon_z$, $2 A_{z'} - A_{z',0}\mathbf 1 = 2\mathbf 1$) contribute $\frac{\beta^2}{84}(-8\epsilon_z)$, giving $X_{z,1} u^{(2)}(w) = -\frac{4}{21}\beta^2\epsilon_z$. Along each edge $e = (z, z+e_j)$ in frame direction $i$, $d_{e,1} X_{z,1}\langle \mathbf 1, w\rangle = -\tau_j$ and $d_{e,1} X_{z+e_j, 1}\langle \mathbf 1, w\rangle = +\tau_j$, giving edge derivative $\frac{8}{21}\beta^3\tau_j\epsilon_z$ on all 3 edges per site ($b = 2, 3$ give $0$). Thus $|\nabla_w R_v^{(2)}|^2 = 3N(\frac{8}{21})^2\beta^6 = \frac{64}{147}N\beta^6$; dividing by $|v|^2 = 2N$ gives $\frac{32}{147}\beta^6$, which at $\beta = \frac{51}{50}$ is $< \frac{1}{4}$ (`score2_witness_51_50`). $\square$

---

## 6. Two Sharp Obstructions Above 1011/1000

### Proposition SHEARER-OBS (PROVED — Closure of Check 2020 Open Question on Clique-Aware Polymer Criteria)
Check 2020 (`library/gap-obstructions-check-opus.md` L423) noted that row 2014's Kotecký–Preiss refutation left open whether clique-aware polymer criteria (Fernández–Procacci, Bissacot–Fernández–Procacci, or Shearer's exact hard-core criterion) converge on the vertex-incompatible connected-bond polymer gas of $L(x, w) = k(x, w)/\phi(\beta)^{|E|}$ at $\beta \ge 1011/1000$. They do **not**: for every $\beta \ge 1011/1000$, at $x = w = \mathbf 1$ and all sufficiently large even periods $n_1 = n_2 = n_3 = 2L$, Shearer's exact alternating-subgraph condition — and hence every sufficient condition for non-vanishing of the hard-core partition function in the disk $|z_\Gamma| \le \zeta_\Gamma(\mathbf 1, \mathbf 1)$, including KP, FP, and BFP — **fails**, even when restricted to simple-cycle polymers alone.

**Proof.** In the connected-bond expansion $L(x, w) = \sum_{\{\Gamma_1,\dots,\Gamma_m\}\text{ vertex-disjoint}} \prod_{j=1}^m \zeta_{\Gamma_j}(x, w)$ (row 2014 §§3–4, check 2020), restricting to simple cycles $C \subset E$ defines a finite hard-core polymer graph $\mathcal G_\Lambda$ whose vertices are simple cycles $C$ and whose edges join pairs $(C, C')$ sharing at least one lattice site. By Shearer (1985) / Scott–Sokal (2005, Theorem 2.10), the exact radius of non-vanishing of the hard-core partition function $\Xi_{\mathcal G_\Lambda}(z) = \sum_{I \text{ independent}} \prod_{C\in I} z_C$ on the polydisk $\{|z_C| \le w_C\}$ is characterized by $\Xi_{\mathcal G_\Lambda}(-w) > 0$ for all induced subgraphs, which is monotone under passing to any induced subgraph $\mathcal H \subset \mathcal G_\Lambda$ ($\Xi_{\mathcal G_\Lambda}(-w) > 0$ on all induced subgraphs implies $\Xi_{\mathcal H}(-w) > 0$). Fix the origin $0 \in \Lambda$ and take the induced subgraph $\mathcal C_0 := \{C : 0 \in V(C)\}$. Because every pair of cycles in $\mathcal C_0$ shares site $0$, $\mathcal C_0$ is a **complete clique**, whose only independent sets are $\emptyset$ and singletons $\{C\}$. Thus
$$
\Xi_{\mathcal C_0}(-w) \;=\; 1 - \sum_{C \ni 0} w_C.
$$
At $x = w = \mathbf 1$, the single-link fundamental character ratio $r(\beta) = I_2(\beta)/I_1(\beta)$ is strictly increasing in $\beta$; at $\beta_c = 1011/1000$, five-term Bessel truncation (`shearer_obstruction_1011_1000`) gives $r(1011/1000) > \frac{8}{33}$. For every simple cycle $C$ of length $|C|$, the Peter–Weyl character expansion of $e^{\beta\operatorname{Re}(g_z g_{z'}^{-1})}/\phi(\beta) = 1 + \sum_{j \ge 1/2} (2j+1) r_{2j}(\beta)\chi_j(g_z g_{z'}^{-1})$ integrates termwise by orthogonality around $C$ to $\zeta_C(\mathbf 1, \mathbf 1) = \sum_{j \ge 1/2} (2j+1) r_{2j}(\beta)^{|C|} \ge 4\,r(\beta)^{|C|} > 4(8/33)^{|C|}$. By row 2015 eq. (6) (`cap32_growth` / `shearer_obstruction_1011_1000`), on even side $2L \ge 2k$ ($k$ even), the number $N_{2k}$ of simple cycles through $0$ advancing once per horizontal slice of $2k$ slices satisfies $N_{2k}(8/33)^{2k} \ge c_0 (1001/1000)^{2k}$ with $c_0 > 0$. Choosing $k$ large enough gives $\sum_{C\ni 0} |\zeta_C(\mathbf 1, \mathbf 1)| > 1$, so $\Xi_{\mathcal C_0}(-|\zeta|) < 0$, refuting Shearer (and a fortiori BFP, FP, and KP) for all $\beta \ge 1011/1000$. $\square$

### Proposition SADDLE-OBS (PROVED — Zero-Field Spin-Wave Saddle Obstruction to 1-Spectator Local Bochner–Stein)
On any torus $\Lambda$ with all three periods divisible by $4$, consider $x = y = w = \mathbf 1$ and the $90^\circ$ three-axis relative-frame twist $h_z^* := \exp\bigl(\frac{\pi}{2}(z_1 + z_2 + z_3)\tau_1\bigr) \in \mathrm{SU}(2)$. In `Theorem SUPER-BOCHNER` on $\rho_{\mathbf 1, \mathbf 1}$ (for any metric scale $\eta > 0$), even if every spin–spin pair $(h_z, h_{z'})$ uses the **exact** tilted-$S^3$ Stein solution on its middle link $w_e$ ($\theta_{gg} = 1$, replacing $\langle B, w_e\rangle$ by its exact conditional mean $\mathbb E_{\mu_{F_e}}[\langle B, w_e\rangle]$) and even if the squared spectator penalty $\sum |W\tilde\alpha|^2$ is dropped completely:
1. At every site $z \in \Lambda$, the conditional tilt on $h_z$ vanishes identically ($F_{h_z}(w, h_{\neq z}^*) = \mathbf 0$), so the exact conditional gap of $\mathcal L_{h_z}$ is $\lambda_1(0) = 3$.
2. On every edge $e = (z, z+e_m)$, $h_z^* y_e (h_{z+e_m}^*)^{-1} = -\tau_1$, so $F_{w_e} = \beta(5\mathbf 1 - \tau_1)$ has $|F_{w_e}|^2 = 26\beta^2$.
3. Testing $\tilde\alpha_w = 0$ and the periodic unit spin-wave field $\xi_z := v_z h_z^* \in T_{h_z^*} S^3$ (normalized by $N^{-1/2}$), where for $s_z := z_1 + z_2 + z_3 \pmod 4$ we set $v_z := (-1)^{s_z}\bigl(\cos(\frac{\pi}{2}s_z)\tau_2 - \sin(\frac{\pi}{2}s_z)\tau_3\bigr) \in \{\pm\tau_2, \pm\tau_3\}$, the normalized quadratic form satisfies
   $$
   \frac{\langle \tilde\alpha, B_{\mathrm{tot}}\tilde\alpha\rangle}{\eta} \;\le\; 3 - 6\beta\,\mathbb E_{\mu_{F_{w_e}}}[\operatorname{Re} w_e] \;=\; 3 - 15\beta^2\,\frac{S_2(13\beta^2/2)}{S_1(13\beta^2/2)} \;<\; \begin{cases} -\frac{1}{20} < 0 & \text{at } \beta = \frac{4}{5}, \\[4pt] -\frac{11}{10} < 0 & \text{at } \beta = \frac{51}{50}, \end{cases}
   $$
   where $S_n(x) := \sum_{k=0}^\infty \frac{x^k}{k!(n+k)!} = (x^{1/2})^{-n} I_n(2 x^{1/2})$.

**Proof.** Along each axis $m \in \{1,2,3\}$, $h_{z+e_m}^* + h_{z-e_m}^* = (\tau_1 - \tau_1)h_z^* = 0$; since $w_e = y_e = \mathbf 1$, summing over the 6 neighbours gives $F_{h_z} = \mathbf 0$, proving (1). On $e = (z, z+e_m)$, the 4 spatial plaquette staples equal $+\mathbf 1$, $x_e = +\mathbf 1$, and $h_z^*(h_{z+e_m}^*)^{-1} = -\tau_1$, giving $F_{w_e} = \beta(5\mathbf 1 - \tau_1)$ and (2). For (3), $v_z$ is well-defined on $\Lambda$ since $4 \mid n_m$, with $(v_0, v_1, v_2, v_3) = (\tau_2, \tau_3, -\tau_2, -\tau_3)$. Along $h_u(t_u) = \exp(t_u v_u) h_u^*$, for every edge $e = (z, z+e_m)$ ($s_{z+e_m} \equiv s_z + 1 \pmod 4$) we have $\partial_{t_z}\partial_{t_{z+e_m}}\big|_0 \bigl(h_z(t_z) h_{z+e_m}(t_{z+e_m})^{-1}\bigr) = v_z(-\tau_1)(-v_{z+e_m}) = +\mathbf 1$ across all four residues $s_z \in \{0,1,2,3\}$ ($\tau_2\tau_1\tau_3 = \tau_3\tau_1(-\tau_2) = (-\tau_2)\tau_1(-\tau_3) = (-\tau_3)\tau_1\tau_2 = +\mathbf 1$). Because $\tilde\alpha_w = 0$, all link and link–spin off-diagonal blocks vanish, while $-\operatorname{Hess}_{h_z, h_{z+e_m}} U_{\mathbf 1,\mathbf 1}(\xi_z, \xi_{z+e_m}) = -\beta\operatorname{Re} w_e$ on every edge. Replacing $\operatorname{Re} w_e$ by its conditional mean under $\mu_{F_{w_e}}$ ($\kappa = \beta\sqrt{26}$) gives $\mathbb E_{\mu_{F_{w_e}}}[\operatorname{Re} w_e] = 5\beta\,\frac{I_2(\kappa)}{\kappa I_1(\kappa)} = \frac{5}{2}\beta\,\frac{S_2(13\beta^2/2)}{S_1(13\beta^2/2)}$. Summing over all $3N$ edges ($2\cdot 3N / N = 6$ per site) gives $3 - 15\beta^2\,\frac{S_2(13\beta^2/2)}{S_1(13\beta^2/2)}$, and kernel-reducible Bessel truncation (`saddle_obstruction_4_5`, `saddle_obstruction_51_50`) yields $< -\frac{1}{20}$ at $\beta = \frac{4}{5}$ and $< -\frac{11}{10}$ at $\beta = \frac{51}{50}$. $\square$

*(Structural diagnosis — ARGUED.)* At $h^*$, `Proposition SADDLE-OBS` fails only because 1-spectator Stein holds the 4 spatial plaquette staples on $w_e$ at worst-case $+\mathbf 1$ ($F_{w_e} = \beta(5 - \tau_1)$); peeling the three links of each plaquette staple by multi-round Stein ($R \ge 2$ in row 2015's template) shrinks the staple contribution by $\approx r^3$, reducing $6\beta\mathbb E[\operatorname{Re} w_e]$ from $4.38$ to $\approx 1.9 < 3$. Carrying out a certified multi-round SOS bound up to $51/50$ remains open.

---

## 7. Verification, Lean Replay File, and Summary

- **Reproducible exact verification (`agy-q3/verify_gbn_carbon.py`):** Ran under isolated Python (`VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -I agy-q3/verify_gbn_carbon.py`) in `< 0.1s` using exact `int` and `fractions.Fraction` arithmetic only (zero floats). All 6 verification suites passed.
- **Lean 4.36.0 replay file (`agy-q3/GBNCarbon.lean`):** Written with `import Init` only and zero `native_decide` (16 universal commutative-ring polynomial and quaternion Casimir theorems via `grind`, plus 8 closed rational and truncated-Bessel theorems via `decide +kernel`, with `#print axioms` on all 24 theorems). Lean is not installed on this worker; replay on Lean 4.36.0 belongs to the lead, so the file is not called Lean-checked here.

| Statement | Scope | Label |
|---|---|---|
| Hypothesis (a) of Theorem G-BN at a rational $\beta_1 > 1011/1000$ | Uniform in $\Lambda$ | **OPEN** (not proved, not refuted) |
| `Proposition FRAME-RED`: $4N$-sphere law $\rho_{x,y}$ with 1-body score $\beta\langle v, w\rangle$ | All $\Lambda, \beta, (x,y)$ | **PROVED** (author only; normalizer step also row 2009 §6) |
| `Lemma S3-TILT-GAP` & `Theorem SUPER-BOCHNER`: first-principles tilted-$S^3$ gap $\ge 3$ and symmetrized spectator Bochner inequality | Even periods $n_i \ge 4$ | **PROVED** (author only; zero Bakry–Émery citation) |
| `Theorem CURL-STEIN`: singularity-free rational curl-Stein field $V^{(2)}$ with polynomial divergence and SOS bound $\|S_{\mathrm{op}}^{(2)}\|_{\mathrm{op}} \le 17/50$ | All $q \in S^3, F \in \mathbb R^4$ | **PROVED** (author only) |
| `Theorem GAP-RHO`: uniform bridge spectral gap $\gamma_{x,y}^{\mathrm{inv}}(\beta) \ge \gamma_\rho(\beta) > 3/20 > 0$ | All $\beta \in (0, 19/50]$, even $n_i \ge 4$ | **PROVED** (author only) |
| `Theorem GBN-UNIF`: uniform Hypothesis (a) $\bar a_G(\beta) < 850/1731 < 1/2$ (extending row 2011's $\beta < 1/11$ by $3.74\times$) | All $\beta \in (0, 17/50]$, even $n_i \ge 4$ | **PROVED** (author only; below $0.4838$ band floor) |
| `Theorem SCORE-2`: exact Casimir inverse $u^{(2)}(w)$ ($\lambda \in \{6,14,16\}$) and resolution of row 2015 witness ($\frac{32}{147}\beta^6 < \frac14$ at $51/50$) | Even periods $n_i \ge 4$ | **PROVED** (author only) |
| `Proposition SHEARER-OBS`: refutation of Shearer, BFP, FP, and KP on simple-cycle polymers of $L(x,w)$ for $\beta \ge 1011/1000$ (closes Check 2020 L423) | Large even tori, $\beta \ge 1011/1000$ | **PROVED** (author only; uses row 2015 (6) walk count) |
| `Proposition SADDLE-OBS`: $90^\circ$ three-axis frame-twist saddle refuting 1-spectator Bochner–Stein at $\beta = 4/5$ and $\beta = 51/50$ ($< -11/10$) | Periods divisible by $4$ | **PROVED** (author only) |

RESULT: Hypothesis (a) of Theorem G-BN at a rational beta_1 > 1011/1000 remains OPEN; the 4D SU(2) lower band endpoint is unchanged (0.4838 checked; 0.4920 in row 2016 under check). PROVED (author only, exact rational verification in `agy-q3/verify_gbn_carbon.py` and pending Lean 4.36.0 replay in `agy-q3/GBNCarbon.lean`): (1) a first-principles $4N$-sphere `Super-Bochner` + singularity-free degree-2 rational curl-Stein theorem proving uniform bridge gap $\gamma_{x,y}^{\mathrm{inv}}(\beta) > 3/20$ for all $\beta \le 19/50$ and uniform Hypothesis (a) ($\bar a_G(\beta) < 850/1731 < 1/2$) on all even tori ($n_i \ge 4$) for all $\beta \le 17/50 = 0.3400$, extending row 2011's volume-uniform baseline $\beta < 1/11$ by $3.74\times$ without external curvature citations; (2) an exact $h$-free two-step Casimir score corrector $R_v^{(2)}(w)$ ($\lambda \in \{6,14,16\}$) reducing row 2015's obstruction witness at $\beta = 51/50$ from $\ge 18/5$ to $(32/147)(51/50)^6 < 1/4$; (3) refutation of Shearer, BFP, and FP simple-cycle polymer criteria for all $\beta \ge 1011/1000$ (closing Check 2020's open question) and an exact zero-field spin-wave saddle obstruction ($< -11/10$ at $51/50$) to 1-spectator local Bochner–Stein.
