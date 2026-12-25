# Independent Derivations (Before Reading Full Proofs)

This scratch file records independent derivations of:
1. Transfer-matrix hypotheses `(Z)` and `(T)` (including Mercer's theorem at $n=1$ and even-$r$ non-positive transfer matrices).
2. `Lemma A1` and `(E1)`–`(E6)` of `drafts/one-coupling.md`.
3. Theorem 5 (inequality `(I)` $\implies$ coldness for all $\beta \ge \beta_0$ with growth bound $r_*(\beta) \le A_\varepsilon e^{(1+\varepsilon)K(\beta)}$, and continuum mass gap when $\liminf K(\beta)/\beta < 9\pi^2/22$), plus the piecewise smooth plaquette-action path remark.
4. Theorem 6 (complex partition-function zeros approaching $\beta^*$, zero-free strip keeping $[ \beta_0, \beta_1 ]$ cold, and symmetric boxes $\Phi(r)$).
5. Theorem 4 ($\sum_{k \ge 0} 1/C(2^{13k} r_0) = \infty \implies$ every $\beta \ge 0$ is cold).
6. Theorems 1 and 2 (openness of cold set, existence of $\beta^*$, $(r \ge c (\beta^* - \beta)^{-1/4})$ bound, `(U)` vs `(V)` dichotomy under `NC`, and $B_r / \log r$ asymptotics).

## Completed Independent Derivations

1. **Transfer matrix & rank $\ge 2$ (`PROVED`):**
   - For the $SU(2)$ Wilson action ($\beta \ge 0$), all character expansion coefficients $c_j(\beta)$ of $\exp(\frac{\beta}{2}\operatorname{tr} W)$ are $\ge 0$ ($>0$ for $\beta > 0$), so $T_w \ge 0$ with continuous kernel on $L^2(SU(2)^{E_w})$, and Mercer's theorem gives $Z(n; w) = \sum_{j \ge 1} \lambda_j(w)^n$ for all $n \ge 1$.
   - For any continuous real class function $S_t$ on $SU(2)$, $U^{-1}$ is conjugate to $U$ in $SU(2)$, so $S_t(U^{-1}) = S_t(U)$ and $T_w$ is compact self-adjoint (Hilbert-Schmidt). Whenever $S_t$ is non-constant, $e^{-S_t}$ has $c_0 > 0$ and $c_{j_*} \neq 0$ for some $j_* > 0$; by Peter-Weyl orthogonality, the constant state $1$ and a single-plaquette loop character $\chi_{j_*}(U_\gamma)$ on $(2r)^3$ ($r \ge 1$) are orthogonal exact eigenfunctions of $K_{\text{temporal}}$ with nonzero eigenvalues $c_0^{|E_w|}$ and $c_0^{|E_w|-4}(c_{j_*}/d_{j_*})^4$, proving $\operatorname{rank}(T_{(2r)^3}) \ge 2$ and hence $p(r; S_t) > 0$ strictly for all even $r \ge 2$ (and all $r \ge 1$ when $T_w \ge 0$).
   - Caveat found for non-positive transfer matrices: for odd $r$, $p(r; S_t)$ can fail `Lemma A1` when $T_w$ has negative eigenvalues (and we explicitly constructed a 7-edge $j=1$ trivalent spin network on $(2,2,2)$ showing $K_{\text{temporal}}$ has strictly negative eigenvalues when $c_1 < 0$, i.e. negative adjoint coupling). Thus along non-positive plaquette-action paths, both the initial cold box $r_0$ and `(I)` must be restricted to even $r$. (Also, for groups other than $SU(2)$ where irreps are not self-conjugate, such as $U(1)$ or $SU(N \ge 3)$, "real class function" does not imply $S_t(U^{-1}) = S_t(U)$, which is required for $T_w = T_w^*$.)

2. **`Lemma A1` and `(E1)`–`(E6)` (`PROVED`, finite numerical steps checked to 50 digits in `work/verify_constants.py`, not Lean kernel-checked):**
   - Proved `Lemma A1(a)-(e)` from scratch.
   - Proved monotonicity of $X(u)/u$ AND of $x_i(y)/y$ where $x_{i+1} = X(4\log(1+x_i))$ purely algebraically: $E(y) = e^{4\log(1+y)} - 1 = (1+y)^4 - 1 = 4y + 6y^2 + 4y^3 + y^4$ has strictly positive coefficients, and $h(E) = E/(1+\sqrt{1-E^2}) = \sum_{m \ge 0} \frac{C_m}{4^m} E^{2m+1}$ (Catalan series) has strictly positive coefficients, so all Taylor coefficients of $X(4\log(1+y))$ are $\ge 0$.
   - Verified `Lemma A2` (including $S(b;w) \le S(a;w)$ unconditionally for $b > a$ giving $x < 1$), `Lemma A3`, `(E1)`, `(E2)`, `(E3)`, `(E5)`, `(E6)`.

3. **Theorem 5 (`PROVED` relative to Corollary 7.7(b)):**
   - Derived the single-step doubling + Gronwall route on $\log L = \log\log(1/p)$: $|d\log L/d\beta| \le \kappa(\beta)$ while $p \le p_0$, combined with $L(2m) - \ell \ge 2(L(m) - \ell)$ ($\ell = 3.76 > \log 42.8$), giving $r_*(\beta) \le A_\varepsilon e^{(1+\varepsilon)K(\beta)}$ for all $\beta \ge \beta_0$.

4. **Theorem 6 (`PROVED`):**
   - Verified entire analyticity of $F_r(z)$, $\operatorname{Re} z > 0$ on $|z - \beta^*| < \rho < \beta^* - \beta_0$, Borel-Carathéodory via Schwarz's lemma giving $|\log Z(z)| \le 3 |\log Z(\beta^*)| \le 36 V \beta^*$ on $|z - \beta^*| \le \rho/2$, hence $|p(r;z)| \le 1152 \beta^* r^4$ and $|\Phi(r;z)| \le 1152 \beta^* r^4$, uniform exponential decay $\le e^{-cr}$ on $J = [\beta^* - \rho/3, \beta^* - \rho/6]$ via `(E1)`+compactness+`(E2)`, and the two-constants harmonic measure contradiction at $\beta^*$.

5. **Theorem 4 and Theorems 1 & 2 (`PROVED` / `PROVED` relative to `one-coupling.md`):**
   - Verified $0 < C(r) \le 192 r^4$ for all $r \ge 1$ (no division by zero), inductive coldness step $\Delta \beta_k = 1/(92 C(r_k))$, constant $(92 \times 192)^{-1/4} = 0.08674166 > 0.0867$ in Theorem 1(b), and `(U)` vs `(V)` and $B_r / \log r$ bounds in Theorems 1(c) and 2.
