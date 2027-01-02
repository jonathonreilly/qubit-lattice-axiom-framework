# Pushing the 4D SU(2) Wilson Strong-Coupling Edge to 219/500 via Joint Plaquette Sub-Blocking

- **Task:** FINISH row 1840 (`gap-strong-edge-neon`, restart after quota stop).
- **Author:** Gemini 4 Neon xhigh (laptop agy). Single-model author proof; not independently checked or audited.
- **Pinned commit:** `97d13a91d` (`git log -1 --format=%h`).
- **Action normalization (crux card):** $S(U) = \beta \sum_p (1 - \frac{1}{2}\operatorname{tr} U_p)$, plaquette weight $\exp(\beta\langle U_p, I\rangle)$ in the unit-sphere inner product on $SU(2) \cong S^3 \subset \mathbb{R}^4$, chord metric $|U - U'| = \sqrt{2 - \operatorname{tr}(U^* U')}$.
- **Claim labels:** `PROVED` (complete proof written in full here, or exact rational verification in `python3 -I` with `fractions.Fraction` and `math.isqrt`), `CITED` (exact file or published reference; `UNVERIFIED` if uncertain), `ARGUED` (judgement, not a proof), `GUESSED`.
- **Headline result (`PROVED`):** The proved strong-coupling edge for four-dimensional $SU(2)$ Wilson lattice gauge theory moves from $\beta_s = (\sqrt{37}-5)/3 \approx 0.36092$ (`library/gap-blockcrit-opus.md`, row 836, check 841) to the exact rational
  $$\beta_{\text{new}} \;=\; \frac{219}{500} \;=\; 0.438.$$
  This beats row 836 by $+0.07708$ ($+21.36\%$), beats the loop-equation connected-decay edge $69/250 = 0.276$ (rows 1714/1725) by $+0.162$ ($+58.70\%$), and beats row 836's entire unproved single-link guide table ($4\times 4$: $0.42143$; single-link saturation $\approx 0.4235$).

---

## 1. Target, Phase 1 Framing, and the New Method

### 1.1 The Purity Target and the Strong-Coupling Gap

The campaign target is `(PUR-io)` (`library/gap-purity-crux-card.md`, `CITED`): along the weak-coupling RG trajectory $\beta_K$, for a fixed $\ell \in 1024\mathbb{N}_+$ and infinitely many $K$, every periodic spatial cube $\Gamma$ of side $N = \ell L^K$ satisfies $\operatorname{purity}(\Gamma, \beta_K, N/512) \ge 457/625$. In `lean/gapchain/GapChain/Purity.lean` lines 25–28 (`CITED`),
$$\operatorname{purity}(\Gamma, \beta, u) \;=\; \frac{\operatorname{tr}(P_0 T_\beta^{2u})}{\operatorname{tr}(P_0 T_\beta^u)^2},$$
where $T_\beta$ is the Wilson transfer operator and $P_0$ projects onto the zero-electric-flux (neutral) sector. By `library/gap-band-ledger-opus.md` (row 1839, `CITED`), the proved strong edge for the bare-Wilson seed and uniform mass gap sits at $\beta_s = (\sqrt{37}-5)/3 \approx 0.36092$ (row 836, check 841), while connected decay via loop equations holds at $\beta \le 69/250 = 0.276$ (rows 1714/1725).

### 1.2 Why Single-Link Vertex Blocks Saturate Near 0.4235

In row 836 (`library/gap-blockcrit-opus.md`, `CITED`), a vertex block $B(Q_0)$ uses an event-adapted admissible gauge-fixing forest $F_b$ (Lemma F) and bounds the conditional response of the gauge-fixed block by single-link Dobrushin updates (`Lemma GF`), assigning worst-case price $x = \beta/4$ per shared plaquette (Corollary V1 of `library/gap-vmf-lip.md`, row 785/790, `CITED`). Even on large flat squares $Q_{L\times L}$, internal links share up to $6$ plaquettes with other free links, so the single-link Neumann series $(I - C^F)^{-1}$ saturates near $\beta \approx 0.4235$ (`ARGUED`, consistent with row 836 §6.1's `GUIDE` table: $3\times 3$ gives $0.41789$, $4\times 4$ gives $0.42143$, and Proposition CEIL proves no single-link vertex block can reach $0.775$).

### 1.3 New Method: Joint Plaquette Sub-Blocking with Stationary Lyapunov Certificates (`PROVED` below)

We keep the exact gauge-invariant vertex-block reduction of row 836 (`Lemma F` + `Theorem R`), but we replace single-link updates inside the gauge-fixed block $B(Q_0) \setminus F_b$ by a **disjoint partition $\mathcal{P}_b$ into 1-link, 2-link, and 3-link plaquette sub-blocks** (`Lemma GF2`).

1. **Why this breaks the single-link ceiling:** When two or three free links of $B(Q_0)\setminus F_b$ lie on the same plaquette $p$, updating them **jointly** absorbs the plaquette coupling $p$ inside the sub-block kernel instead of paying the single-link feedback loop between them. At the same time, every link $u$ outside $p$ has at most $5$ remaining staples ($|F_u| \le 5\beta$ in 4D), and integrating out the partner links in $p$ yields an exact marginal on $U_1$ whose sensitivity to the remaining plaquette staple $W$ is suppressed by $O(\beta u_{1/2}(5\beta))$ rather than $\beta/4$.
2. **Exact chord-path and true-joint discipline:** Theorem V (`library/gap-vmf-lip.md` lines 59–190, `CITED`) holds for **chord-1-Lipschitz** functions on $S^3$ (it fails for geodesic-1-Lipschitz functions). Therefore, every sub-block sensitivity bound here uses the **chord metric** $|U - U'|$ and differentiates along the **straight-line chord** $W(t) = (1-t)W + tW' \in \overline{B^4}$ (length $|W - W'|$, zero $\pi/2$ distortion). Furthermore, marginal sensitivity bounds alone do not construct a valid joint coupling; we construct **true joint disintegration couplings** (`Lemma 2L-J` and `Lemma 3L-J`) via Kantorovich–Rubinstein duality, the Law of Total Covariance, and convexity of $s \mapsto a(\sqrt{s})$.
3. **Self-contained vMF Poincaré inequality:** Our covariance perturbation step requires $\operatorname{Var}_{\mu_F}(\phi) \le 1/3$ for chord-1-Lipschitz $\phi$ on $S^3$ (and $\le 1$ on $S^1$), uniformly for all $F$. We prove the exact sharp Poincaré inequalities $\lambda_1(\mu_F) \ge 3$ on $S^3$ and $\lambda_1(\mu_F) \ge 1$ on $S^1$ directly in 12 lines (`Lemma V-Var`).
4. **Zero `4L` sub-blocks needed:** On every $L\times L$ block certified here ($L \in \{1, 3, 4, 6, 7, 8\}$), every orbit uses only `1L`, `2L`, and `3L` sub-blocks (`4L = 0` asserted on every orbit).

- **U(1) twin (`PROVED` in §6.1):** The same 1-link + 2-link joint sub-blocking applies on $S^1$ and certifies 4D compact $U(1)$ on $Q_{4\times 4}$ for all $\beta \in [0, 53/250 = 0.212]$ ($\alpha \le 5069132529/5200000000 < 1$). It fails in the weak 4D $U(1)$ Coulomb phase by Theorem U (`library/gap-blockcrit-opus.md` §7, `CITED`).
- **5D SU(2) reading (`PROVED` in §6.2):** In 5D each link lies in $8$ plaquettes ($|F_u| \le 7\beta$ off $p$). The same method certifies 5D $SU(2)$ on $Q_{4\times 4}$ for all $\beta \in [0, 3/10 = 0.300]$ ($\alpha \le 162670588089/170000000000 < 1$), strictly below 4D's $219/500$.
- **K7 reading (`PROVED` in §6.3):** For the mixed fundamental-adjoint action (`library/ladders/README.md`, `CITED`) at $\beta_A > 0$, single-link laws are non-vMF, and at $(\beta_F, \beta_A) = (0, 9/10)$ with $6$ aligned staples, $\operatorname{Var}(h_1) = \mathbb{E}[h_1^2] \ge 763931/1000000 > 3/4 = 3\cdot(1/4)$, refuting Theorem V by more than a factor of $3$.

---

## 2. Elementary Bessel, Neumann, and vMF Poincaré Toolkit

Throughout, $I_\nu(r) = \sum_{k=0}^\infty \frac{(r/2)^{2k+\nu}}{k!(k+\nu)!}$ is the modified Bessel function ($\nu \in \mathbb{Z}_{\ge 0}$). On $S^3$, the von Mises–Fisher (vMF) measure is $d\mu_F(h) = z(|F|)^{-1} e^{\langle F, h\rangle} d\sigma(h)$ with
$$z(r) := \frac{2 I_1(r)}{r}, \qquad \psi(r) := \log z(r), \qquad a(r) := \frac{z'(r)}{r z(r)} = \frac{I_2(r)}{r I_1(r)}, \qquad u_{n/2}(r) := \frac{I_{n+1}(r)}{I_1(r)} \;\; (n \ge 0),$$
with continuous limits $z(0)=1$, $\psi(0)=0$, $a(0)=1/4$, $u_0(r)=1$, $u_{n/2}(0)=0$ ($n \ge 1$). Note $\psi'(r) = u_{1/2}(r) = r a(r)$. On $S^1$, the twins are $z_{S^1}(r) = I_0(r)$, $\psi_{S^1}(r) = \log I_0(r)$, $a_{S^1}(r) = \frac{I_1(r)}{r I_0(r)}$ ($a_{S^1}(0)=1/2$), and $u_1^{S^1}(r) = I_1(r)/I_0(r)$.

### Lemma B (Neumann–Bessel Inequalities, `PROVED`)

For all $r > 0$ and all integers $n \ge 1$:
1. **Strict monotonicity and concavity:** $a'(r) < 0$, so $r \mapsto a(r)$ is strictly decreasing on $[0, \infty)$ and $c \mapsto \psi(\sqrt{r_2^2 + \tilde\beta^2 + 2 r_2 \tilde\beta c})$ is strictly concave on $[-1, 1]$ for all $r_2, \tilde\beta > 0$.
2. **Exact curvature bound and convexity of $a(\sqrt{s})$:** The function $r \mapsto \frac{-a'(r)}{r} = \frac{r^2 a(r)^2 + 4 a(r) - 1}{r^2}$ is positive, strictly decreasing on $(0, \infty)$, and bounded above by $\frac{1}{48}$. Consequently $s \mapsto a(\sqrt{s})$ is strictly convex on $[0, \infty)$. On $S^1$, $r \mapsto \frac{-a'_{S^1}(r)}{r} = \frac{r^2 a_{S^1}(r)^2 + 2 a_{S^1}(r) - 1}{r^2}$ is positive, strictly decreasing on $(0, \infty)$, and bounded above by $\frac{1}{8}$, so $s \mapsto a_{S^1}(\sqrt{s})$ is strictly convex on $[0, \infty)$.
3. **Character-ratio monotonicity:** $u'_{n/2}(r) > 0$.
4. **Upper bounds on character ratios and derivatives:** $u_{n/2}(r) \le \frac{(r/2)^n}{(n+1)!}$, $u'_{n/2}(r) < \frac{n}{r} u_{n/2}(r)$, and $0 < -\frac{d}{dr}\!\left(\frac{u_1(r)}{r^2}\right) \le \frac{r}{192}$.
5. **Quadratic-to-linear ratio:** $q(r) := \frac{u_1(r)}{u_{1/2}(r)^2} = \frac{I_1(r) I_3(r)}{I_2(r)^2}$ is strictly increasing on $(0, \infty)$ with $\frac{2}{3} < q(r) < 1$.

*Proof.* All five parts follow from **Neumann's product formula**: for $\nu, \mu \in \mathbb{Z}_{\ge 0}$,
$$I_\nu(r) I_\mu(r) \;=\; \sum_{m=0}^\infty F(\nu, \mu, m)\, (r/2)^{2m+\nu+\mu}, \qquad F(\nu, \mu, m) := \frac{(2m+\nu+\mu)!}{m!(m+\nu)!(m+\mu)!(m+\nu+\mu)!}.$$
Proof of Neumann's formula: the Cauchy product gives coefficient $\sum_{j=0}^m \frac{1}{j!(j+\nu)!(m-j)!(m-j+\mu)!} = \frac{1}{m!(m+\nu+\mu)!}\sum_{j=0}^m \binom{m}{j}\binom{m+\nu+\mu}{j+\nu} = F(\nu,\mu,m)$ by Chu–Vandermonde. We also use the two-line **positive-series ratio lemma**: if $A(x)=\sum_{m\ge 0} a_m x^m$ and $B(x)=\sum_{m\ge 0} b_m x^m$ have $a_m, b_m > 0$ and $a_m/b_m$ is strictly decreasing (resp. increasing) in $m$, then $A(x)/B(x)$ is strictly decreasing (resp. increasing) on $(0, \infty)$, because $(A'B - AB')(x) = \sum_{m>k} (m-k)(a_m b_k - a_k b_m) x^{m+k-1}$ has every term negative (resp. positive).

- **(1) & (2):** Bessel identities $r I'_1 = r I_2 + I_1$ and $r I'_2 = r I_1 - 2 I_2$ give
  $$a'(r) \;=\; \frac{1 - 4a(r) - r^2 a(r)^2}{r} \;=\; -\frac{I_2^2 + \frac{4}{r} I_1 I_2 - I_1^2}{r I_1^2}.$$
  Using $\frac{4}{r} I_1 I_2 = \frac{2}{r/2} I_1 I_2$, the coefficient of $(r/2)^{2m+2}$ in $I_2^2 + \frac{4}{r} I_1 I_2 - I_1^2$ (for $m \ge 0$, setting $F(2,2,-1)=0$) is
  $$F(2,2,m-1) + 2 F(1,2,m) - F(1,1,m) \;=\; \frac{m}{m+2} \frac{(2m+2)!}{m!(m+1)!(m+1)!(m+3)!},$$
  which vanishes at $m=0$ and is strictly positive for all $m \ge 1$. This proves $a'(r) < 0$. Writing $s(c) = r_2^2 + \tilde\beta^2 + 2r_2\tilde\beta c$, we have $\frac{d^2}{ds^2}\psi(\sqrt{s}) = \frac{a'(\sqrt{s})}{4\sqrt{s}} < 0$, proving strict concavity in $c$. Moreover, $\frac{-a'(r)}{r} = \frac{I_2^2 + \frac{4}{r}I_1 I_2 - I_1^2}{4 (r/2)^2 I_1^2}$. For every $m \ge 1$, dividing the $(r/2)^{2m+2}$ coefficient $F_{\text{num}}(m) := \frac{m}{m+2}\frac{(2m+2)!}{m!(m+1)!(m+1)!(m+3)!}$ of the numerator by the matching coefficient $4 F(1,1,m-1) = \frac{4 (2m)!}{(m-1)! m! m! (m+1)!}$ of $4(r/2)^2 I_1^2$ yields
  $$\frac{F_{\text{num}}(m)}{4 F(1,1,m-1)} \;=\; \frac{2m+1}{2(m+1)(m+2)^2(m+3)} \qquad (m \ge 1).$$
  At $m=1$ this equals $\frac{3}{2\cdot 2\cdot 9\cdot 4} = \frac{1}{48}$. Since $\frac{R_{m+1}}{R_m} = \frac{(2m+3)(m+1)(m+2)}{(2m+1)(m+3)(m+4)} < 1$ for all $m \ge 1$ (because $(2m+3)(m^2+3m+2) = 2m^3+9m^2+13m+6 < 2m^3+15m^2+31m+12 = (2m+1)(m^2+7m+12)$), the positive-series ratio lemma implies $\frac{-a'(r)}{r}$ is strictly decreasing on $(0, \infty)$ with supremum $\frac{1}{48}$. Since $\frac{d}{ds}a(\sqrt{s}) = -\frac{1}{2}\frac{-a'(\sqrt{s})}{\sqrt{s}}$ is strictly increasing in $s$, $s \mapsto a(\sqrt{s})$ is strictly convex. For $S^1$, $I'_0 = I_1$ and $r I'_1 = r I_0 - I_1$ give $\frac{-a'_{S^1}(r)}{r} = \frac{I_1^2 + \frac{2}{r} I_0 I_1 - I_0^2}{4(r/2)^2 I_0^2}$. The $(r/2)^{2m}$ coefficient of $I_1^2 + \frac{2}{r} I_0 I_1 - I_0^2$ vanishes at $m = 0$, and for $m \ge 1$ equals
  $$F(1,1,m-1) + F(0,1,m) - F(0,0,m) \;=\; \frac{m}{m+1}\frac{(2m)!}{m!^3 (m+1)!}, \qquad \frac{\text{num}(m)}{4 F(0,0,m-1)} \;=\; \frac{2m-1}{2 m (m+1)^2} \qquad (m \ge 1),$$
  which equals $\frac{1}{8}$ at $m=1$ and is strictly decreasing in $m \ge 1$ ($\frac{(2m+1)m(m+1)^2}{(2m-1)(m+1)(m+2)^2} = \frac{2m^3+3m^2+m}{2m^3+7m^2+4m-4} < 1$ for all $m \ge 1$). Thus $\frac{-a'_{S^1}(r)}{r}$ is strictly decreasing with supremum $\frac{1}{8}$, and $s \mapsto a_{S^1}(\sqrt{s})$ is strictly convex.
- **(3):** Using $2 I'_k = I_{k-1} + I_{k+1}$, we have $2(I'_{n+1} I_1 - I_{n+1} I'_1) = (I_n I_1 - I_{n+1} I_0) + (I_{n+2} I_1 - I_{n+1} I_2)$. In Neumann's expansion, the $(r/2)^{2m+n+1}$ coefficient is
  $$F(n,1,m) - F(n+1,0,m) + F(n+2,1,m-1) - F(n+1,2,m-1) \;=\; n(n+2)\frac{(2m+n+1)!}{m!(m+1)!(m+n+1)!(m+n+2)!} \;>\; 0$$
  for all $m \ge 0, n \ge 1$. Hence $u'_{n/2}(r) > 0$.
- **(4):** Termwise, $\frac{1}{k!(k+n+1)!} = \frac{(k+1)!}{(k+n+1)!}\frac{1}{k!(k+1)!} \le \frac{1}{(n+1)!}\frac{1}{k!(k+1)!}$, giving $I_{n+1}(r) \le \frac{(r/2)^n}{(n+1)!} I_1(r)$. Next, $u'_{n/2} = \frac{n}{r} u_{n/2} + \frac{I_{n+2} I_1 - I_{n+1} I_2}{I_1^2}$ (from $r I'_{k} = r I_{k+1} + k I_k$), and $F(n+2,1,m)/F(n+1,2,m) = \frac{m+2}{m+n+2} < 1$, so $I_{n+2} I_1 < I_{n+1} I_2$ and $u'_{n/2}(r) < \frac{n}{r} u_{n/2}(r)$. Finally, for $n=2$, differentiating $I_3/(r^2 I_1)$ with $r I'_1 = r I_2 + I_1$ and $r I'_3 = r I_4 + 3 I_3$ gives
  $$-\frac{d}{dr}\!\left(\frac{u_1(r)}{r^2}\right) \;=\; \frac{I_2(r) I_3(r) - I_1(r) I_4(r)}{r^2 I_1(r)^2}.$$
  The $m$-th Neumann coefficient of $I_2 I_3 - I_1 I_4$ is $F(2,3,m) - F(1,4,m) = \frac{2(2m+5)!}{m!(m+2)!(m+4)!(m+5)!} > 0$, and its ratio to the $m$-th coefficient of $r^3 I_1^2 = 8(r/2)^3 I_1^2$ is $\frac{(2m+3)(2m+4)(2m+5)}{4(m+2)^2(m+3)^2(m+4)^2(m+5)}$, which equals $\frac{1}{192}$ at $m=0$ and is strictly decreasing in $m \ge 0$. Thus $0 < -\frac{d}{dr}(u_1(r)/r^2) \le \frac{r}{192}$.
- **(5):** $F(1,3,m)/F(2,2,m) = \frac{m+2}{m+3}$ is strictly increasing in $m \ge 0$ from $\frac{2}{3}$ to $1$. By the positive-series ratio lemma, $q(r) = (I_1 I_3)/(I_2^2)$ is strictly increasing on $(0, \infty)$ with range $(\frac{2}{3}, 1)$. $\blacksquare$

### Lemma V-Var (Exact Sharp Poincaré Inequality for vMF on $S^3$ and $S^1$, `PROVED`)

For every $F \in \mathbb{R}^4$ and every chord-1-Lipschitz function $\phi: S^3 \to \mathbb{R}$,
$$\operatorname{Var}_{\mu_F}(\phi) \;\le\; \frac{1}{3}.$$
Similarly, for every $F \in \mathbb{R}^2$ and every chord-1-Lipschitz function $\phi: S^1 \to \mathbb{R}$, $\operatorname{Var}_{\mu_F}(\phi) \le 1$.

*Proof.* By rotational invariance, take $F = k e_1$ with $k \ge 0$. By smoothing on the sphere (e.g. heat-kernel mollification, which preserves $|\nabla_{S^3}\phi| \le 1$), it suffices to prove $\operatorname{Var}_{\mu_F}(\phi) \le \frac{1}{3}\mathbb{E}_{\mu_F}[|\nabla_{S^3}\phi|^2]$ for $\phi \in C^\infty(S^3)$ (since chord distance $\le$ geodesic distance implies $|\nabla_{S^3}\phi| \le 1$ a.e. for chord-1-Lipschitz $\phi$).

Parameterize $S^3$ by $h = (c, \sqrt{1-c^2}\,\omega)$ with $c \in [-1, 1]$ and $\omega \in S^2$. Then $d\mu_F = dq_k(c)\, d\sigma_{S^2}(\omega)$, where $dq_k(c) = Z^{-1} e^{kc} (1-c^2)^{1/2}\, dc$. Expand $\phi(c, \omega) = \sum_{\ell=0}^\infty \sum_{m=-\ell}^\ell f_{\ell m}(c)\, Y_{\ell m}(\omega)$ in orthonormal spherical harmonics on $S^2$. The sectors $(\ell, m)$ are orthogonal in both $L^2(\mu_F)$ and the Dirichlet form $\mathcal{E}_{\mu_F}(\phi, \phi) = \mathbb{E}_{\mu_F}[|\nabla_{S^3}\phi|^2]$, so it suffices to check each sector $\ell \ge 0$:

1. **Sector $\ell \ge 2$:** $\mathbb{E}_{\mu_F}[f_{\ell m} Y_{\ell m}] = 0$ and $\frac{\ell(\ell+1)}{1-c^2} \ge \ell(\ell+1) \ge 6 > 3$, so $\mathcal{E}_{\mu_F}(f_{\ell m} Y_{\ell m}) \ge \int_{-1}^1 \frac{\ell(\ell+1)}{1-c^2} f_{\ell m}^2\, dq_k \ge 6 \operatorname{Var}_{\mu_F}(f_{\ell m} Y_{\ell m})$.
2. **Sector $\ell = 1$:** Write $f = f_{1m}$; since $\phi$ is smooth at the poles $c = \pm 1$, $f(c)$ vanishes like $(1-c^2)^{1/2}$ at $c = \pm 1$. Put $\psi(c) := (1-c^2)^{1/2} e^{\alpha c}$ with $\alpha := -\frac{1}{5}k$, and write $f(c) = \psi(c) w(c)$ with $w \in C^\infty([-1, 1])$. Expanding $(f')^2 = \psi^2 (w')^2 + \psi'\psi (w^2)' + (\psi')^2 w^2$ and integrating the middle term by parts against $(1-c^2) q_k(c) = Z^{-1} e^{kc}(1-c^2)^{3/2}$ (whose boundary term vanishes like $(1-c^2)^{3/2}$ at $c = \pm 1$) gives
   $$\mathcal{E}_{\mu_F}(f Y_{1m}) \;=\; \int_{-1}^1 (1-c^2)\psi^2 (w')^2\, dq_k + \int_{-1}^1 \frac{-\mathcal{L}_k\psi + \frac{2}{1-c^2}\psi}{\psi}\, f^2\, dq_k,$$
   where $\mathcal{L}_k g := (1-c^2)g'' + (k(1-c^2)-3c)g'$. Direct differentiation yields the exact algebraic identity
   $$\frac{-\mathcal{L}_k\psi + \frac{2}{1-c^2}\psi}{\psi} \;=\; 3 + (5\alpha + k)c + (-\alpha^2 - k\alpha)(1 - c^2) \;=\; 3 + \frac{4}{25}k^2(1-c^2) \;\ge\; 3.$$
   Hence $\mathcal{E}_{\mu_F}(f Y_{1m}) \ge 3\int_{-1}^1 f^2\, dq_k = 3\operatorname{Var}_{\mu_F}(f Y_{1m})$.
3. **Sector $\ell = 0$ (radial $f \in C^\infty([-1, 1])$ with $\int f\, dq_k = 0$):** Define $g \in C^2([-1,1])$ as the antiderivative of $g'(c) := -e^{-kc}(1-c^2)^{-3/2}\int_{-1}^c f(t) e^{kt}(1-t^2)^{1/2}\, dt$. Because $\int_{-1}^1 f\, dq_k = 0$, the integral is $O((1\mp c)^{3/2})$ at $c = \pm 1$, so $g' \in C^1([-1,1])$ and $-\mathcal{L}_k g = f$. Put $u := g'$ and $d\nu_k := (1-c^2) dq_k$. Integrating $\int (\mathcal{L}_k g)^2\, dq_k$ by parts (boundary term vanishes as $(1-c^2)^{3/2}$) yields
   $$\int_{-1}^1 (\mathcal{L}_k g)^2\, dq_k \;=\; \int_{-1}^1 (1-c^2)(u')^2\, d\nu_k + \int_{-1}^1 (3 + 2kc) u^2\, d\nu_k.$$
   Substitute $u(c) = \psi_0(c) w(c)$ with $\psi_0(c) := e^{\alpha_0 c}$ and $\alpha_0 := -\frac{2}{5}k$. Integrating the cross term by parts against $(1-c^2) d\nu_k = Z^{-1} e^{kc}(1-c^2)^{5/2} dc$ yields
   $$\int_{-1}^1 (\mathcal{L}_k g)^2\, dq_k \;=\; \int_{-1}^1 (1-c^2)\psi_0^2(w')^2\, d\nu_k + \int_{-1}^1 \Big[3 + (5\alpha_0 + 2k)c + (-\alpha_0^2 - k\alpha_0)(1-c^2)\Big] u^2\, d\nu_k.$$
   At $\alpha_0 = -\frac{2}{5}k$, the bracket equals $3 + \frac{6}{25}k^2(1-c^2) \ge 3$. Thus $\operatorname{Var}_{q_k}(f) = \int (\mathcal{L}_k g)^2\, dq_k \ge 3\int (1-c^2)(g')^2\, dq_k$. By Cauchy–Schwarz,
   $$\operatorname{Var}_{q_k}(f) \;=\; \int_{-1}^1 f (-\mathcal{L}_k g)\, dq_k \;=\; \int_{-1}^1 (1-c^2) f' g'\, dq_k \;\le\; \sqrt{\mathcal{E}_{q_k}(f)} \sqrt{\frac{1}{3}\operatorname{Var}_{q_k}(f)},$$
   whence $\operatorname{Var}_{q_k}(f) \le \frac{1}{3}\mathcal{E}_{q_k}(f)$.

**$S^1$ twin:** Split $\phi(\theta) = \phi_{\text{even}}(\theta) + \phi_{\text{odd}}(\theta)$ on $[-\pi, \pi]$ (orthogonal in $L^2(\mu_k)$ and Dirichlet form, where $\mathcal{L}_{S^1} f = f'' - k\sin\theta\, f'$). On the even sector $f(c)$ ($c=\cos\theta$), the same integration by parts with $\psi_0(c) = e^{-\frac{2}{3}kc}$ gives potential $1 + \frac{2}{9}k^2(1-c^2) \ge 1$. On the odd sector, setting $\psi_1(\theta) = \sin\theta\, e^{-\frac{1}{3}k\cos\theta}$ gives $(-\mathcal{L}_{S^1}\psi_1)/\psi_1 = 1 + \frac{2}{9}k^2\sin^2\theta \ge 1$. Hence $\lambda_1(\mu_F) \ge 1$ and $\operatorname{Var}_{\mu_F}(\phi) \le 1$ on $S^1$. $\blacksquare$

- **U(1) twin:** Stated and proved in Lemma V-Var ($\lambda_1(\mu_F) \ge 1$ on $S^1$).
- **5D SU(2) reading:** Identical to 4D (single-link group is still $S^3$).
- **K7 reading:** Fails for $\beta_A > 0$; a bimodal double-well density $\propto e^{a h_1^2}$ has exponentially small spectral gap in $a$ and $\operatorname{Var}(h_1) \to 1 > 1/3$.

### Exact Rational Enclosure Rules (`PROVED`)

Every transcendental evaluation in our verifier (`python3 -I`, `fractions.Fraction`, `math.isqrt`) uses certified two-sided rational intervals $[x_{\text{lo}}, x_{\text{hi}}]$:
- `bessel_I_bounds(n, x)` ($N = 14$): truncates $I_n(x) = \sum_{k=0}^{N-1} t_k + \text{tail}$, asserts $r = (x/2)^2/((N+1)(N+n+1)) < 1/2$, and bounds $\text{tail} \in [0, t_N/(1-r)]$.
- `exp_bounds(x)` ($0 \le x \le 1$, $N = 10$): bounds tail by $t_N \frac{N+1}{N+1-x}$.
- `log1p_bounds(x)` ($|x| < 1/2$, $N = 16$): bounds tail by $|x|^{N+1}/((N+1)(1-|x|))$; `log_pos_bounds(y)` reduces $y$ into $[7/8, 9/8]$ via powers of $5/4$.
- `isqrt_bounds(x)`: exact integer square root checked by `assert lo*lo <= x <= hi*hi`.
- All outward roundings (`floor_f` down, `ceil_f` up at denominator $D = 10^7$, and $D_{\text{coef}} = 10^4$ or $10^5$ for final linear tables) assert monotonicity.

---

## 3. Chord-Path Marginal and True-Joint Disintegration Couplings

Fix coupling $s \in [0, \beta]$ ($\beta > 0$). Inside any 4D Wilson configuration, every link lies in $6$ plaquettes; after removing one designated sub-block plaquette $p$, the sum $F_u \in \mathbb{R}^4$ of the remaining $5$ staples at link $u \in p$ satisfies $r_u := |F_u| \le 5 s \le 5\beta$ (and $\le 7\beta$ in 5D). Partition $[0, 5\beta]$ into $K = 12$ equal intervals $I_q = [r_{q,-}, r_{q,+}]$ where $r_{q,-} = \frac{5q}{12}\beta$ and $r_{q,+} = \frac{5(q+1)}{12}\beta$ ($q = 0, \dots, 11$).

For any sub-block $a \subset B(Q_0)\setminus F_b$ with positive weights $v = (v_u)_{u \in a}$, define the weighted $\ell^1$-chord metric $d_v(U_a, U'_a) := \sum_{u \in a} v_u |U_u - U'_u|$ and its Kantorovich–Rubinstein dual $W_{d_v}(\gamma, \gamma') = \sup_{\operatorname{Lip}_{d_v}\Phi \le 1} |\gamma(\Phi) - \gamma'(\Phi)|$.

### Lemma 2L-W (Chord-Path Marginal Bound for a 2-Link Plaquette Pair, `PROVED`)

Let $p = \{1, 2, W\}$ be a plaquette with free links $U_1, U_2 \in S^3$ and fixed product $W \in S^3$ of the two exterior links, with joint conditional law
$$d\gamma_{12}(U_1, U_2 \mid F_1, F_2, W) \;\propto\; \exp\big(\langle F_1, U_1\rangle + \langle F_2, U_2\rangle + s\langle U_2, W^* U_1\rangle\big)\, d\sigma(U_1)\, d\sigma(U_2),$$
where $r_1 = |F_1| \in I_{q_1}$ and $r_2 = |F_2| \in I_{q_2}$. Let $\rho_1(\cdot \mid F_1, F_2, W)$ be the marginal of $U_1$. Define for each $q \in \{0, \dots, 11\}$:
$$\operatorname{sl}_q := \frac{\psi(r_{q,+} + \beta) - \psi(|r_{q,+} - \beta|)}{2}, \qquad M_a(q) := \left.\frac{-a'(R)}{R}\right|_{R = \max(0, r_{q,-} - \beta)} \le \frac{1}{48}, \qquad \varepsilon_q := \frac{1}{4} r_{q,+}^2 \beta^2 M_a(q).$$
For $k_{\min} := \max(0, r_{q_1,-} - \operatorname{sl}_{q_2})$, $c_{\text{mid}} := \frac{e^{2\varepsilon_{q_2}}+1}{2}$, and $d_{\text{rad}} := \frac{e^{2\varepsilon_{q_2}}-1}{2}$, set
$$a_{11}(q_1, q_2) \;:=\; a(k_{\min}) c_{\text{mid}} + (d_{\text{rad}} + d_{\text{rad}}^2)\sqrt{\frac{a(k_{\min})}{3}},$$
$$b_W(q_1, q_2) \;:=\; \beta u_{1/2}(r_{q_2,+}) a_{11}(q_1, q_2) + e^{\varepsilon_{q_2}}\left(\frac{1}{\sqrt{6}}\beta^2 r_{q_2,+}^2 + \frac{3}{8\sqrt{3}}\beta^3 r_{q_2,+}\right) M_a(q_2).$$
Then for ALL $s \in [0, \beta]$, ALL $F_1, F'_1$ (with $r_1 \in I_{q_1}$ along the segment), and ALL $W, W' \in S^3$:
1. **External staple perturbation ($W$ fixed):** $W_{\text{chord}}(\rho_1(\cdot \mid F_1, F_2, W), \rho_1(\cdot \mid F'_1, F_2, W)) \le a_{11}(0, q_2)\, |F_1 - F'_1|$.
2. **Plaquette link perturbation ($F_1, F_2$ fixed):** $W_{\text{chord}}(\rho_1(\cdot \mid F_1, F_2, W), \rho_1(\cdot \mid F_1, F_2, W')) \le b_W(q_1, q_2)\, |W - W'|$.

*Proof.* Connect $W$ to $W'$ by the straight-line chord $W(t) = (1-t)W + tW' = \frac{W+W'}{2} + u\Delta \in \overline{B^4}$ ($t \in [0,1]$, $u = t - \frac{1}{2} \in [-\frac{1}{2}, \frac{1}{2}]$, $\Delta = W' - W$, $d = |\Delta| = |W - W'| \in (0, 2]$). Because $\frac{W+W'}{2} \perp \Delta$, we have $\tau(t) := |W(t)| = \sqrt{1 - d^2/4 + u^2 d^2} \in [0, 1]$, $\langle \hat\Delta, W(t)\rangle = u d$, and $\tilde\beta := s\tau(t) \in [0, \beta]$.

Integrating out $U_2$ explicitly yields the exact marginal $d\rho_{1,t}(U_1) \propto \exp(\langle F_1, U_1\rangle + \psi(|R(t)|))\, d\sigma(U_1)$, where $R(t) := F_2 + s W(t)^* U_1$ and $|R(t)|^2 = r_2^2 + \tilde\beta^2 + 2 r_2 \tilde\beta c$ with $c := \langle U_1, \hat W(t) \hat F_2\rangle \in [-1, 1]$. By Lemma B(1), $g_{r_2}(c; \tilde\beta) := \psi(|R(t)|)$ is strictly concave in $c$. Its chord slope on $[-1, 1]$ is $\frac{\psi(r_2+\tilde\beta)-\psi(|r_2-\tilde\beta|)}{2}$, which is increasing in both $r_2$ and $\tilde\beta$ (since $\psi'=u_{1/2}>0$ is strictly increasing by Lemma B(3)), hence lies in $[0, \operatorname{sl}_{q_2}]$. By the Peano kernel for linear interpolation on $[-1, 1]$, the difference between $g_{r_2}(c; \tilde\beta)$ and its chord is nonnegative and bounded by $\frac{1}{2}\sup_{c\in[-1,1]}(-g''_{r_2}(c; \tilde\beta)) = \frac{1}{2} r_2^2 \tilde\beta^2 \sup \frac{-a'(|R|)}{|R|} \le \frac{1}{2} r_{q_2,+}^2 \beta^2 M_a(q_2)$ (using Lemma B(2) and $|R(t)| \ge \max(0, r_2 - \tilde\beta) \ge \max(0, r_{q_2,-} - \beta)$). Absorbing the linear chord term into $F := F_1 + \operatorname{sl}(r_2; \tilde\beta)\hat W(t)\hat F_2$ (with $|F| \ge k_{\min}$) and shifting the residual by its midpoint yields $d\rho_{1,t} = Z^{-1} w\, d\mu_F$ with $1 \le w \le e^{2\varepsilon_{q_2}}$, $Z \ge 1$, and $|w - c_{\text{mid}}| \le d_{\text{rad}}$.

For any chord-1-Lipschitz $\phi: S^3 \to \mathbb{R}$ and any unit vector $v \in S^3$ (writing $\tilde\phi = \phi - \mu_F(\phi)$ and $\tilde\psi = \langle U_1, v\rangle - \mu_F(\langle U_1, v\rangle)$):
$$\operatorname{Cov}_{\rho_{1,t}}(\phi, \langle U_1, v\rangle) \;=\; \frac{c_{\text{mid}}}{Z}\operatorname{Cov}_{\mu_F}(\phi, \langle U_1, v\rangle) + \frac{1}{Z}\mathbb{E}_{\mu_F}[(w-c_{\text{mid}})\tilde\phi\tilde\psi] - \frac{1}{Z^2}\mathbb{E}_{\mu_F}[(w-c_{\text{mid}})\tilde\phi]\mathbb{E}_{\mu_F}[(w-c_{\text{mid}})\tilde\psi].$$
Applying Theorem V (`library/gap-vmf-lip.md`, `CITED`: $|\operatorname{Cov}_{\mu_F}(\phi, \langle U_1, v\rangle)| \le a(|F|)$ and $\operatorname{Var}_{\mu_F}(\langle U_1, v\rangle) \le a(|F|)$), Lemma V-Var ($\operatorname{Var}_{\mu_F}(\phi) \le 1/3$), Cauchy–Schwarz, $Z \ge 1$, and monotonicity of $a$ gives $|\operatorname{Cov}_{\rho_{1,t}}(\phi, \langle U_1, v\rangle)| \le a_{11}(q_1, q_2)$. Integrating along $F_1 + t(F'_1 - F_1)$ with $k_{\min}=0$ proves (1).

For (2), differentiate $\mathbb{E}_{\rho_{1,t}}[\phi(U_1)]$ along $W(t)$ using $\frac{d}{ds}\psi(\sqrt{s}) = \frac{1}{2}a(\sqrt{s})$:
$$\frac{1}{d}\frac{d}{dt}\mathbb{E}_{\rho_{1,t}}[\phi] \;=\; s r_2 \operatorname{Cov}_{\rho_{1,t}}\!\big(\phi,\, a(|R(t)|)\langle U_1, \hat\Delta \hat F_2\rangle\big) + s^2 (u d)\operatorname{Cov}_{\rho_{1,t}}\!\big(\phi,\, a(|R(t)|)\big).$$
Write $a(|R(t)|) = a(R_0(t)) + \delta_a(c)$ where $R_0(t) := \sqrt{r_2^2 + \tilde\beta^2}$ is independent of $U_1$. By the Mean Value Theorem on $s \mapsto a(\sqrt{s})$ and Lemma B(2), $|\delta_a(c)| \le \frac{M_a(q_2)}{2} \cdot 2 r_2 \tilde\beta |c| = M_a(q_2) r_2 s \tau(t) |c|$. Furthermore, since the oscillation of $\log(d\rho_{1,t}/d\mu_F)$ is at most $2\varepsilon_{q_2}$, $\operatorname{Var}_{\rho_{1,t}}(\phi) \le e^{2\varepsilon_{q_2}} \operatorname{Var}_{\mu_F}(\phi) \le \frac{1}{3} e^{2\varepsilon_{q_2}}$.
- **Main term:** $r_2 a(R_0(t)) \le r_2 a(r_2) = u_{1/2}(r_2) \le u_{1/2}(r_{q_2,+})$, contributing at most $\beta u_{1/2}(r_{q_2,+}) a_{11}(q_1, q_2)$.
- **First residual:** Decompose $\hat\Delta = \cos\alpha\,\hat W(t) + \sin\alpha\, e_\perp$ with $\cos\alpha = u d / \tau(t)$ and $\sin\alpha = \sqrt{1-d^2/4}/\tau(t)$. Letting $c_\perp = \langle U_1, e_\perp \hat F_2\rangle$ ($c^2 + c_\perp^2 \le 1$), we have $\tau(t)|c\langle U_1, \hat\Delta \hat F_2\rangle| \le \tau(t)(|\cos\alpha| + \frac{1}{2}|\sin\alpha|) = |u|d + \frac{1}{2}\sqrt{1-d^2/4}$. Integrating over $u \in [-\frac{1}{2}, \frac{1}{2}]$ gives $\frac{d}{4} + \frac{1}{2}\sqrt{1-d^2/4} \le \frac{1}{\sqrt{2}}$ (by Cauchy–Schwarz on $x + \sqrt{1-x^2}$ at $x = d/2$). Multiplying by $s^2 r_2^2 M_a(q_2) \cdot e^{\varepsilon_{q_2}}/\sqrt{3}$ gives $\frac{e^{\varepsilon_{q_2}}}{\sqrt{6}}\beta^2 r_{q_2,+}^2 M_a(q_2)$.
- **Second residual:** $|\delta_a(c)| \le M_a(q_2) r_2 s \tau(t)$. Substituting $v = u d$ and $x = d/2 \in (0, 1]$ gives the exact integral
  $$\int_{-1/2}^{1/2} |u| d\, \tau(t)\, du \;=\; \frac{1 - (1 - x^2)^{3/2}}{3 x} \;\le\; \frac{3}{8}.$$
  One-line algebraic proof of $\le 3/8$: set $y := \sqrt{1-x^2} \in [0, 1]$; then $9(\frac{3}{8})^2(1+y) - (1-y)(1+y+y^2)^2 = \frac{1}{64}(1+y) + \frac{1}{4} + y(y - \frac{1}{2})^2 + y^4 + y^5 > 0$, so $\frac{(1-y^3)^2}{9(1-y^2)} = \frac{(1-y)(1+y+y^2)^2}{9(1+y)} < (\frac{3}{8})^2$. Multiplying by $s^3 r_2 M_a(q_2) e^{\varepsilon_{q_2}}/\sqrt{3}$ gives $\frac{3 e^{\varepsilon_{q_2}}}{8\sqrt{3}} \beta^3 r_{q_2,+} M_a(q_2)$.

Integrating the pointwise absolute bound over $t \in [0, 1]$ proves (2). $\blacksquare$

### Lemma 2L-J (True Joint Disintegration Coupling for a 2-Link Pair, `PROVED`)

Under the hypotheses of Lemma 2L-W, let $\Phi: S^3 \times S^3 \to \mathbb{R}$ satisfy $|\Phi(u_1, u_2) - \Phi(u'_1, u'_2)| \le v_1 |u_1 - u'_1| + v_2 |u_2 - u'_2|$ ($v_1, v_2 > 0$).
1. **External link $i \notin p$ perturbing $F_1$ (by $|F_1 - F'_1| \le s|Z_i - Z'_i|$):**
   $$W_{d_v}\big(\gamma_{12}(\cdot \mid F_1, F_2, W),\, \gamma_{12}(\cdot \mid F'_1, F_2, W)\big) \;\le\; \max_{0 \le q_2 < 12}\!\Big(\beta a_{11}(0, q_2)\, v_1 + \beta^2 a_{11}(0, q_2) a(\max(0, r_{q_2,-}-\beta))\, v_2\Big)\, |Z_i - Z'_i|.$$
2. **Plaquette link $i \in p \setminus \{1, 2\}$ perturbing $W \to W'$:** For each box $(q_1, q_2) \in \{0,\dots,11\}^2$, let $R_{\text{lo}} := \max(0, r_{q_2,-} - \beta)$, $R_{\text{hi}} := r_{q_2,+} + \beta$, $\mu_{\max}(q_1, q_2) := \min\!\big(1, u_{1/2}(r_{q_1,+} + \operatorname{sl}_{q_2}) + \frac{e^{2\varepsilon_{q_2}}-1}{4}\big)$, and define the convexity upper bound $\mathbb{E}_a(q_1, q_2)$ on $\mathbb{E}_{\rho_{1,t}}[a(|R(t)|)]$ by: if $r_{q_2,-} \le \beta \mu_{\max}$ or $R_{\text{hi}} \le R_{\text{lo}}$, set $\mathbb{E}_a = a(R_{\text{lo}})$; otherwise set $\tilde\beta^* := \min(\beta, r_{q_2,-}\mu_{\max})$, $E_{s,\min} := r_{q_2,-}^2 + (\tilde\beta^*)^2 - 2 r_{q_2,-}\tilde\beta^*\mu_{\max}$, $t_0 := \max\!\big(0, \min\!\big(1, \frac{E_{s,\min} - R_{\text{lo}}^2}{R_{\text{hi}}^2 - R_{\text{lo}}^2}\big)\big)$, and $\mathbb{E}_a(q_1, q_2) := (1-t_0) a(R_{\text{lo}}) + t_0 a(R_{\text{hi}})$. Define the two disintegration vectors
   $$C^{(1)}(q_1, q_2) := \Big(b_W(q_1, q_2),\;\; \beta \mathbb{E}_a(q_1, q_2) + b_W(q_1, q_2)\beta a(R_{\text{lo}})\Big), \qquad C^{(2)}(q_1, q_2) := \Big(C^{(1)}_2(q_2, q_1),\;\; C^{(1)}_1(q_2, q_1)\Big).$$
   Then for EVERY choice of convex combinations $C^*(q_1, q_2) \in \operatorname{conv}\{C^{(1)}(q_1, q_2), C^{(2)}(q_1, q_2)\}$ (in particular, selecting whichever of $C^{(1)}, C^{(2)}$ has smaller sum when $q_1 \ne q_2$ and their midpoint when $q_1 = q_2$, then keeping the Pareto frontier $\mathcal{W}_2$),
   $$W_{d_v}\big(\gamma_{12}(\cdot \mid F_1, F_2, W),\, \gamma_{12}(\cdot \mid F_1, F_2, W')\big) \;\le\; \max_{(c_1, c_2) \in \mathcal{W}_2} (c_1 v_1 + c_2 v_2)\, |W - W'|.$$

*Proof.*
- **(1):** Couple $(U_1, U'_1)$ optimally under $\rho_1$ via Lemma 2L-W(1) with $\mathbb{E}|U_1 - U'_1| \le \beta a_{11}(0, q_2)|Z_i - Z'_i|$. Conditioned on $(U_1, U'_1)$, the law of $U_2$ is $\mu_{F_2 + s W^* U_1}$; along the linear segment from $F_2 + s W^* U_1$ to $F_2 + s W^* U'_1$, every field has norm at least $\max(0, r_{q_2,-} - \beta)$, so Theorem V couples $(U_2, U'_2)$ with $\mathbb{E}[|U_2 - U'_2| \mid U_1, U'_1] \le \beta a(\max(0, r_{q_2,-}-\beta)) |U_1 - U'_1|$.
- **(2):** Along the chord $W(t)$ ($t \in [0, 1]$), $\frac{d}{dt}\mathbb{E}_{\gamma_{12,t}}[\Phi] = \operatorname{Cov}_{\gamma_{12,t}}(\Phi, s\langle U_2, \Delta^* U_1\rangle)$. Conditioning on $U_1$, the Law of Total Covariance gives
  $$\frac{d}{dt}\mathbb{E}_{\gamma_{12,t}}[\Phi] \;=\; \underbrace{\mathbb{E}_{\rho_{1,t}}\!\Big[\operatorname{Cov}_{\mu_{R(t)}}\!\big(\Phi(U_1, U_2),\, s\langle U_2, \Delta^* U_1\rangle\big)\Big]}_{\text{Term A}} \;+\; \underbrace{\operatorname{Cov}_{\rho_{1,t}}\!\Big(\bar\Phi_t(U_1),\, \frac{\partial}{\partial t}\psi(|R(t)|)\Big)}_{\text{Term B}},$$
  where $\bar\Phi_t(U_1) := \mathbb{E}_{\mu_{R(t)}}[\Phi(U_1, U_2)]$ and we used $\mathbb{E}_{\mu_{R(t)}}[s\langle U_2, \Delta^* U_1\rangle] = s a(|R(t)|)\langle R(t), \Delta^* U_1\rangle = \frac{\partial}{\partial t}\psi(|R(t)|)$.
  - *Term B:* By Theorem V on $\mu_{R(t)}$, $\operatorname{Lip}_{\text{chord}}(\bar\Phi_t) \le v_1 + v_2 \beta a(R_{\text{lo}})$ uniformly in $t \in [0, 1]$. Applying the pointwise derivative bound of Lemma 2L-W(2) at each $t$ and integrating over $t \in [0, 1]$ yields $\int_0^1 |\text{Term B}|\, dt \le d\, b_W(q_1, q_2) (v_1 + v_2 \beta a(R_{\text{lo}}))$.
  - *Term A:* For each $U_1$, $|\Delta^* U_1| = d$ and $U_2 \mapsto \Phi(U_1, U_2)$ is $v_2$-chord-Lipschitz, so Theorem V gives $|\text{Term A}| \le d v_2 \beta \mathbb{E}_{\rho_{1,t}}[a(|R(t)|)]$. To bound $\mathbb{E}_{\rho_{1,t}}[a(|R(t)|)]$, write $S := |R(t)|^2 = r_2^2 + \tilde\beta^2 + 2 r_2 \tilde\beta c \in [R_{\text{lo}}^2, R_{\text{hi}}^2]$. Under $d\rho_{1,t} = Z^{-1} w\, d\mu_F$, $|\mathbb{E}_{\rho_{1,t}}[c] - \mathbb{E}_{\mu_F}[c]| \le d_{\text{rad}}\sqrt{\operatorname{Var}_{\mu_F}(c)} \le \frac{e^{2\varepsilon_{q_2}}-1}{2}\cdot\frac{1}{2}$ (using $\operatorname{Var}_{\mu_F}(c) \le a(|F|) \le 1/4$), while $|\mathbb{E}_{\mu_F}[c]| \le u_{1/2}(|F|) \le u_{1/2}(r_{q_1,+} + \operatorname{sl}_{q_2})$. Thus $|\mathbb{E}_{\rho_{1,t}}[c]| \le \mu_{\max}$. When $r_{q_2,-} > \beta \mu_{\max}$, $r_2^2 + \tilde\beta^2 - 2 r_2 \tilde\beta \mu_{\max}$ increases in $r_2 \ge r_{q_2,-}$ and achieves its minimum over $\tilde\beta \in [0, \beta]$ at $\tilde\beta^*$, giving $\mathbb{E}_{\rho_{1,t}}[S] \ge E_{s,\min}$. Because $s \mapsto a(\sqrt{s})$ is convex and decreasing (Lemma B(2)), $a(\sqrt{S}) \le \frac{R_{\text{hi}}^2 - S}{R_{\text{hi}}^2 - R_{\text{lo}}^2} a(R_{\text{lo}}) + \frac{S - R_{\text{lo}}^2}{R_{\text{hi}}^2 - R_{\text{lo}}^2} a(R_{\text{hi}})$; taking expectation yields $\mathbb{E}_{\rho_{1,t}}[a(|R(t)|)] \le \mathbb{E}_a(q_1, q_2)$.

  Summing Terms A and B yields $W_{d_v} \le (C^{(1)}(q_1, q_2) \cdot v)\, |W - W'|$. Conditioning on $U_2$ instead of $U_1$ yields $W_{d_v} \le (C^{(2)}(q_1, q_2) \cdot v)\, |W - W'|$. For every box $(q_1, q_2)$, $\min(C^{(1)}\cdot v, C^{(2)}\cdot v) \le C^*(q_1, q_2)\cdot v$ for any convex combination $C^*$. Taking the maximum over all boxes and pruning dominated pairs gives $\mathcal{W}_2$. $\blacksquare$

### Lemma 3L-W and Lemma 3L-J (Peter–Weyl Character Marginal and True-Joint Coupling for a 3-Link Plaquette Triad, `PROVED`)

Let $p = \{1, 2, 3, W\}$ be a plaquette with $3$ free links $U_1, U_2, U_3 \in S^3$ and $1$ exterior link $W \in S^3$, with $r_j = |F_j| \le 5\beta$ ($j=1,2,3$). Integrating out $U_2, U_3$ via the Peter–Weyl expansion $e^{r\langle \hat F, U\rangle} = z(r)\sum_{n=0}^\infty (n+1) u_{n/2}(r) U_n(\langle \hat F, U\rangle)$ and character orthogonality $\int \chi_{n/2}(A U)\chi_{k/2}(U^* B)\, d\sigma(U) = \frac{\delta_{nk}}{n+1}\chi_{n/2}(A B)$ yields the exact marginal along $W(t) = \tau(t)\hat W(t)$ ($\tilde\beta = s\tau(t)$):
$$d\rho_{1,t}^{(2)}(U_1) \;\propto\; e^{\langle F_1, U_1\rangle} Z_2(U_1; W(t))\, d\sigma(U_1), \qquad Z_2(U_1; W(t)) \;=\; 1 + \sum_{n=1}^\infty (n+1) u_{n/2}(\tilde\beta) P_n U_n(c),$$
where $P_n := u_{n/2}(r_2) u_{n/2}(r_3)$ and $c := \langle U_1, \hat W(t) \hat F_3^* \hat F_2^*\rangle \in [-1, 1]$.

Let $r_1 \ge r_{1,-}$, $r_2 \le r_{2,+}$, $r_3 \le r_{3,+}$, and write $P_{n,+} := u_{n/2}(r_{2,+}) u_{n/2}(r_{3,+})$, $A_{\max} := 4 u_{1/2}(\beta) P_{1,+}$, $B_{\max} := 12 u_1(\beta) P_{2,+}$, $c_{2,\max} := B_{\max}/12$, and $\rho_{\min} := \frac{3}{4}(\frac{2}{3})^3 = \frac{2}{9}$. Assume $2\cdot\frac{3}{4} q(\beta) q(r_{2,+}) q(r_{3,+}) \le 1$, $\tilde A_{\max} + \tilde B_{\max} < 1$ (where $\tilde A_{\max} := \frac{A_{\max}}{1 - 3c_{2,\max}}$, $\tilde B_{\max} := \frac{B_{\max}}{1 - 3c_{2,\max}}$), and $Z_{\min} := 1 - 3c_{2,\max} - A_{\max} - R_3 > \frac{1}{2}$, where $R_3$ bounds $\sum_{n=3}^\infty (n+1)^2 u_{n/2}(\beta) P_{n,+}$ using exact terms $3 \le n \le 10$ plus the $n \ge 11$ geometric tail $2 \cdot 144 \cdot \big(\frac{\beta r_{2,+} r_{3,+}}{8}\big)^{11}/(12!)^3$ (valid whenever $(\frac{13}{12})^4 \frac{\beta r_{2,+} r_{3,+}}{8\cdot 13^3} < \frac{1}{2}$). Define:
$$\varepsilon_b \;:=\; \frac{1}{2}\!\left(\frac{1}{2} - \rho_{\min}(1 - 3c_{2,\max})\right)\tilde A_{\max}^2 + \tilde A_{\max}\tilde B_{\max} + \frac{1}{2}\tilde B_{\max}^2 + \frac{(\tilde A_{\max}+\tilde B_{\max})^3}{3(1 - \tilde A_{\max}-\tilde B_{\max})} + \frac{1}{2}\log\frac{Z_{0,\min} + R_3}{Z_{0,\min} - R_3},$$
where $Z_{0,\min} := 1 - 3c_{2,\max} - A_{\max}$, and define $a_{11}^{(3)}$ from $k_{\min} := \max(0, r_{1,-} - \tilde A_{\max})$ and $\varepsilon_b$ by the same formula as in Lemma 2L-W. Let $G_3$ bound $\sum_{n=3}^\infty (n+1) P_{n,+} \frac{\beta^{n-1}}{2^n (n+1)!}\big(n(n+1) + \frac{n(n+1)(n+2)}{3}\big)$ (exact for $3 \le n \le 10$ plus $2\times$ the $n=11$ bound when $\frac{13}{12}\frac{13\cdot 17}{11\cdot 16}\frac{\beta r_{2,+}r_{3,+}}{8\cdot 13^3} < \frac{1}{2}$), and set
$$\mathcal{R}_{\text{num}} := \frac{1}{\sqrt{2}} P_{1,+}^2 (1 - 2\rho_{\min})\beta^2 + P_{1,+}\beta(9 c_{2,\max} + R_3) + \frac{1}{32} P_{1,+}\beta^3 + \frac{3}{64} P_{2,+}\beta^4 + \frac{1}{8} P_{2,+}\beta^2(A_{\max} + 9c_{2,\max} + R_3) + \beta G_3,$$
$$b_{2W}(r_{1,-}; r_{2,+}, r_{3,+}) \;:=\; P_{1,+}\beta a_{11}^{(3)} + \frac{e^{\varepsilon_b}}{\sqrt{3}}\,\frac{\mathcal{R}_{\text{num}}}{Z_{\min}}, \qquad s_3 \;:=\; \beta a_{11}^{(3)}\big|_{r_{1,-}=0,\; r_{2,+}=r_{3,+}=5\beta}.$$

Then for ALL $s \in [0, \beta]$:
1. **Marginal bounds (`Lemma 3L-W`):** $W_{\text{chord}}(\rho_1^{(2)}(\cdot \mid F_1), \rho_1^{(2)}(\cdot \mid F'_1)) \le (s_3/\beta)|F_1 - F'_1|$ and $W_{\text{chord}}(\rho_1^{(2)}(\cdot \mid W), \rho_1^{(2)}(\cdot \mid W')) \le b_{2W}(r_{1,-}; r_{2,+}, r_{3,+})\, |W - W'|$.
2. **True joint disintegration coupling (`Lemma 3L-J`):**
   - For an external link $i \notin p$ perturbing $F_1$ (by $\le s|Z_i - Z'_i|$): coupling $U_1$ first via (1) and then $(U_2, U_3) \mid U_1$ jointly via Lemma 2L-J(2) gives
     $$W_{d_v}(\gamma_{123}, \gamma'_{123}) \;\le\; s_3\Big(v_1 + \max_{(c_2, c_3)\in\mathcal{W}_2}(c_2 v_2 + c_3 v_3)\Big)\, |Z_i - Z'_i|.$$
   - For the 4th plaquette link $W \to W'$: partition $[0, 5\beta]^3$ into $4^3 = 64$ coarse cubes $J_{a}\times J_{b}\times J_{c}$ (merging 3 consecutive boxes of $\{I_q\}$ per coarse interval). On each cube $(a, b, c)$ and each permutation $(i, j, k)$ of $(1, 2, 3)$, coupling $U_i$ first via (1) ($\mathbb{E}|U_i - U'_i| \le c_i |W - W'|$) and then $(U_j, U_k) \mid U_i$ jointly via Lemma 2L-J(2) with combined plaquette-staple shift $|W^* U_i - (W')^* U'_i| \le |W - W'| + |U_i - U'_i|$ gives expected cost at most $(1 + c_i)(m_j(b, c) v_j + m_k(b, c) v_k)|W - W'|$, where $(m_j, m_k)$ is the box-maximum of $C^{(1)}$ over $J_b \times J_c$. Taking the minimal-sum permutation (symmetrized over ties and permutations) and pruning dominated triples gives the Pareto set $\mathcal{W}_3$:
     $$W_{d_v}(\gamma_{123}(\cdot \mid W), \gamma_{123}(\cdot \mid W')) \;\le\; \max_{(d_1, d_2, d_3)\in\mathcal{W}_3}(d_1 v_1 + d_2 v_2 + d_3 v_3)\, |W - W'|.$$

*Proof of Lemma 3L-W.* Set $Z_0(c) := (1 - 3c_2) + A c + B c^2 = (1 - 3c_2)(1 + \tilde A c + \tilde B c^2)$ where $A = 4 u_{1/2}(\tilde\beta) P_1$, $B = 12 u_1(\tilde\beta) P_2 = 12 c_2$, and $\rho := B/A^2 = \frac{3}{4} q(\tilde\beta) q(r_2) q(r_3) \in [\rho_{\min}, \frac{1}{2}]$ (Lemma B(5) and hypothesis). Expanding $\log(1 + \tilde A c + \tilde B c^2) = \tilde A c - (\frac{1}{2} - \rho(1-3c_2))\tilde A^2 c^2 - \tilde A\tilde B c^3 - \frac{1}{2}\tilde B^2 c^4 + r_3$ and using $\operatorname{osc}(c^2)/2 = 1/2$ plus $|\log(1 + R_3(c)/Z_0(c))| \le \text{half-osc } \frac{1}{2}\log\frac{Z_{0,\min}+R_3}{Z_{0,\min}-R_3}$ shows that absorbing $\tilde A c$ into $F_1$ leaves log-residual half-oscillation $\le \varepsilon_b$. This yields $|\operatorname{Cov}_{\rho_{1,t}^{(2)}}(\phi, \langle U_1, v\rangle)| \le a_{11}^{(3)}$ and proves the $F_1$-sensitivity bound.

For the $W(t)$ derivative, set $x(t) := s W(t)$ ($|x| = \tilde\beta$, $\dot x = s\Delta$) and write $\frac{1}{d}\frac{d}{dt}\mathbb{E}_{\rho_{1,t}^{(2)}}[\phi] = \operatorname{Cov}_{\rho_{1,t}^{(2)}}(\phi, \frac{\frac{1}{d}\partial_t Z_2}{Z_2})$. Split the $n=1$ term $4 P_1 a(|x|)\langle x, U_1\hat V^*\rangle$ ($\hat V := \hat F_3^*\hat F_2^*$) into its main derivative $T_1 := 4 s P_1 a(|x|)\langle \hat\Delta, U_1\hat V^*\rangle$ (which has $|\operatorname{Cov}(\phi, T_1)| \le s P_1 a_{11}^{(3)}$ because $4 a(|x|) \le 1$) plus its radial derivative $4 s P_1 \frac{a'(|x|)}{|x|}\langle x, \hat\Delta\rangle\langle x, U_1\hat V^*\rangle$ (integral over $t$ bounded by $4 P_1 \cdot \frac{1}{48} \cdot \frac{3}{8} \beta^3 = \frac{1}{32} P_1 \beta^3$ using Lemma B(2) and $\int |u|d\tau\, du \le \frac{3}{8}$). Next, combine $\frac{T_1}{Z_2} - T_1 = \frac{-T_1 A c - T_1(B c^2 - 3c_2 + R_3)}{Z_2}$ with the $n=2$ derivative of $3 P_2 f_2(|x|)(4\langle x, U_1\hat V^*\rangle^2 - |x|^2)$ ($f_2(r):=u_1(r)/r^2 \le \frac{1}{24}$, $|f'_2(r)| \le \frac{r}{192}$ by Lemma B(4)):
- The quadratic $c \langle\hat\Delta, U_1\hat V^*\rangle$ term from $n=2$ equals $24 s P_2 f_2(|x|)\langle x, U_1\hat V^*\rangle\langle\hat\Delta, U_1\hat V^*\rangle = 2\rho\cdot T_1 A c$, cancelling against $-T_1 A c$ to leave $-(1-2\rho) 16 s P_1^2 a(|x|)^2 \langle x, U_1\hat V^*\rangle\langle\hat\Delta, U_1\hat V^*\rangle$, whose integral over $t \in [0, 1]$ is at most $\frac{1}{\sqrt{2}} P_1^2 (1 - 2\rho_{\min})\beta^2$ (same $t$-integral $\le 1/\sqrt{2}$ as in Lemma 2L-W).
- $|-T_1(B c^2 - 3c_2 + R_3)| \le P_1 \beta (9 c_{2,\max} + R_3)$.
- The $U_1$-independent piece $K(t) := -6 s P_2 f_2(|x|)\langle x, \hat\Delta\rangle$ shifts to $\frac{K(t)(1-Z_2)}{Z_2}$ inside $\operatorname{Cov}$, contributing at most $(6\cdot\frac{1}{24}\cdot\frac{1}{2}) P_2 \beta^2 (A_{\max} + 9c_{2,\max} + R_3) = \frac{1}{8} P_2 \beta^2 (A_{\max} + 9c_{2,\max} + R_3)$ (using $\int |u|d\, du \le \frac{1}{2}$).
- The radial $f'_2$ piece has magnitude $\le 3 s P_2 \cdot \frac{|x|}{192} \cdot 3 |x|^2 \le \frac{3}{64} P_2 \beta^4$.
- For $n \ge 3$, $D_{\hat\Delta}[u_{n/2}(r) U_n(c)] = u'_{n/2}(r)\langle\hat x, \hat\Delta\rangle U_n(c) + u_{n/2}(r) U'_n(c) D_{\hat\Delta}(\langle\hat x, U_1\hat V^*\rangle)$. Since $U'_n(c) = 2\sum_{j=0}^{\lfloor(n-1)/2\rfloor}(n-2j)U_{n-1-2j}(c)$ satisfies $|U'_n(c)| \le U'_n(1) = \frac{n(n+1)(n+2)}{3}$, $|u'_{n/2}(r)| < \frac{n}{r} u_{n/2}(r)$, $|U_n(c)| \le n+1$, and $|D_{\hat\Delta}(\langle \hat x, v\rangle)| \le 1/r$, summing over $n \ge 3$ contributes at most $\beta G_3$.

Multiplying $\mathcal{R}_{\text{num}}/Z_{\min}$ by $\sqrt{\operatorname{Var}_{\rho_{1,t}^{(2)}}(\phi)} \le e^{\varepsilon_b}/\sqrt{3}$ finishes the proof. $\blacksquare$

- **U(1) twin:** Lemma 2L-W and Lemma 2L-J transfer verbatim to $S^1$ with $a_{S^1}(0)=1/2$, $M_a \le 1/8$, $\operatorname{Var}_{\mu_F}(\phi) \le 1$, and $\sqrt{a_{S^1}} \le 1/\sqrt{2}$ (`PROVED` in §6.1).
- **5D SU(2) reading:** Identical proofs with $5\beta$ replaced by $7\beta$ (`PROVED` in §6.2).
- **K7 reading:** Neither Lemma 2L-W nor Lemma 3L-W holds when $\beta_A > 0$, because integrating $U_2$ out of $\exp(\beta_F\cos\theta + \frac{4}{3}\beta_A\cos^2\theta)$ does not yield a single-argument Bessel transform $\psi(|F_2 + s W^* U_1|)$ and violates Theorem V (`PROVED` in §6.3).

---

## 4. Stationary-Lyapunov Block Criterion (`Lemma GF2`) and Exact Rational Certificates

Let $Q_0 \subset \mathbb{Z}^4$ be a finite vertex set, $B(Q_0)$ the set of links incident to $Q_0$, $\mathcal{P}(B(Q_0))$ the plaquettes meeting $B(Q_0)$, and $\operatorname{Ev}(Q_0)$ the boundary links in $\mathcal{P}(B(Q_0)) \setminus B(Q_0)$. Fix an event $b \in \operatorname{Ev}(Q_0)$ and an admissible gauge-fixing forest $F_b \subset B(Q_0)$ (a forest spanning $Q_0$ in which every connected component contains exactly one outer vertex outside $Q_0$; by Lemma F of `library/gap-blockcrit-opus.md`, row 836, check 841, `CITED`, fixing $U_e = I$ on $F_b$ disintegrated against Haar rotations at $Q_0$ leaves the marginal conditional law of the free links $E_{\text{free}} := B(Q_0)\setminus F_b$ unchanged up to a deterministic boundary-gauge rotation, and induces an exact coupling with zero cost on $F_b$ whenever two exteriors differ only at $b$).

### Lemma GF2 (Stationary-Lyapunov Sub-Block Response Bound, `PROVED`)

Let $\mathcal{P}_b$ be a disjoint partition of $E_{\text{free}} = B(Q_0)\setminus F_b$ into sub-blocks $c \in \mathcal{P}_b$ of size $|c| \in \{1, 2, 3\}$ such that every sub-block $c$ with $|c| \ge 2$ is contained in a single plaquette $p_c \in \mathcal{P}(B(Q_0))$. For any link $j \in E_{\text{free}} \cup \{b\}$ and any sub-block $c \in \mathcal{P}_b$ with $j \notin c$, let $\mathcal{M}_c(j; v)$ denote the linear-max response bound on $W_{d_v}(\gamma_c(\cdot \mid U), \gamma_c(\cdot \mid U')) / |U_j - U'_j|$ given by:
- $|c| = 1$ ($c = \{u\}$): $\operatorname{inc}(j, u)\frac{\beta}{4} v_u$ (Theorem V), where $\operatorname{inc}(j, u)$ is the number of plaquettes in $\mathcal{P}(B(Q_0))$ containing both $j$ and $u$;
- $|c| = 2$ ($c = \{u_1, u_2\} \subset p_c$): $\max_{(a_1, a_2)\in\mathcal{W}_2}(a_1 v_{u_1} + a_2 v_{u_2})$ if $j \in p_c$ (Lemma 2L-J(2)), else $\sum_{r=1}^2 \operatorname{inc}(j, u_r)\max_{(s_1, s_2)\in\mathcal{S}_2}(s_1 v_{u_r} + s_2 v_{u_{3-r}})$ (Lemma 2L-J(1));
- $|c| = 3$ ($c = \{u_1, u_2, u_3\} \subset p_c$): $\max_{(d_1, d_2, d_3)\in\mathcal{W}_3}(d_1 v_{u_1} + d_2 v_{u_2} + d_3 v_{u_3})$ if $j \in p_c$ (Lemma 3L-J(2)), else $\sum_{r=1}^3 \operatorname{inc}(j, u_r)\, s_3\big(v_{u_r} + \max_{(a_1, a_2)\in\mathcal{W}_2}(a_1 v_{u'_r} + a_2 v_{u''_r})\big)$ (Lemma 3L-J(1)).

Suppose a strictly positive vector $v = (v_i)_{i \in E_{\text{free}}} \in \mathbb{Q}_{>0}^{|E_{\text{free}}|}$ satisfies the finite system of inequalities
$$v_i \;\ge\; 1 + \sum_{c \in \mathcal{P}_b:\; i \notin c} \mathcal{M}_c(i; v) \qquad \forall\, i \in E_{\text{free}}. \tag{GF2}$$
Then for ALL $s \in [0, \beta]$, ALL center-twist signs $\sigma_p \in \{\pm 1\}$, and ALL exterior configurations $U, U'$ differing only at $b$, the full block Gibbs kernel $\Gamma_{B(Q_0)}$ satisfies the **true joint $\ell^1$-chord Wasserstein bound**
$$W_{d_1}\!\big(\Gamma_{B(Q_0)}(\cdot \mid U),\, \Gamma_{B(Q_0)}(\cdot \mid U')\big) \;\le\; R_b(v)\, |U_b - U'_b|, \qquad R_b(v) \;:=\; \sum_{c \in \mathcal{P}_b} \mathcal{M}_c(b; v).$$

*Proof.* By Lemma F (row 836, `CITED`), it suffices to bound $W_{d_1}(\nu, \nu')$ for the gauge-fixed block laws $\nu, \nu'$ on $(S^3)^{E_{\text{free}}}$ corresponding to $U, U'$. Let $K := |\mathcal{P}_b|$ and consider the averaged sub-block Glauber kernels $P_{\text{sub}} := \frac{1}{K}\sum_{c \in \mathcal{P}_b} \Gamma_c$ (invariant for $\nu$) and $P'_{\text{sub}}$ (invariant for $\nu'$). For any two configurations $\xi, \xi' \in (S^3)^{E_{\text{free}}}$, construct a coupled transition $(\xi_{t+1}, \xi'_{t+1})$ from $(\xi_t, \xi'_t)$ by drawing $c \in \mathcal{P}_b$ uniformly at random and coupling $(\Gamma_c(\cdot \mid \xi_t), \Gamma'_c(\cdot \mid \xi'_t))$ via the triangle inequality for $W_{d_v}$: first move $\xi_t \to \xi'_t$ one coordinate $i \notin c$ at a time (cost $\sum_{i \notin c} \mathcal{M}_c(i; v)|\xi_{t, i} - \xi'_{t, i}|$), then move the exterior $U \to U'$ at $b$ (cost $\mathcal{M}_c(b; v)|U_b - U'_b|$). Keeping all coordinates outside $c$ unchanged gives
$$\mathbb{E}\big[d_v(\xi_{t+1}, \xi'_{t+1}) \mid \xi_t, \xi'_t\big] \;\le\; \frac{1}{K}\sum_{i \in E_{\text{free}}}\!\left((K - 1) v_i + \sum_{c \in \mathcal{P}_b:\; i \notin c} \mathcal{M}_c(i; v)\right) |\xi_{t, i} - \xi'_{t, i}| + \frac{1}{K} R_b(v)\, |U_b - U'_b|.$$
By `(GF2)`, $(K - 1) v_i + \sum_{c \not\ni i} \mathcal{M}_c(i; v) \le K v_i - 1$ for every $i \in E_{\text{free}}$. Thus
$$\mathbb{E}\big[d_v(\xi_{t+1}, \xi'_{t+1})\big] \;\le\; \mathbb{E}\big[d_v(\xi_t, \xi'_t)\big] - \frac{1}{K}\mathbb{E}\big[d_1(\xi_t, \xi'_t)\big] + \frac{1}{K} R_b(v)\, |U_b - U'_b|.$$
Since $P_{\text{sub}}$ and $P'_{\text{sub}}$ are irreducible and strongly contracting in $W_{d_v}$ (with contraction factor $1 - (K\max_i v_i)^{-1} < 1$), any subsequential limit of the Cesàro time averages $\frac{1}{T}\sum_{t=0}^{T-1}\operatorname{Law}(\xi_t, \xi'_t)$ on the compact space $(S^3)^{E_{\text{free}}}\times(S^3)^{E_{\text{free}}}$ is a coupling $\pi$ of $(\nu, \nu')$ satisfying $\mathbb{E}_\pi[d_1(\xi, \xi')] \le R_b(v)\, |U_b - U'_b|$ (by telescoping the display over $t = 0, \dots, T-1$, dividing by $T$, and letting $T \to \infty$). Therefore $W_{d_1}(\nu, \nu') \le R_b(v)\, |U_b - U'_b|$. Center-twist signs $\sigma_p \in \{\pm 1\}$ merely multiply staples by $\pm 1$ without changing norms $|F_u|$ or chord distances $|W - W'|$, so every inequality is identical for all $\sigma_p \in \{\pm 1\}$. $\blacksquare$

### Exact Rational Certification on 4D $L\times L$ Vertex Blocks (`PROVED`)

For the flat square $Q_{L\times L} := \{0, \dots, L-1\}^2 \times \{0\}^2 \subset \mathbb{Z}^4$, define the block contraction coefficient
$$\alpha_{\text{2L}}(Q_{L\times L}; \beta) \;:=\; \frac{1}{|B(Q_{L\times L})|}\sum_{b \in \operatorname{Ev}(Q_{L\times L})} R_b(v^{(b)}) \;=\; \frac{1}{|B(Q_{L\times L})|}\sum_{o \in \text{Orbits}} m_o\, R_o,$$
where $m_o$ is the size of symmetry orbit $o$ of $\operatorname{Ev}(Q_{L\times L})$ under the hyperoctahedral symmetry group of $Q_{L\times L}$ (order $32$ for $L \ge 2$, order $384$ for $L = 1$). Every edge $e \in B(Q_0)$ has the same coverage $n = \frac{3}{2}|B(Q_0)|$ when averaged over all $6|\Lambda|$ translates and coordinate-plane orientations on any rectangular torus $\Lambda$ whose periods all satisfy $N_i \ge N_{\min}$ (the exact injectivity period where $B(Q_0)$, $\mathcal{P}(B(Q_0))$, and $\operatorname{Ev}(Q_0)$ embed without self-intersection or overlap).

A standalone `python3 -I` verifier using strictly `fractions.Fraction` and `math.isqrt` (floating point used only to propose candidate forests, partitions, and initial $v$, then discarded; every forest admissibility check, partition coverage check, `len(fl) in (1, 2, 3)` check, inequality `(GF2)` on every free link, and final orbit sum is asserted in exact `Fraction` arithmetic) certifies the entire progression below, holding **uniformly for ALL $s \in [0, \beta_{\text{cert}}]$**:

| Shape $Q_{L\times L}$ | $\|B\|$ | $\|\mathcal{P}\|$ | $\|\operatorname{Ev}\|$ | Orbits | $N_{\min}$ | Certified $\beta_{\text{cert}}$ | Exact rational upper bound $\alpha_{\text{2L}} < 1$ | Decimal |
|---|---:|---:|---:|---:|---:|---|---|---:|
| $1\times 1$ (star) | 8 | 24 | 48 | 1 | 3 | $181/500 = 0.362$ | $1242916821 / 1250000000$ | $0.994333$ |
| $3\times 3$ | 60 | 148 | 232 | 11 | 5 | $17/40 = 0.425$ | $24865896633 / 25000000000$ | $0.994636$ |
| $4\times 4$ | 104 | 249 | 372 | 14 | 6 | $43/100 = 0.430$ | $64390025829 / 65000000000$ | $0.990616$ |
| $6\times 6$ | 228 | 529 | 748 | 25 | 8 | $87/200 = 0.435$ | $282011493919 / 285000000000$ | $0.989514$ |
| $7\times 7$ | 308 | 708 | 984 | 34 | 9 | $109/250 = 0.436$ | $34542384293 / 35000000000$ | $0.986925$ |
| **$8\times 8$** | **400** | **913** | **1252** | **39** | **10** | **$219/500 = 0.438$** | **$498080871661 / 500000000000$** | **$0.996162$** |

Even on the exact same 1-vertex 8-link star of row 836, joint sub-blocking beats $(\sqrt{37}-5)/3 \approx 0.36092$ ($181/500 = 0.362$). On $Q_{8\times 8}$ at $\beta_{\text{new}} = 219/500$, the Pareto-pruned linear tables have sizes $|\mathcal{S}_2| = 9$, $|\mathcal{W}_2| = 33$, $s_3 = 687/6250 = 0.10992$, $|\mathcal{W}_3| = 16$; every single one of the 39 orbits uses an admissible spanning tree of $Q_{8\times 8}$ plus one outward link (`F = tree`) and only `1L`, `2L`, `3L` sub-blocks (`4L = 0`).

#### Complete 39-Orbit Exact Rational Certificate Table for $Q_{8\times 8}$ at $\beta_{\text{new}} = 219/500$ (`PROVED`)

| Orbit | Representative event edge $b \in \operatorname{Ev}(Q_{8\times 8})$ | Mult $m_o$ | `(1L, 2L, 3L)` | Exact rational $R_o$ | Decimal |
|---:|---|---:|---|---|---:|
| 1 | $((-1,-1,0,0),(-1,0,0,0))$ | 8 | $(3, 93, 49)$ | $54071319 / 200000000$ | $0.270357$ |
| 2 | $((-1,0,0,0),(-1,0,1,0))$ | 32 | $(3, 93, 49)$ | $2717062351 / 10000000000$ | $0.271706$ |
| 3 | $((-1,0,1,0),(0,0,1,0))$ | 32 | $(3, 93, 49)$ | $2717062351 / 10000000000$ | $0.271706$ |
| 4 | $((-1,0,0,0),(-1,1,0,0))$ | 8 | $(1, 94, 49)$ | $568068551 / 2000000000$ | $0.284034$ |
| 5 | $((-1,1,0,0),(-1,1,1,0))$ | 32 | $(3, 93, 49)$ | $1421991873 / 5000000000$ | $0.284398$ |
| 6 | $((-1,1,1,0),(0,1,1,0))$ | 32 | $(3, 93, 49)$ | $1421991873 / 5000000000$ | $0.284398$ |
| 7 | $((-1,1,0,0),(-1,2,0,0))$ | 8 | $(3, 93, 49)$ | $595694403 / 2000000000$ | $0.297847$ |
| 8 | $((-1,2,0,0),(-1,2,1,0))$ | 32 | $(3, 93, 49)$ | $1442077031 / 5000000000$ | $0.288415$ |
| 9 | $((-1,2,1,0),(0,2,1,0))$ | 32 | $(3, 93, 49)$ | $1442077031 / 5000000000$ | $0.288415$ |
| 10 | $((-1,2,0,0),(-1,3,0,0))$ | 8 | $(3, 93, 49)$ | $3028541461 / 10000000000$ | $0.302854$ |
| 11 | $((-1,3,0,0),(-1,3,1,0))$ | 32 | $(3, 93, 49)$ | $2898248459 / 10000000000$ | $0.289825$ |
| 12 | $((-1,3,1,0),(0,3,1,0))$ | 32 | $(3, 93, 49)$ | $2898248459 / 10000000000$ | $0.289825$ |
| 13 | $((-1,3,0,0),(-1,4,0,0))$ | 4 | $(3, 93, 49)$ | $762114589 / 2500000000$ | $0.304846$ |
| 14 | $((0,0,-1,0),(0,0,-1,1))$ | 32 | $(3, 93, 49)$ | $22434689 / 78125000$ | $0.287164$ |
| 15 | $((0,0,-1,0),(1,0,-1,0))$ | 32 | $(1, 94, 49)$ | $2849868771 / 10000000000$ | $0.284987$ |
| 16 | $((0,1,-1,0),(0,1,-1,1))$ | 64 | $(3, 93, 49)$ | $776636323 / 2500000000$ | $0.310655$ |
| 17 | $((0,1,-1,0),(0,2,-1,0))$ | 32 | $(5, 92, 49)$ | $3131221849 / 10000000000$ | $0.313122$ |
| 18 | $((0,1,-1,0),(1,1,-1,0))$ | 32 | $(3, 93, 49)$ | $1454791 / 5000000$ | $0.290958$ |
| 19 | $((0,2,-1,0),(0,2,-1,1))$ | 64 | $(3, 93, 49)$ | $3183961667 / 10000000000$ | $0.318396$ |
| 20 | $((0,2,-1,0),(0,3,-1,0))$ | 32 | $(5, 92, 49)$ | $15646983 / 50000000$ | $0.312940$ |
| 21 | $((0,2,-1,0),(1,2,-1,0))$ | 32 | $(3, 93, 49)$ | $295015419 / 1000000000$ | $0.295015$ |
| 22 | $((0,3,-1,0),(0,3,-1,1))$ | 64 | $(5, 92, 49)$ | $3187576093 / 10000000000$ | $0.318758$ |
| 23 | $((0,3,-1,0),(0,4,-1,0))$ | 16 | $(5, 92, 49)$ | $1563233589 / 5000000000$ | $0.312647$ |
| 24 | $((0,3,-1,0),(1,3,-1,0))$ | 32 | $(3, 93, 49)$ | $594285819 / 2000000000$ | $0.297143$ |
| 25 | $((1,1,-1,0),(1,1,-1,1))$ | 32 | $(7, 91, 49)$ | $3463693653 / 10000000000$ | $0.346369$ |
| 26 | $((1,1,-1,0),(2,1,-1,0))$ | 32 | $(1, 94, 49)$ | $3327874539 / 10000000000$ | $0.332787$ |
| 27 | $((1,2,-1,0),(1,2,-1,1))$ | 64 | $(5, 92, 49)$ | $3466148683 / 10000000000$ | $0.346615$ |
| 28 | $((1,2,-1,0),(1,3,-1,0))$ | 32 | $(3, 93, 49)$ | $65835899 / 200000000$ | $0.329179$ |
| 29 | $((1,2,-1,0),(2,2,-1,0))$ | 32 | $(3, 93, 49)$ | $685494519 / 2000000000$ | $0.342747$ |
| 30 | $((1,3,-1,0),(1,3,-1,1))$ | 64 | $(5, 92, 49)$ | $3455998497 / 10000000000$ | $0.345600$ |
| 31 | $((1,3,-1,0),(1,4,-1,0))$ | 16 | $(3, 93, 49)$ | $659040879 / 2000000000$ | $0.329520$ |
| 32 | $((1,3,-1,0),(2,3,-1,0))$ | 32 | $(5, 92, 49)$ | $69227221 / 200000000$ | $0.346136$ |
| 33 | $((2,2,-1,0),(2,2,-1,1))$ | 32 | $(5, 92, 49)$ | $357748307 / 1000000000$ | $0.357748$ |
| 34 | $((2,2,-1,0),(3,2,-1,0))$ | 32 | $(3, 93, 49)$ | $870879603 / 2500000000$ | $0.348352$ |
| 35 | $((2,3,-1,0),(2,3,-1,1))$ | 64 | $(7, 91, 49)$ | $3565638179 / 10000000000$ | $0.356564$ |
| 36 | $((2,3,-1,0),(2,4,-1,0))$ | 16 | $(3, 93, 49)$ | $678076589 / 2000000000$ | $0.339038$ |
| 37 | $((2,3,-1,0),(3,3,-1,0))$ | 32 | $(5, 92, 49)$ | $3521352407 / 10000000000$ | $0.352135$ |
| 38 | $((3,3,-1,0),(3,3,-1,1))$ | 32 | $(5, 92, 49)$ | $3595841323 / 10000000000$ | $0.359584$ |
| 39 | $((3,3,-1,0),(4,3,-1,0))$ | 16 | $(5, 92, 49)$ | $5641869 / 16000000$ | $0.352617$ |

Exact orbit-sum check: $\sum_{o=1}^{39} m_o = 1252 = |\operatorname{Ev}(Q_{8\times 8})|$, and $\alpha_0 := \frac{1}{400}\sum_{o=1}^{39} m_o R_o = \frac{498080871661}{500000000000} < 1$, with margin $1 - \alpha_0 = \frac{1919128339}{500000000000} > \frac{1}{261}$. Exact comparison with row 836: $(3 \cdot \frac{219}{500} + 5)^2 = \frac{9966649}{250000} = 39.866596 > 37$, proving $\frac{219}{500} > \frac{\sqrt{37}-5}{3}$.

---

## 5. Global Reduction, Clustering, Seed, Mass Gap, and Direct Purity

Fix $Q_0 := Q_{8\times 8}$ ($L = 8$, $|B| = 400$, $|\mathcal{P}| = 913$, $|\operatorname{Ev}| = 1252$, $N_{\min} = 10$), $\beta_{\text{new}} = 219/500$, and $\alpha_0 := 498080871661/500000000000 < 1$ ($1 - \alpha_0 > 1/261$). On any rectangular 4D torus $\Lambda = \prod_{\mu=1}^4 (\mathbb{Z}/N_\mu\mathbb{Z})$ with all $N_\mu \ge 10$, let $\mathcal{A}$ be the family of all $|\mathcal{A}| = 6|\Lambda|$ translates and coordinate-plane orientations of $Q_0$. By symmetry (Lemma SYM of row 836, `CITED`), every edge $e \in E(\Lambda)$ lies in exactly $n = \frac{3}{2}|B| = 600$ blocks of $\mathcal{A}$, and every edge $j \in E(\Lambda)$ satisfies $\sum_{a \in \mathcal{A}:\; j \in \operatorname{Ev}(a)} R_j^a \le n \alpha_0$. Exact midpoint geometry (`PROVED` by exhaustive enumeration) gives $\operatorname{diam}_\infty(B(Q_0)) = 8$ and $\max_{e \in B(Q_0),\, j \in \operatorname{Ev}(Q_0)} d_\infty(e, j) = r_\infty = \frac{17}{2}$ (and the same maximum 1D temporal jump $r_t = \frac{17}{2}$).

### Theorem R-W (Weighted Block Contraction, Spectral Gaps, Comparison, and Exponential Clustering, `PROVED`)

Let $\Lambda = \prod_{\mu=1}^4 (\mathbb{Z}/N_\mu\mathbb{Z})$ satisfy $N_\mu \ge 10$ for all $\mu$, let $s \in [0, 219/500]$, let $\sigma_p \in \{\pm 1\}$ be arbitrary center-twist signs, and let $\mu = \mu_{\Lambda, s, \sigma}$ be the 4D $SU(2)$ Wilson measure. Put $P := |\mathcal{A}|^{-1}\sum_{a \in \mathcal{A}} \Gamma_a$, $\lambda := (5001/5000)^2 = \frac{25010001}{25000000}$, and note $\lambda^{17/2} \alpha_0 = (5001/5000)^{17} \alpha_0 < 1$ with exact margin $1 - \lambda^{17/2}\alpha_0 > \frac{1}{2245}$ (and $\mu_{\text{cl}} := \ln\lambda = 2\ln(5001/5000) > \frac{2}{5001}$). Then:

- **(a) Weighted Wasserstein contraction:** For ANY positive weight function $w: E(\Lambda) \to (0, \infty)$ satisfying $\max_{e \in B(a)} w_e \le \lambda^{r_\infty} w_j$ whenever $j \in \operatorname{Ev}(a)$ (in particular $w \equiv 1$ with $\lambda = 1$, $w_e = \lambda^{-d_\infty(e, X)}$, or $w_e = \lambda^{-d_t(e, S)}$),
  $$W_{d_w}\big(P(U, \cdot),\, P(U', \cdot)\big) \;\le\; q_w\, d_w(U, U'), \qquad q_w \;:=\; 1 - \frac{600(1 - \lambda^{17/2}\alpha_0)}{|\mathcal{A}|} \;<\; 1.$$
- **(b) Block spectral gap:** On all $L^2(\mu)$, $\operatorname{gap}(I - P) \ge \frac{600(1 - \alpha_0)}{|\mathcal{A}|} > \frac{200}{87|\mathcal{A}|}$.
- **(c) Langevin spectral gap:** The full and gauge-invariant Langevin Poincaré gap satisfies
  $$\gamma_{\text{Lan}}(\Lambda; s, \sigma) \;\ge\; c_*(1 - \alpha_0) \;>\; \frac{2^{-1155}}{87}, \qquad c_* \;:=\; 3 e^{-2 s |\mathcal{P}|} \;>\; 3\cdot 2^{-1155}.$$
- **(d) Defect-block comparison:** Let $\tilde\mu$ be any probability measure on $(S^3)^{E(\Lambda)}$ whose conditional block kernels agree with $\Gamma_a$ for every $a \in \mathcal{A} \setminus \mathcal{A}_D$. For any $d_w$-Lipschitz $f$ with weights $w$ as in (a),
  $$|\tilde\mu(f) - \mu(f)| \;\le\; \frac{2 \operatorname{Lip}_{d_w}(f)}{600(1 - \lambda^{17/2}\alpha_0)} \sum_{a \in \mathcal{A}_D} \sum_{e \in B(a)} w_e.$$
- **(e) Volume-uniform exponential clustering:** For any bounded $g$ supported on $Y \subset E(\Lambda)$ and any Lipschitz $f$ supported on $X \subset E(\Lambda)$ with $\delta_\infty(f) := \max_{e \in X} \delta_e(f)$,
  $$|\operatorname{Cov}_\mu(f, g)| \;\le\; 3{,}600{,}000\, |Y|\, \|g\|_\infty\, \delta_\infty(f)\, \exp\!\left(-\frac{2}{5001}\, d_\infty(X, Y)\right).$$

*Proof.*
- **(a):** Let $U, U'$ differ only at edge $j$, and let $g$ satisfy $\delta_e(g) \le w_e$ for all $e \in E(\Lambda)$. For the $600$ blocks containing $j$, $\Gamma_a g(U) = \Gamma_a g(U')$. For blocks with $j \notin B(a) \cup \operatorname{Ev}(a)$, $|\Gamma_a g(U) - \Gamma_a g(U')| \le \delta_j(g)|U_j - U'_j| \le w_j |U_j - U'_j|$. For blocks with $j \in \operatorname{Ev}(a)$, coupling $\Gamma_a(\cdot \mid U)$ and $\Gamma_a(\cdot \mid U')$ via Lemma GF2 gives
  $$|\Gamma_a g(U) - \Gamma_a g(U')| \;\le\; w_j |U_j - U'_j| + \Big(\max_{e \in B(a)} w_e\Big) R_j^a |U_j - U'_j| \;\le\; \big(1 + \lambda^{17/2} R_j^a\big) w_j |U_j - U'_j|.$$
  Averaging over all $a \in \mathcal{A}$ and using $\sum_{a:\; j \in \operatorname{Ev}(a)} R_j^a \le 600\alpha_0$ gives $\delta_j(P g) \le q_w w_j$. By Kantorovich–Rubinstein duality and the triangle inequality across coordinates, this proves (a).
- **(b) & (c):** At $w \equiv 1$ ($\lambda = 1$), (a) gives $\operatorname{osc}(P^m f) \le 2 q_1^m \Delta(f)$ for Lipschitz $f$; since $P$ is self-adjoint on $L^2(\mu)$ and Lipschitz functions are dense in $L^2(\mu)$, $\operatorname{gap}(I - P) \ge 1 - q_1 = 600(1 - \alpha_0)/|\mathcal{A}|$, proving (b) (exact argument of row 836 Theorem R(b), `CITED`). For (c), by Holley–Stroock perturbation from the Haar product gap $3$ on $(S^3)^{|B|}$ (since the block potential on $\mathcal{P}(B(Q_0))$ has oscillation at most $2 s |\mathcal{P}| \le 2 \cdot \frac{219}{500}\cdot 913 = \frac{199947}{250} < 800$ uniformly in the exterior and twists), every block kernel satisfies $\operatorname{Var}_{\Gamma_a}(f) \le c_*^{-1} \mathbb{E}_{\Gamma_a}[\sum_{e \in B(a)} |\nabla_e f|^2]$ with $c_* = 3 e^{-2s|\mathcal{P}|} > 3 e^{-800} > 3\cdot 2^{-1155}$ (exact `Fraction` check: $e < 271828183/10^8$ and $(271828183/10^8)^{800} < 2^{1155}$). Averaging over $a \in \mathcal{A}$ gives $\langle f, (I - P) f\rangle_\mu \le \frac{600}{c_* |\mathcal{A}|}\mathcal{E}_\mu(f)$, combining with (b) to yield $\gamma_{\text{Lan}} \ge c_*(1 - \alpha_0) > 2^{-1155}/87$.
- **(d):** For any $m \ge 0$, $g_m := P^m f$ satisfies $\delta_e(g_m) \le q_w^m \operatorname{Lip}_{d_w}(f) w_e$ for all $e$. Because $\tilde\Gamma_a = \Gamma_a$ off $\mathcal{A}_D$ and the chord diameter of $S^3$ is $2$,
  $$|\tilde\mu(g_m - P g_m)| \;=\; \left|\frac{1}{|\mathcal{A}|}\sum_{a \in \mathcal{A}_D} \tilde\mu(\tilde\Gamma_a g_m - \Gamma_a g_m)\right| \;\le\; \frac{2}{|\mathcal{A}|}\sum_{a \in \mathcal{A}_D}\sum_{e \in B(a)} \delta_e(g_m) \;\le\; \frac{2 q_w^m \operatorname{Lip}_{d_w}(f)}{|\mathcal{A}|}\sum_{a \in \mathcal{A}_D}\sum_{e \in B(a)} w_e.$$
  Telescoping $m = 0, 1, \dots$ and using $\sum_{m=0}^\infty q_w^m = \frac{|\mathcal{A}|}{600(1 - \lambda^{17/2}\alpha_0)}$ cancels $|\mathcal{A}|$ identically and proves (d).
- **(e):** Condition $\mu$ on the configuration $U_Y$ on $Y$: $\operatorname{Cov}_\mu(f, g) = \mathbb{E}[(\tilde\mu_{U_Y}(f) - \mu(f))(g(U_Y) - \mu(g))]$. For every fixed $U_Y$, $\tilde\mu_{U_Y}$ agrees with $\Gamma_a$ on every block $a \notin \mathcal{A}_Y := \{a \in \mathcal{A} : B(a) \cap Y \ne \emptyset\}$. Apply (d) with $w_e := \lambda^{-d_\infty(e, X)}$ (so $\operatorname{Lip}_{d_w}(f) = \delta_\infty(f)$). We have $|\mathcal{A}_Y| \le 600 |Y|$, each block has $|B| = 400$ links, and every link $e \in B(a)$ ($a \in \mathcal{A}_Y$) satisfies $d_\infty(e, X) \ge d_\infty(X, Y) - \operatorname{diam}_\infty(B) = d_\infty(X, Y) - 8$. The factor $600$ cancels in (d), giving $|\tilde\mu_{U_Y}(f) - \mu(f)| \le \frac{800 |Y| \delta_\infty(f) \lambda^8}{1 - \lambda^{17/2}\alpha_0}\lambda^{-d_\infty(X, Y)}$. Multiplying by $\operatorname{osc}(g) \le 2\|g\|_\infty$ and checking exact rational $\frac{1600 (5001/5000)^{16}}{1 - \lambda^{17/2}\alpha_0} \le 3{,}599{,}892 < 3{,}600{,}000$ plus $\lambda = e^{\ln\lambda} > e^{2/5001}$ proves (e). $\blacksquare$

### Corollary SEED-2L and Corollary PUR-SC (Free-Energy Comparison, Theorem S/SH Seed, Mass Gap, and Direct Purity, `PROVED` given the cited `gap-vmf-lip.md` / Theorem SH / `Purity.lean` chain)

Let $B$ be a periodic spatial box with all three sides $\ge 10$, let $a \ge 18$ be an integer, let $j_0 := \lfloor a/2\rfloor \ge 9$, and let $\beta \in (0, 219/500]$. On untwisted periodic boxes:

1. **1D temporal free-energy comparison (volume-uniform, zero $|B|$ factor in the plaquette difference):** For every $s \in [0, \beta]$,
   $$\big|\bar a_{(2a, B)}(s) - \bar a_{(a, B)}(s)\big| \;\le\; \frac{130}{1 - \lambda^{17/2}\alpha_0}\, \lambda^{-(j_0 - 17/2)}, \qquad 0 \;\le\; \Phi_B(a; \beta) \;\le\; \frac{1560\, a |B| \beta}{1 - \lambda^{17/2}\alpha_0}\, \lambda^{-(j_0 - 17/2)}.$$
2. **Theorem S / SH seed and uniform lattice mass gap (`Corollary SEED-2L`):** At $a_0 := 376{,}000$, for every $\beta \in (0, 219/500]$,
   $$\Phi_{(2a_0)^3}(a_0; \beta) \;\le\; \frac{3}{5000} \implies S\big(a_0; (2a_0)^3; \beta\big) \;\le\; \frac{3}{4997} \;<\; \frac{1}{1650},$$
   and hence by Theorem SH (`library/gap-seed-shape.md`, row 705/707, `CITED`; arithmetic in `library/gap-vmf-lip.md` lines 549–594, `CITED`) and Theorem S (`wilson_theoremS`, rows 1508/1525, `CITED`), the transfer-matrix lattice mass gap satisfies
   $$m(L^3; \beta) \;\ge\; \frac{3}{50 a_0} \;=\; \frac{3}{18{,}800{,}000} \qquad \text{for every integer } L \ge 64 a_0 = 24{,}064{,}000.$$
3. **Direct two-period purity (`Corollary PUR-SC`):** At $u_0 := 434{,}000$ and $N_0 := 512 u_0 = 222{,}208{,}000$, for every periodic spatial cube $\Gamma$ of side $N \ge N_0$ with $512 \mid N$ and every fixed $\beta \in (0, 219/500]$,
   $$\Phi_{N^3}(N/512; \beta) \;\le\; \frac{3}{20} \implies \operatorname{purity}(\Gamma, \beta, N/512) \;\ge\; e^{-3/10} \;\ge\; \frac{457}{625}.$$

*Proof.*
- **(1):** Fold the long torus $(2a, B)$ onto $(a, B)$ by keeping spatial links at times $0, \dots, a-1$ and temporal links from $t$ to $t+1$ ($0 \le t \le a-2$) and integrating out the rest (Lemma M* of row 836, `CITED`). Any spatial-spatial $8\times 8$ block at time $t_0 \in [1, a-2]$ and any space-time $8\times 8$ block spanning $[t_0, t_0+7]$ with $1 \le t_0 \le a-9$ has all of $B(a)$, $\mathcal{P}(B(a))$, and $\operatorname{Ev}(a)$ inside the unfolded links, so its conditional law under the folded measure $\tilde\mu$ equals $\Gamma_a$ by the tower property. Every link $e \in E_D := \bigcup_{a \in \mathcal{A}_D} B(a)$ of the remaining defect blocks lies at temporal positions in $[0, 15/2] \cup [a - 17/2, a)$, comprising $16$ spatial slices ($3|B|$ links each) and $17$ temporal slices ($|B|$ links each), for a total of $(8L+1)|B| = 65|B|$ links, each belonging to at most $600$ defect blocks.
  Consider the spatially averaged central-slab plaquette observable $\bar f := \frac{1}{6|B|}\sum_{p \in \mathcal{P}_{\text{mid}}} x_p$, where $\mathcal{P}_{\text{mid}}$ contains the $3|B|$ spatial plaquettes at time $j_0$ and the $3|B|$ temporal plaquettes in $[j_0 - 1, j_0]$. By translation invariance, $\mu_{(a,B;s)}(\bar f) = \bar a_{(a,B)}(s)$ and $\tilde\mu(\bar f) = \bar a_{(2a,B)}(s)$ (`library/gap-vmf-lip.md` lines 501–502, `CITED`). Every link in $S := [j_0 - 1, j_0]$ belongs to at most $6$ plaquettes of $\mathcal{P}_{\text{mid}}$ (5 for spatial at $j_0$, 1 for spatial at $j_0-1$, 6 for temporal in $[j_0-1, j_0]$), and $\delta_e(x_p) \le 1$, so $\delta_e(\bar f) \le \frac{1}{|B|}\mathbf{1}_{e \in S}$. Apply Theorem R-W(d) with pure 1D temporal weight $w_e := \lambda^{-d_t(e, S)}$: we have $\operatorname{Lip}_{d_w}(\bar f) \le \frac{1}{|B|}$, each link $e \in E_D$ has $d_t(e, S) \ge j_0 - \frac{17}{2}$, and $\sum_{a \in \mathcal{A}_D}\sum_{e \in B(a)} w_e \le 600 \cdot 65|B|\, \lambda^{-(j_0 - 17/2)}$. Both $600$ and $|B|$ cancel identically, yielding $|\bar a_{(2a,B)}(s) - \bar a_{(a,B)}(s)| \le \frac{130}{1 - \lambda^{17/2}\alpha_0}\lambda^{-(j_0 - 17/2)}$. Substituting into $\Phi_B(a; \beta) = 12 a |B| \int_0^\beta (\bar a_{(2a,B)}(s) - \bar a_{(a,B)}(s))\, ds$ (`library/gap-vmf-lip.md` lines 506–515, `CITED`) proves (1).
- **(2):** At $B = (2a)^3$ ($|B| = 8a^3$), (1) gives $\Phi_{(2a)^3}(a; \beta) \le \frac{12480\, a^4 \beta_{\text{new}}}{1 - \lambda^{17/2}\alpha_0}(5000/5001)^{2\lfloor a/2\rfloor - 17}$. Exact `Fraction` binary exponentiation (rounded strictly upward at $D = 10^{40}$) verifies that at $a_0 = 376{,}000$ this upper bound is $\le 3/5000$, hence $S(a_0; (2a_0)^3; \beta) \le e^{3/5000}-1 \le 3/4997 < 1/1650$ (`library/gap-vmf-lip.md` lines 522–529, `CITED`). Theorem SH + Theorem S then yield $m(L^3; \beta) \ge 3/(50 a_0)$ for all $L \ge 64 a_0$.
- **(3):** For $B = N^3$ and $u = N/512$ ($|B| = 512^3 u^3$), (1) gives $\Phi_{N^3}(u; \beta) \le \frac{1560\cdot 512^3 u^4 \beta_{\text{new}}}{1 - \lambda^{17/2}\alpha_0}(5000/5001)^{2\lfloor u/2\rfloor - 17}$. Exact `Fraction` verification checks this is $\le 3/20$ at both $u = u_0 = 434{,}000$ and $u = u_0 + 1$, and checks $((u_0 + 2)/u_0)^4 < \lambda = (5001/5000)^2$, proving monotone decay under $u \mapsto u+2$ for all $u \ge u_0$ (both parities). Finally, by `Purity.lean` lines 60–69 and `library/gap-vmf-lip.md` lines 517–520, 538–545 (`CITED`), $1 + S_0(u) \le 1 + S(u) \le e^{\Phi_{N^3}(u; \beta)}$ and $1 + S_0(2u) \ge 1$, so $\operatorname{purity}(\Gamma, \beta, u) = \frac{1 + S_0(2u)}{(1 + S_0(u))^2} \ge e^{-2\Phi_{N^3}(u; \beta)} \ge e^{-3/10} \ge 457/625$ (exact `Fraction` Taylor check: $e^{3/10} \le 1.34985881 < 625/457 = 1.36761488$). $\blacksquare$

- **U(1) twin:** Theorem R-W, Corollary SEED-2L, and Corollary PUR-SC hold identically for strong 4D compact $U(1)$ on $[0, 53/250]$ (using $Q_{4\times 4}$, $N_{\min} = 6$), and **fail completely** in weak 4D compact $U(1)$ (Coulomb phase, §6.1).
- **5D SU(2) reading:** Theorem R-W holds for 5D $SU(2)$ on $[0, 3/10]$ ($Q_{4\times 4}$, $N_{\min} = 6$), with a strictly lower strong-coupling edge than 4D (§6.2).
- **K7 reading:** Fails structurally and quantitatively on K7 whenever $\beta_A > 0$ (§6.3); on the K7 coexistence line purity stays bounded near $1/2 < 457/625$ (`library/gap-band-tool-fable.md` §4.1, `CITED`).

---

## 6. Exact-Rational Twins and Diagnostic Readings: U(1), 5D SU(2), and K7

### 6.1 4D Compact U(1) Twin (`PROVED`)

- **Strong-coupling twin (`PROVED`):** On $S^1$ with $a_{S^1}(0) = 1/2$, $M_a \le 1/8$ (Lemma B(2)), $\operatorname{Var}_{\mu_F}(\phi) \le 1$ (Lemma V-Var), and $\sqrt{a_{S^1}} \le 1/\sqrt{2}$ in $\mu_{\max}$ of Lemma 2L-J, exact-`Fraction` certification on $Q_{4\times 4}$ ($|B|=104$, 14 orbits, $N_{\min}=6$, using `1L + 2L-J`) yields
  $$\alpha_{\text{2L}}^{U(1)}(Q_{4\times 4}; s) \;\le\; \frac{5069132529}{5200000000} \;\approx\; 0.974833 \;<\; 1 \qquad \forall\, s \in \left[0,\, \frac{53}{250} = 0.212\right].$$
  This rigorously proves the strong-coupling gap, clustering, seed, and direct purity for 4D compact $U(1)$ up to $53/250 = 0.212$, beating row 836's heuristic U(1) star estimate $(\sqrt{37}-5)/6 \approx 0.18046$ (`(6*53/250 + 5)^2 = 39.337984 > 37`) by $+17.5\%$.
- **Exact failure for weak 4D compact U(1) (`CITED` / `PROVED`):** By Theorem U (`library/gap-blockcrit-opus.md` §7, lines 297–309, `CITED`, from Theorem V of `library/gap-tu-retry.md`, check 794, `CITED`), for periodic Villain $U(1)$ in the Coulomb phase ($\beta \ge 2^{14}$), the gauge-invariant Langevin gap vanishes as $M \to \infty$, so **no** finite block shape $Q_0$ and **no** valid local response bound (whether single-link, 2-link, or exact optimal block coupling) can satisfy $\alpha(Q_0; \beta) < 1$. The step that fails is `(BC)` itself (here $\alpha_{\text{2L}} < 1$), because the massless photon produces a scale-free harmonic response. Our proof uses $SU(2)$ only through the $S^3$ constants ($a(0) = 1/4$, $\lambda_1 = 3$, $M_a \le 1/48$, $SU(2)$ character ratios); it cannot enter the Coulomb phase, nor does it reach $O(1)$ coupling where $SU(2)$ separates qualitatively from $U(1)$.

### 6.2 5D SU(2) Reading (`PROVED`)

In 5D, every link belongs to $2(d-1) = 8$ plaquettes, so off the designated sub-block plaquette $p$, $|F_u| \le 7 s \le 7\beta$. On the 2D flat square $Q_{4\times 4} = \{0,1,2,3\}^2 \times \{0\}^3 \subset \mathbb{Z}^5$ ($|B|=136$, $|\mathcal{P}|=457$, $|\operatorname{Ev}|=740$, 14 orbits, $N_{\min} = 6$), exact-`Fraction` certification (`1L + 2L-J`) proves
$$\alpha_{\text{2L}}^{5D}(Q_{4\times 4}; s) \;\le\; \frac{162670588089}{170000000000} \;\approx\; 0.956886 \;<\; 1 \qquad \forall\, s \in \left[0,\, \frac{3}{10} = 0.300\right].$$
This beats the exact 5D event-adapted single-link star threshold $(-7 + \sqrt{65})/4 \approx 0.265564$ (`(4*3/10 + 7)^2 = 67.24 > 65`) by $+13.0\%$, while staying strictly below the 4D edge $219/500 = 0.438$ because $2(d-1)$ increases from $6$ to $8$.

### 6.3 K7 Reading (`PROVED`)

In `library/ladders/README.md` (`CITED`), K7 is the mixed fundamental-adjoint 4D $SU(2)$ Wilson action with plaquette weight $\exp(\beta_F \cos\theta_p + \beta_A (4\cos^2\theta_p - 1)/3)$, which has a first-order bulk transition ending near $(\beta_F, \beta_A) = (3/2, 9/10)$ where two-period purity remains near $1/2$. Our method breaks on K7 in two ways:
1. **Structural breakdown:** For every $\beta_A > 0$, single-link conditional laws contain quadratic terms $\cos^2\theta_p$ and are no longer vMF measures; Theorem V, Lemma V-Var, and the single-argument Bessel marginal of Lemmas 2L-W and 3L-W do not apply.
2. **Quantitative refutation of Theorem V (`PROVED`):** Set $\beta_F = 0$, $\beta_A = 9/10$, and align all $6$ staples of a single link $U$ to the identity ($I$). The single-link conditional density on $S^3$ is proportional to $\exp(6\cdot\frac{4}{3}\beta_A h_1^2) = \exp(\frac{36}{5} h_1^2)$. By reflection symmetry $\mathbb{E}[h_1] = 0$, so for the chord-1-Lipschitz function $\phi(h) = h_1$, $\operatorname{Cov}(\phi, h_1) = \mathbb{E}[h_1^2]$. Expanding $e^{a h_1^2}$ ($a = 36/5$) using exact $S^3$ Catalan moments $\mathbb{E}_\sigma[h_1^{2n}] = \frac{(2n)!}{n!(n+1)! 4^n}$ to $N = 45$ with certified geometric tail ratio $a/(N+1) = \frac{36}{230} < \frac{1}{5}$ proves in exact `Fraction` arithmetic:
   $$\operatorname{Cov}(h_1, h_1) \;=\; \mathbb{E}[h_1^2] \;\ge\; \frac{763931}{1000000} \;=\; 0.763931 \;>\; \frac{3}{4} \;=\; 3 \cdot \frac{1}{4}.$$
   This exceeds Theorem V's $1/4$ single-link bound by more than a factor of $3$. Thus the mechanism fails cleanly on K7.

---

## 7. Purity Budget Accounting and Phase 2 Registry Comparison

### 7.1 What $\beta_{\text{new}} = 219/500$ Pays in the Purity Budget (`PROVED` / `ARGUED`)

From `library/gap-band-ledger-opus.md` (row 1839, `CITED`) and `library/gap-band-tool-fable.md` (row 1832, `CITED`):
- **Bare-Wilson strong edge (narrowed, `PROVED`):** Moves the proved strong-coupling edge for bare 4D $SU(2)$ Wilson from $(\sqrt{37}-5)/3 \approx 0.36092$ to **$219/500 = 0.438$** ($+0.07708$, $+21.36\%$). On the bare-Wilson axis, the unproved band $(0.36092, y_F)$ narrows to $(0.438, y_F)$. At every fixed $\beta \in (0, 219/500]$, we now have explicit volume-uniform exponential clustering ($\mu_{\text{cl}} > 2/5001$), Langevin gap ($\gamma_{\text{Lan}} > 2^{-1155}/87$), Theorem S/SH seed ($a_0 = 376{,}000$, $S < 1/1650$), lattice mass gap ($m \ge 3/18{,}800{,}000$ for $L \ge 24{,}064{,}000$), and direct two-period purity ($\operatorname{purity}(\Gamma, \beta, N/512) \ge 457/625$ for $N \ge 222{,}208{,}000$, $512 \mid N$).
- **Trajectory purity budget (`ARGUED`, honest negative):** Pays **0 of the 20.1 trajectory e-folds** on the weak-coupling RG trajectory $\beta_K \to \infty$ (where `(PUR-io)` lives), and does **not** supply the effective-action strong-coupling balls `(IR-X)` of row 1839 §3 (because effective Balaban actions carry non-Wilson higher-order terms). Pushing bare strong coupling from $0.361$ to $0.438$ narrows the bare unproved band cleanly and breaks the single-link saturation ceiling ($\approx 0.4235$), but crossing order-one coupling ($\beta \approx 2.0$–$2.5$) still requires either an order-one non-worst-case block engine (`(BC-ord1)`) or an RG trajectory engine (`(E-u)` / `(IR-X)`).

### 7.2 Phase 2 Comparison Against `library/open-registry.md` and Crux-Cited Files

| Nearest on-file row / file | Quoted phrase from file | Exact difference in this work (`PROVED` / `ARGUED`) |
|---|---|---|
| `library/gap-blockcrit-opus.md` (row 836, check 841) | "PROVED alpha < 1 for star blocks for beta < (sqrt 37 - 5)/3 = 0.3609... larger flat blocks reach about 0.42 (GUIDE)" | Replaces single-link `Lemma GF` with true-joint 2-link and 3-link plaquette sub-blocking (`Lemma 2L-J`, `Lemma 3L-J`, `Lemma GF2`), proves $\lambda_1(\mu_F) \ge 3$ directly (`Lemma V-Var`), and rigorously certifies $Q_{8\times 8}$ in exact rationals to $219/500 = 0.438$, beating both the proved star edge ($0.36092$) and the entire unproved single-link `GUIDE` table ($\approx 0.4235$). |
| `library/gap-vmf-lip.md` (row 785, check 790) | "Theorem V... chord-1-Lipschitz... `beta < 2/9` (Theorem DOB, chord form)" | Uses Theorem V as an explicit input inside sub-block covariance and disintegration bounds, adds self-contained chord-path 2-link and 3-link character bounds (`Lemmas 2L-W, 3L-W`), and extends the seed/gap/purity range from $2/9$ (row 785) and $0.36092$ (row 836) to $219/500 = 0.438$. |
| `library/gap-band-ledger-opus.md` (row 1839) | "strong edge on file is (sqrt 37 - 5)/3 = 0.36092 (row 836 seed and gap, check 841)" | Updates the proved bare-Wilson strong edge in the band ledger from $0.36092$ to $219/500 = 0.438$ and adds direct two-period purity $\ge 457/625$ for all fixed $\beta \in (0, 219/500]$. |
| `library/ladders/LOOPEQ.md` (rows 1714, 1725, 1726, 1747) | "connected decay holds at `beta <= 69/250 = 0.276` (rows 1714/1725)" | Does not change the loop-equation connected-decay edge $69/250$ (different method); proves volume-uniform exponential clustering of all bounded Lipschitz observables (and seed/gap/purity) at $219/500 = 0.438$, strictly above $69/250$ by $+0.162$. |
| `library/gap-band-tool-fable.md` (row 1832) | "Theorem S (Lean) covers once a seed holds... budget is 20.1 e-folds" | Supplies the verified Theorem S/SH seed $S(a_0; (2a_0)^3; \beta) < 1/1650$ and direct purity $\ge 457/625$ for bare Wilson at all $\beta \in (0, 219/500]$; does not supply the cold-side trajectory seed on $\beta_K$. |
| `library/open-registry.md` (`W-CUBE-23`, `TWO-PER`, `ANISO-TAIL`, `BC-ord1`) | `BC-ord1`: "a bound below 1 on the coefficient (2.4) with response bounds that are not single-site" | Realizes non-single-site (2-link and 3-link) worst-case sub-block responses inside `(BC)` for the first time, breaking the single-link saturation ceiling ($\approx 0.4235$) up to $0.438$, while confirming that reaching order one ($\beta \in [1.5, 2.5]$) still leaves `BC-ord1` open (`ARGUED`). |
| `library/gap-sk-dual-neon-check-opus.md` & `gap-gk-neon-check-opus.md` (rows 1787, 1812, 1815) | Finite-volume exact-rational SDP/Schwinger–Dyson checks (`ISO-SD` Lean-checked row 1815) | Follows the same exact-rational certificate discipline (`python3 -I`, `fractions.Fraction`, `math.isqrt`; solver only to propose, exact arithmetic to verify), applied here to uniform-in-volume Dobrushin–Shlosman block certificates rather than fixed small-volume SDP moments. |

---

## Ladder update

- **`library/ladders/SU2.md`:** Strong-coupling seed, uniform lattice mass gap, Langevin gap, exponential clustering, and direct two-period purity edge for bare 4D $SU(2)$ Wilson advances from $(\sqrt{37}-5)/3 \approx 0.36092$ (row 836, check 841) to **`219/500 = 0.438`** (this work, row 1840, **author proof only; needs independent cross-provider check**). Warm-up sequence verified on $1\times 1$ ($181/500$), $3\times 3$ ($17/40$), $4\times 4$ ($43/100$), $6\times 6$ ($87/200$), $7\times 7$ ($109/250$), $8\times 8$ ($219/500$).
- **`library/ladders/LOOPEQ.md`:** Unchanged for loop-equation connected decay (`69/250 = 0.276`, rows 1714/1725); Dobrushin–Shlosman exponential clustering of all bounded Lipschitz observables now reaches `219/500 = 0.438` (author proof, unchecked).
- **`library/gap-band-ledger-opus.md` (row 1839):** Bare-Wilson strong edge updates from `0.36092` to `219/500 = 0.438` (pending independent check); bare-Wilson unproved band narrows from `(0.36092, y_F)` to `(219/500, y_F)`; trajectory purity budget (`20.1` e-folds on $\beta_K$) and `(IR-X)` remain unchanged (0 e-folds paid on the trajectory).
- **Recommended next check:** Independent cross-provider check of (i) `Lemma V-Var` ($\lambda_1(\mu_F) \ge 3$ on $S^3$ and $\ge 1$ on $S^1$), (ii) the chord-path `3/8` integral and `Lemma 2L-J`/`3L-J` disintegration couplings, (iii) `Lemma GF2` and the 39-orbit exact `Fraction` verifier on $Q_{8\times 8}$ at `219/500`, and (iv) the 1D temporal cancellation in `Corollary SEED-2L`/`PUR-SC`.

RESULT: 219/500 (exact rational = 0.438, beating row 836's (sqrt(37)-5)/3 = 0.36092 by +0.07708 and LOOPEQ's 69/250 = 0.276 by +0.162; author proof at commit 97d13a91d, unchecked): PROVED via true-joint 1/2/3-link plaquette sub-blocking (Lemmas B, V-Var, 2L-W, 2L-J, 3L-W, 3L-J, GF2; 4L = 0 on all 39 orbits of Q_{8x8}, exact-Fraction verified alpha_2L <= 498080871661/500000000000 < 1) that for ALL bare 4D SU(2) Wilson couplings beta in (0, 219/500], ALL rectangular 4D tori with every period >= 10, and ALL center-twist signs sigma_p in {+1, -1}, the block Glauber gap >= 200/(87|A|), full and gauge-invariant Langevin gap gamma_Lan > 2^(-1155)/87, and exponential clustering |Cov(f, g)| <= 3600000 |supp g| ||g||_inf delta_inf(f) exp(-(2/5001) d_inf(supp f, supp g)) hold uniformly in volume; on untwisted periodic boxes (all sides >= 10) for ALL beta in (0, 219/500], PROVED (given the cited Theorem SH/S and Purity.lean chain) Phi_{(2a_0)^3}(a_0; beta) <= 3/5000 and seed S(a_0; (2a_0)^3; beta) < 1/1650 at a_0 = 376000, lattice mass gap m(L^3; beta) >= 3/18800000 for ALL L >= 24064000, and direct purity(Gamma, beta, N/512) >= 457/625 for ALL periodic cubes Gamma of side N >= 222208000 with 512 | N; pays 0 of 20.1 trajectory e-folds on beta_K and does not supply (IR-X); U(1) twin PROVED to 53/250 on 4D Q_{4x4} (all periods >= 6) and FAILS in weak 4D U(1) Coulomb phase (Theorem U); 5D SU(2) reading PROVED to 3/10 on 5D Q_{4x4} (all periods >= 6); K7 reading FAILS structurally and quantitatively (exact E[h_1^2] >= 763931/1000000 > 3/4 at beta_F=0, beta_A=9/10).
