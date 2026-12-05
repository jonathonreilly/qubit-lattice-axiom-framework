# One growing separation for a reflected Wilson word

Row 2237 (committee Phase G probe). Author: Claude Fable 5.2, one session, laptop. Not checked by another model.

Sources read for this row, both in `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030/`:

- `library/cmte-localspec-astra62.md` (row 2216), read in full. Cited as **LS** with its equation numbers (1)–(15), (10a).
- `library/gap-solve29-astra62.md`, lines 1–54 and 330–504. Cited as **G29** with its equation numbers.
- `lean/gapchain/GapChain/Stage0.lean:208–241` (`latticeU`, `ExpClusters`, `Inputs`).

Labels: PROVED (complete written proof here), CHECKED (by whom), ARGUED, GUESSED, CITED (file and place).

## 0. Answer in short

**PROVED.** The one-separation test is a correct and strictly weaker requirement than spectral exclusion at each cutoff. Theorem 1 gives its exact content. At the chosen separation $T_j$ it holds if and only if the spectral weight of the word below each energy $E<m$ is at most $e^{-(m-E)T_j+o(T_j)}$. It implies $U(s_1)\le U(s_0)e^{-m(s_1-s_0)}$ at fixed continuum times, with no loss from rounding or from the link-to-site offset. With an unspecified slowly growing $T_j$ it is *equivalent* to the continuum statement that the limit vector has no spectral weight below $m$. So the test removes every fixed-cutoff obligation, and it removes nothing from the continuum obligation.

**PROVED.** The retained source is the same reflected vector. Theorem 2: the class of the localized conditional mean $f_R$ differs from the class of the Wilson word by a reflected norm that is smaller than every power of $a$. The same holds after any finite chain of such integrations. So the retained covariance has the same low-energy spectral weight as the original word, up to a superpolynomially small error in total variation. No integration of this kind can lower the unknown.

**FAILED.** I found no bound on the retained covariance with a positive rate. Three different mechanisms were worked through (§5–§7) and one further device (§8). Each either reproduces the same unknown or pays a rate that tends to zero. The strongest bound that is actually proved for the retained covariance at $T_j=\eta\log(1/a_j)$ has prefactor $\sup_j C_j(0)<\infty$ and rate $0$ (§9).

The first unproved step is (W) in §9: for one nonzero scalar word and one $E>0$, $\liminf_j\mu_j(\text{energy}\le E)=0$.

## 1. Setting

**CITED.** LS, lines 9–43. $a=a_j=L^{-K_j}$, $\beta_a=$ `betaAt`, $\nu_a=\nu_j$. $B_a$ is a bounded real positive-time word with compact smearings and $B_a^\circ=B_a-\nu_a(B_a)$. The link mirror is $x_4=-a/2$. $T_a$ is the one-step transfer on the link-reflected completion, $0\le T_a\le1$, $\psi=[B_a^\circ]$, and by LS (1)

$$
 C_a(k)=\nu_a\big[\theta_{\rm link}B_a^\circ\cdot\tau_kB_a^\circ\big]=\int_{[0,1]}\lambda^k\,d\mu_a(\lambda),
 \qquad k=0,1,2,\ldots                                                        \tag{1.1}
$$

with $\mu_a=\mu_\psi$ a positive measure of mass $C_a(0)=\|\psi\|^2$ and $0^0=1$. I write the energy of a spectral value as $E=-a^{-1}\log\lambda\in[0,\infty]$ and

$$
 F_a(E)=\mu_a\big([e^{-aE},1]\big)\quad\text{(weight at energies}\le E).
$$

**CITED.** LS, lines 61–69. $U_a(s)$ is the site-reflected covariance with the right word shifted by the physical time $s\in a\mathbb N$. Then

$$
 U_a((k+1)a)=C_a(k)\qquad(k\ge0).                                             \tag{1.2}
$$

So the site time of a link-step count $k$ is $s=(k+1)a$. For the scalar word $\sup_jC_j(0)<\infty$ (LS, line 69).

**CITED.** `Stage0.lean:234–241` (`Inputs.moments`). For a scalar word and each fixed $s>0$ for which the reflected and shifted tests form a separated tuple, $U_{a_j}(s)\to U(s)$ along the witness sequence. Grid times $s\in\mathbb G=\bigcup_hL^{-h}\mathbb N$ are lattice times at every finer cutoff. Reconstruction gives $U(s)=\langle u,e^{-sH}u\rangle=\int e^{-sE}d\rho(E)$ with $H\ge0$ and $\rho$ a finite positive measure (LS, line 239; `Stage2.lean:92–109,445–514` as cited there). I use this representation as a cited input.

## 2. The one-separation test

**Definition.** Fix $m>0$. Integers $k_j\ge0$ with $T_j=a_jk_j\to\infty$ *pass the test at rate $m$* on an infinite set $J$ of indices if

$$
 C_j(k_j)\le\exp[-mT_j+\delta_jT_j]\quad(j\in J),\qquad \delta_j\to0.                \tag{2.1}
$$

### Theorem 1

**PROVED.** Let $\mu$ be a finite positive measure on $[0,1]$, $C(k)=\int\lambda^kd\mu$.

**(a) Interpolation on all integers.** For integers $0\le u\le s\le T$, $u<T$, and $\alpha=(s-u)/(T-u)$,

$$
 C(s)\le C(u)^{1-\alpha}C(T)^{\alpha}.                                         \tag{2.2}
$$

*Proof.* For $\lambda>0$, $\lambda^s=\lambda^{u(1-\alpha)}\lambda^{T\alpha}$. At $\lambda=0$ the left side is at most the right side, with $0^0=1$. Hölder with exponents $1/(1-\alpha)$, $1/\alpha$ gives (2.2). For $\alpha\in\{0,1\}$ it is an identity. $\square$

No parity condition appears, because $T_a\ge0$. This is G29 (4) on all integers instead of even ones.

**(b) Exact content of the test at one cutoff.** Write $T=ak$. For every $m>0$ and every $x\in[0,m]$,

$$
 F_a(x)\le e^{xT}C_a(k),                                                       \tag{2.3}
$$

$$
 C_a(k)\le e^{-mT}\Big(C_a(0)+mT\sup_{0\le x\le m}e^{(m-x)T}F_a(x)\Big).         \tag{2.4}
$$

*Proof.* (2.3) is Markov's inequality: $\lambda^k\ge e^{-xT}$ on $[e^{-ax},1]$. For (2.4) split the integral in (1.1) at energy $m$. Energies above $m$ give at most $e^{-mT}\mu_a(E>m)$. For $E\le m$ write $e^{-ET}=e^{-mT}+\int_E^mTe^{-xT}dx$ and use Fubini:

$$
 \int_{E\le m}e^{-ET}d\mu_a=e^{-mT}F_a(m)+T\int_0^me^{-xT}F_a(x)\,dx .
$$

Bound $F_a(x)\le Ge^{-(m-x)T}$ with $G$ the supremum in (2.4). The integral is at most $mTGe^{-mT}$. Add the two parts. $\square$

*Consequence.* If $\sup_jC_j(0)<\infty$, then (2.1) holds if and only if

$$
 \sup_{0\le x\le m}e^{(m-x)T_j}F_j(x)\le e^{o(T_j)}\qquad(j\in J).               \tag{2.5}
$$

For $T_j=\eta\log(1/a_j)$ this reads $F_j(x)\le a_j^{\eta(m-x)-o(1)}$ uniformly in $x\in[0,m]$. The weight below energy $x$ must vanish as a power of $a_j$, with an exponent proportional to the distance $m-x$.

**(c) Fixed continuum times, with rounding and offset.** Assume (2.1) on $J$. Fix $h$ and grid times $s_0=n_0L^{-h}<s_1=n_1L^{-h}$. Assume $U_{a_j}(s_i)\to U(s_i)<\infty$ for $i=0,1$. Then

$$
 U(s_1)\le U(s_0)\,e^{-m(s_1-s_0)} .                                           \tag{2.6}
$$

*Proof.* For $K_j\ge h$, $s_i/a_j$ is an integer and $a_j\le s_0$. Put $\kappa_i=s_i/a_j-1$, so $C_j(\kappa_i)=U_{a_j}(s_i)$ by (1.2). Eventually $k_j\ge\kappa_1$. Apply (2.2) with $(u,s,T)=(\kappa_0,\kappa_1,k_j)$:

$$
 \alpha_j=\frac{\kappa_1-\kappa_0}{k_j-\kappa_0}=\frac{s_1-s_0}{T_j+a_j-s_0}.
$$

The $+a_j$ is the link-to-site offset. Since $a_j\le s_0$, $\alpha_jT_j\ge s_1-s_0$, and $\alpha_jT_j\to s_1-s_0$. Hence

$$
 C_j(k_j)^{\alpha_j}\le\exp[-m\alpha_jT_j+\alpha_j\delta_jT_j]
 \le e^{-m(s_1-s_0)}\exp\!\Big[\frac{|\delta_j|(s_1-s_0)T_j}{T_j-s_0}\Big]\to e^{-m(s_1-s_0)} .
$$

Also $\alpha_j\to0$, so $C_j(\kappa_0)^{1-\alpha_j}\to U(s_0)$. This holds when $U(s_0)=0$ too, since then $C_j(\kappa_0)\to0$ and the exponent tends to $1$. Take the limit of (2.2) along $J$. $\square$

Remarks on (c). (i) $k_j$ is an integer, so $T_j=a_jk_j$ is exact. A target $\tau_j$ is realized by $k_j=\lfloor\tau_j/a_j\rfloor$, $T_j\in(\tau_j-a_j,\tau_j]$. If the estimate is $C_j(k_j)\le Aa_j^{\sigma}$ and $\tau_j=\eta\log(1/a_j)$, then $a_j^\sigma=e^{-(\sigma/\eta)\tau_j}\le e^{-(\sigma/\eta)T_j}$, so the rate is exactly $\sigma/\eta$. A ceiling instead of a floor costs the bounded factor $e^{\sigma a_j/\eta}$. (ii) The parities of $\kappa_0,\kappa_1,k_j$ are free. With $n_0,n_1$ odd the two fixed times are odd-grid times of the release ($L$ is odd). (iii) Boundedness of $C_j(0)$ is not used in (c). Only convergence at the fixed positive time $s_0$ is used. (iv) The limits exist along the whole witness sequence, so a subsequence $J$ suffices.

**(d) Spectral conclusion.** Assume (2.6) for all grid pairs and $U(s)=\int e^{-sE}d\rho(E)$. Then $\rho([0,m))=0$ and $U(s)\le U(s_0)e^{-m(s-s_0)}$ for all real $s\ge s_0>0$.

*Proof.* If $\rho([0,E])=w>0$ with $E<m$, then $U(s_1)\ge we^{-Es_1}$, so $w\le U(s_0)e^{ms_0}e^{-(m-E)s_1}$ for all grid $s_1$. Let $s_1\to\infty$. $\square$

**(e) Slower separations are weaker tests.** If $\sup_jC_j(0)\le C_0$ and (2.1) holds with $k_j$, then it holds with any integers $k'_j\le k_j$, $a_jk'_j\to\infty$, at the same rate.

*Proof.* (2.2) with $u=0$: $C_j(k_j')\le C_0^{1-\alpha}C_j(k_j)^{\alpha}$, $\alpha=k_j'/k_j$. So $C_j(k'_j)\le\max(1,C_0)\exp[-mT'_j+\delta_jT_j']$. $\square$

**(f) With a slow separation the test is equivalent to the continuum statement.** Assume $U_{a_j}(s)\to U(s)=\int e^{-sE}d\rho(E)$ at all $s\in\mathbb N$ (unit grid, $h=0$). The following are equivalent: (i) $\rho([0,m))=0$; (ii) there are $k_j$ with $a_jk_j\to\infty$ and (2.1) on all large $j$; (iii) the same on a subsequence.

*Proof.* (iii)$\Rightarrow$(i) is (c), (d). For (i)$\Rightarrow$(ii): $U(n)\le U(1)e^{-m(n-1)}$. Choose $J_1<J_2<\cdots$ such that for $j\ge J_n$, $C_j(n/a_j-1)\le U(n)+e^{-mn}\le(U(1)e^{m}+1)e^{-mn}$. Put $n(j)=\max\{n:J_n\le j\}$ and $k_j=n(j)/a_j-1$. Then $T_j=n(j)-a_j\to\infty$ and $C_j(k_j)\le(U(1)e^m+1)e^{-mT_j}$. $\square$

**(g) Stability under small changes of the vector.** If $\phi_j$ passes at rate $m$ with $T_j$ and $\|\psi_j-\phi_j\|^2\le e^{-mT_j+o(T_j)}$, then $\psi_j$ passes at rate $m$ with $T_j$.

*Proof.* $C_\psi(k)^{1/2}=\|T^{k/2}\psi\|\le\|T^{k/2}\phi\|+\|\psi-\phi\|$. $\square$

### What the test accepts and rejects

**PROVED** (three explicit families; each is a legitimate spectral measure for (1.1)).

*Example 1, a low state at every cutoff with vanishing overlap.* $\mu_j=\delta_{e^{-a_jm}}+\varepsilon_j\delta_{e^{-a_jE_0}}$ with $0\le E_0<m$, $\varepsilon_j>0$. $E_0=0$ is an eigenvalue $1$ orthogonal to the constant (a second vacuum seen by the word). At every $j$, LS (2) fails: there is weight above $e^{-a_jm}$. By (2.3)–(2.4) the test at $T_j$ passes if and only if $\varepsilon_j\le e^{-(m-E_0)T_j+o(T_j)}$. For $T_j=\eta\log(1/a_j)$ this is $\varepsilon_j\le a_j^{\eta(m-E_0)-o(1)}$. The limit has $\rho=\delta_m$.

*Example 2, a surviving low component.* If $\liminf_jF_j(E_0)\ge w>0$ for some $E_0<m$, then $C_j(k_j)\ge we^{-E_0T_j}$ and (2.1) fails for every choice of $T_j\to\infty$. A density $d\rho\propto E^{p}dE$ near $E=0$ (power-law decay $C\sim cT^{-p-1}$) fails at every rate $m>0$, because $(p+1)\log T_j=o(T_j)$ is not $\ge mT_j$.

*Example 3, a slowly vanishing overlap.* $\varepsilon_j=1/\log(1/a_j)$ in Example 1. The continuum limit has gap $m$. The test at $T_j=\eta\log(1/a_j)$ fails. The test passes at $T'_j=\log\log(1/a_j)/(m-E_0)$. This is (f): some slow separation always works when the limit has the gap, and a prescribed faster one asks for a convergence rate as well.

**PROVED** (relation to the Lean interface). `ExpClusters` (`Stage0.lean:226–231`) asks, at frequently many $j$, for one constant at *all* odd times. By LS (2) that is spectral exclusion at that cutoff. Example 1 violates `ExpClusters` at every $j$ and passes the one-separation test. So the weaker test cannot be fed to `massGap_of_expClusters`. Its continuum consequence is (c)–(d), which needs a new interface theorem. I did not write it in Lean.

## 3. What is already paid at the one separation

**PROVED from LS (10a).** For the two words of LS and $R=\lfloor d/3\rfloor$, $d=k+2b_a+1$,

$$
 \big|C_a(k)-\operatorname{Cov}_{\pi_a}(f_R,g_R)\big|\le C_\ell a^{-8p_B-3}\exp[-\gamma_a(ak+\ell)/3],
 \qquad\gamma_a\ge2a^{2c-1}\to\infty .
$$

Fix $m$ and any $T_j\to\infty$. For $j$ large, $\gamma_{a_j}\ge3m$ and $C_\ell a_j^{-8p_B-3}e^{-\gamma_{a_j}\ell/3}\le1$, so the error is at most $e^{-mT_j}$. Therefore:

> (2.1) holds for $C_j(k_j)$ if and only if it holds for the retained covariance $\operatorname{Cov}_{\pi_{a_j}}(f_R,g_R)$ at $R=\lfloor d_j/3\rfloor$, with the same $m$, $T_j$ and $J$.

The conditional terms pay every rate at every growing separation. Their prefactor $a^{-8p_B-3}$ is absorbed by $e^{-\gamma_a\ell/3}$.

**PROVED** (prefactor arithmetic). If $C_j(k_j)\le A_je^{-m_0T_j}$, then (2.1) holds with $m=m_0-\limsup_j(\log A_j)/T_j$ when this is positive. At $T_j=\eta\log(1/a_j)$:

- $A_j=a_j^{-P}$ gives $m=m_0-P/\eta$. A polynomial prefactor consumes the whole gain exactly when $P\ge m_0\eta$.
- $A_j=\exp(a_j^{-p})$, $p>0$, consumes every rate.
- An additive error $O(a_j^{\sigma})$ with no decay in $k$ gives $m=\min(m_0,\sigma/\eta)$.

## 4. The retained source is the same reflected vector

**Definition (chain family).** A set $\mathfrak D$ of links is a *chain family* if it is invariant under $\theta_{\rm link}$ and under time translation, and if under the Wilson specification, given all links outside $\mathfrak D$, the links of $\mathfrak D$ form conditionally independent one-dimensional nearest-neighbour chains whose crossing factor has the form LS (4) with one plaquette per chain step and whose other factors are single-link weights. $\mathcal V^{\mathfrak D}$ is the $\sigma$-algebra of the retained links.

**PROVED** (families).

- $\mathfrak D_1^{+}$: direction-1 links with $n_2+n_3$ even, chains along time. This is LS, lines 73–93.
- $\mathfrak D_1^{-}$: direction-1 links with $n_2+n_3$ odd. It is the translate of $\mathfrak D_1^+$ by $\hat e_2$.
- $\mathfrak D_4^{-}$: temporal links based at sites with $n_2+n_3$ odd. The chains run along direction 1 at fixed $(n_2,n_3,t)$. The $14$ plaquette at $(n,t)$ contains $U_4(n,t)$ and $U_4(n+\hat e_1,t)$ and the retained links $U_1(n,t),U_1(n,t+1)$ (odd parity). Each $24$ or $34$ plaquette contains two temporal links of opposite parity, so one deleted link. Two temporal links at different $t$ share no plaquette. This is the image of $\mathfrak D_1^+$ under the lattice rotation of the $1$–$4$ plane followed by the translation by $\hat e_2$.
- $\mathfrak D_1^+\cup\mathfrak D_4^-$: a $14$ plaquette at a site of even parity contains two deleted direction-1 links and two retained temporal links. At odd parity it contains two deleted temporal links and two retained direction-1 links. No plaquette contains a link of each kind. So the union is a chain family.
- The images of these under the lattice rotations of the three spatial axes.

The Wilson specification holds for $\nu_a$ on every finite interior (LS, line 95). It is covariant under lattice automorphisms. LS (6)–(8) use only the specification and bounds uniform in the retained links. So LS (6), (7), (8) hold for every family in this list with the same $q_a=\tanh\beta_a$. For a family with chains at fixed time, two insertions at different times share no chain, so the shared-chain count in LS (8) is $0$.

**Notation.** For a bounded real cylinder $X$ and a chain family, $\mathrm{Loc}_R^{\mathfrak D}X=\mathbb E[X\mid\mathcal V^{\mathfrak D}_{X,R}]$ is the localized conditional mean of LS, line 129. For time chains it reads retained links in the time window of $X$ padded by at most $R+1$ steps. For chains along a spatial direction the time window grows by at most $1$ step.

### Theorem 2

**PROVED** (from LS (7), (8) and the specification). Let $X$ be a bounded real positive-time cylinder, $\|X\|_\infty\le M$, with earliest link endpoint at time $ab_X$, using $N_X$ chains of a chain family $\mathfrak D$. Let $0\le R\le b_X-1$, $X_{\mathcal V}=\mathbb E[X\mid\mathcal V^{\mathfrak D}]$ and $X'=\mathrm{Loc}^{\mathfrak D}_RX$. Then $X'$ is a positive-time cylinder of retained links, $\|X'\|_\infty\le M$, $\nu_a(X')=\nu_a(X)$, $\|X'\|_{L^2(\nu_a)}\le\|X\|_{L^2(\nu_a)}$, and

$$
 \big\|[X]-[X']\big\|^2_{\rm link}
 =\nu_a\big[\theta(X_{\mathcal V}-X')\,(X_{\mathcal V}-X')\big]+\nu_a\big[\operatorname{Cov}(\theta X,X\mid\mathcal V^{\mathfrak D})\big]
 \le16M^2N_X^2q_a^{2R}+2M^2N_Xq_a^{2b_X+1}.                                   \tag{4.1}
$$

*Proof.* The retained window starts at time $a(b_X-R-1)\ge0$, so $X'$ is a positive-time cylinder. The other three properties are those of a conditional expectation. $X'$ and $\theta X'$ are $\mathcal V^{\mathfrak D}$-measurable, because $\mathfrak D$ is $\theta$-invariant. $\nu_a$ is $\theta$-invariant (each periodic Wilson law is invariant under lattice reflections, and the weak limit keeps this; LS uses the same invariance for its link form), so $\mathbb E[\theta Y\mid\mathcal V^{\mathfrak D}]=\theta\,\mathbb E[Y\mid\mathcal V^{\mathfrak D}]$. Condition the reflected square of $X-X'$ on $\mathcal V^{\mathfrak D}$:

$$
 \nu_a[\theta(X-X')(X-X')]=\nu_a\big[\mathbb E[\theta(X-X')\mid\mathcal V]\,\mathbb E[X-X'\mid\mathcal V]\big]
 +\nu_a\big[\operatorname{Cov}(\theta(X-X'),X-X'\mid\mathcal V)\big].
$$

The first factor pair is $\theta(X_{\mathcal V}-X')\cdot(X_{\mathcal V}-X')$. In the conditional covariance the $\mathcal V$-measurable terms drop out. This is the equality in (4.1). By LS (7), $\|X_{\mathcal V}-X'\|_\infty\le4MN_Xq_a^R$. By LS (8) with $A=\theta X$, $G=X$, separation $2b_X+1$ and at most $N_X$ shared chains, the conditional covariance is at most $2M^2N_Xq_a^{2b_X+1}$. $\square$

**Corollary 2.1 (spectral measures).** Put $\psi=[X]$, $\psi'=[X']$, $\varepsilon=\|\psi-\psi'\|$. For every Borel set $S\subset[0,1]$ and every $k\ge0$,

$$
 |\mu_\psi(S)-\mu_{\psi'}(S)|\le\varepsilon(2\|\psi\|+\varepsilon),\qquad
 |C_\psi(k)-C_{\psi'}(k)|\le\varepsilon(2\|\psi\|+\varepsilon).                   \tag{4.2}
$$

Here $C_{\psi'}(k)=\nu_a[\theta X'\cdot\tau_kX']$ is a covariance under the retained-link law alone when $X$ is centred. It is itself a positive spectral moment sequence.

*Proof.* For a positive contraction $P$ ($P=\mathbf 1_S(T_a)$ or $T_a^{k/2}$), $|\|P\psi\|^2-\|P\psi'\|^2|\le(\|P\psi\|+\|P\psi'\|)\|P(\psi-\psi')\|$. $\square$

**Corollary 2.2 (size for the two words).** For $X=B_a^\circ$ of LS, $b_a\ge\ell/(2a)$, $M=O_\ell(a^{-4p_B})$, $N_X=O_\ell(a^{-3})$. Take $R=\lfloor b_a/2\rfloor$. Then $2R\ge b_a-1$ and

$$
 \varepsilon_a^2\le18M^2N_X^2q_a^{\,b_a-1}\le C_\ell\,a^{-8p_B-6}\exp[-\gamma_a(\ell/2-a)] .          \tag{4.3}
$$

Since $\gamma_a\ge2a^{2c-1}$ with $c<1/2$ eventually (LS, line 171), $\varepsilon_a$ is smaller than every power of $a$.

**Corollary 2.3 (chains of integrations).** Let $\mathfrak D_1,\ldots,\mathfrak D_n$ be chain families and $X_i=\mathrm{Loc}^{\mathfrak D_i}_RX_{i-1}$, $X_0=X$. Let $b_i$ be the margin of $X_i$ ($b_i\ge b_{i-1}-R-1$) and assume $b_{i-1}\ge R+1$ for $i\le n$. Then

$$
 \big\|[X]-[X_n]\big\|\le\sum_{i=1}^n\varepsilon_i,\qquad\varepsilon_i^2\le18M^2N_i^2q_a^{2R},              \tag{4.4}
$$

where $N_i$ is the number of chains of $\mathfrak D_i$ used by $X_{i-1}$. The $L^2(\nu_a)$ norms satisfy the exact identity

$$
 \operatorname{Var}(X_{i-1})-\operatorname{Var}(X_i)=\nu_a\big[\operatorname{Var}(X_{i-1}\mid\mathcal V^{\mathfrak D_i}_{X_{i-1},R})\big]\ \ge0 .   \tag{4.5}
$$

*Proof.* Apply (4.1) to $X_{i-1}$ and use $2b_{i-1}+1\ge2R$. (4.5) is the variance decomposition. $\square$

**What Theorem 2 says about the task.** The retained source $f_R$ at a $k$-independent radius is a representative of a vector within $\varepsilon_a$ of $\psi$. By (4.2), for every $E$,

$$
 \big|F^{\rm retained}_a(E)-F_a(E)\big|\le\varepsilon_a(2\|\psi\|+\varepsilon_a).
$$

The low-energy weight of the retained source is the low-energy weight of the Wilson word, at every cutoff and every energy, up to an error below every power of $a$. By (g) of Theorem 1 the two pass or fail the test together whenever $\varepsilon_a^2\le e^{-mT_j+o(T_j)}$, in particular at $T_j=\eta\log(1/a_j)$. For faster $T_j$ use §3.

**PROVED** (exact dichotomy). For any $\theta$-invariant $\sigma$-algebra $\mathcal G$, LS (3) reads $C_a(k)=K_{\mathcal G}(k)+H_{\mathcal G}(k)$, with $K_{\mathcal G}$ the covariance of the conditional means and $H_{\mathcal G}(k)=\nu_a[\operatorname{Cov}(\theta X,\tau_kX\mid\mathcal G)]$. The retained covariance $K_{\mathcal G}(k_j)$ can be smaller than $C_j(k_j)$ by more than $|H_{\mathcal G}(k_j)|$ in no case. So:

- if the hidden variables mix fast given $\mathcal G$ (so that $H_{\mathcal G}$ is paid), then $K_{\mathcal G}=C_a$ up to that payment and the unknown is unchanged;
- $K_{\mathcal G}$ is genuinely smaller only if $H_{\mathcal G}(k_j)$ carries the slow part, and then $H_{\mathcal G}$ is the unknown.

The independent Haar test of LS, line 223, is the second case: $K\equiv0$, $H=C_a$. In (4.1) it gives $X'=0$, first term $0$, second term $\|\psi\|^2$, with equality.

## 5. Attempt 1: a second, different integration of the retained source

**PROVED.** *Sequential.* Start from $X'=f_R=\mathrm{Loc}^{\mathfrak D_1^+}_RB_a^\circ$, a function of retained links that include the odd direction-1 columns (through the weights $w_i$). Integrate the odd columns: $X''=\mathrm{Loc}^{\mathfrak D_1^-}_RX'$. Then

$$
 \operatorname{Cov}_{\nu_a}(\theta X',\tau_kX')=\operatorname{Cov}_{\nu_a}(\theta X'',\tau_kX'')+\mathrm{err},\qquad
 |\mathrm{err}|\le8M^2N'q_a^{R}+2M^2N'q_a^{\,d-2R-2},
$$

by LS (3), (7), (8) for the family $\mathfrak D_1^-$, where $N'$ is the number of odd columns used. $X''$ reads links in the time window of $B_a$ padded by $2(R+1)$ and in a transverse neighbourhood of two lattice steps. It depends again on the even direction-1 links. Its covariance is taken in $\nu_a$.

*Simultaneous.* Delete $\mathfrak D_1^+\cup\mathfrak D_4^-$ at once. The new retained field $V'$ has one quarter of all links removed. $f'_R=\mathrm{Loc}_R^{\mathfrak D_1^+\cup\mathfrak D_4^-}(A)$ and $g'_R$ satisfy

$$
 0\le C_a(k)\le\big|\operatorname{Cov}_{\pi'_a}(f'_R,g'_R)\big|+4M_AM_G(N'_A+N'_G)q_a^R+2M_AM_GN_\cap q_a^{d},
$$

the same as LS (9), with $N'$ counting columns and rows and $N_\cap$ counting shared time columns only. The rows widen the support by $R+1$ lattice steps along direction 1 and by nothing in time.

**Result of Attempt 1.** By Corollary 2.3 every such step moves the reflected vector by at most $\varepsilon_i$. The covariance of the new conditional means is the same unknown $C_a(k)$ up to $\sum\varepsilon_i(2\|\psi\|+\cdot)$. The supports change at the stated cost and that cost is paid. **No term of the reflected covariance decreases.** The only quantity that decreases is the $L^2(\nu_a)$ variance, by (4.5).

**ARGUED** (size of the decrease; not used elsewhere). For the scalar word the $L^2$ variance is ultraviolet: about $a^{-4}\beta_a^{-2}\|f\|_2^2$ from the single-plaquette fluctuations. Conditional on all other links a deleted link has a von Mises–Fisher law of concentration at most $6\beta_a$, and its contribution to $\operatorname{Var}(A\mid V)$ is of order $f^2\beta_a^{-2}$. So one integration removes a fixed positive fraction of an ultraviolet-divergent variance. That fraction is null in the reflected norm by Theorem 2.

**PROVED** (which families exist). No link can be added to $\mathfrak D_1^+\cup\mathfrak D_4^-$. Every interior link of a chain already has its two chain neighbours, so a new deleted link may share no plaquette with an old one. A direction-2 link lies in a $12$ plaquette, a direction-3 link in a $13$ plaquette, and a direction-1 link of odd parity in a $12$ plaquette; each such plaquette contains exactly one link of $\mathfrak D_1^+$. A temporal link at an even-parity site lies in a $14$ plaquette with two links of $\mathfrak D_1^+$. So this family is maximal. All further integrations are sequential and fall under Corollary 2.3.

## 6. Attempt 2: the projection on the slow variables

The decreasing term (4.5) suggests the stochastic route of G29 (28)–(39): iterate the integrations and ask how fast the $L^2$ variance falls.

### An exact comparison

**PROVED.** Let $\mathfrak D_1,\mathfrak D_2,\ldots$ be any sequence of chain families and $Y_n=\mathrm{Loc}^{\mathfrak D_n}_R\cdots\mathrm{Loc}^{\mathfrak D_1}_RB_a^\circ$, $v_n=\|Y_n\|^2_{L^2(\nu_a)}$. Then $v_0=\operatorname{Var}_{\nu_a}(B_a)\ge v_1\ge v_2\ge\cdots$, with decrements (4.5), and for all integers $s\ge0$ and $n\le(b_a+s)/(R+1)$,

$$
 \boxed{\ \sqrt{C_a(2s)}\ \le\ \sqrt{v_n}+n\,\bar\varepsilon,\qquad
 \bar\varepsilon=\sqrt{18}\,M\,\max_{i\le n}N_i\;q_a^{R}.\ }                         \tag{6.1}
$$

*Proof.* $C_a(2s)=\|T_a^s\psi\|^2=\|[\tau_sB_a^\circ]\|^2$. The cylinder $\tau_sB_a^\circ$ has margin $b_a+s$. The operators $\mathrm{Loc}$ commute with time translation, so the chain of Corollary 2.3 started at $\tau_sB_a^\circ$ is $\tau_sY_i$. The condition on $n$ keeps every margin at least $R+1$. By (4.4), $\|[\tau_sB_a^\circ]-[\tau_sY_n]\|\le n\bar\varepsilon$. For any positive-time cylinder $Z$, $\|[Z]\|^2=\nu_a[\theta Z\cdot Z]\le\|\theta Z\|_2\|Z\|_2=\|Z\|_2^2$ by Cauchy–Schwarz and $\theta$-invariance. Finally $\|\tau_sY_n\|_2=\|Y_n\|_2$. $\square$

(6.1) is a positive bound for the unknown by a quantity in which a Wilson-specific term, the conditional variance (4.5), decreases at every step. It needs no torus, no finite propagation of the update and no polynomial filter. It is the infinite-volume, column-update form of G29 (39).

**PROVED** (saturation). Read (6.1) from right to left. For every $n$, with $s_n=\max(0,n(R+1)-b_a)$,

$$
 \sqrt{v_n}\ \ge\ \sqrt{C_a(2s_n)}-n\bar\varepsilon .                              \tag{6.2}
$$

So the decreasing quantity can never fall below the unknown itself at the matching time. During the first $\lfloor b_a/(R+1)\rfloor\approx\ell/(2a(R+1))$ steps it cannot fall below $(\|\psi\|-n\bar\varepsilon)^2$.

### The price at $T_j=\eta\log(1/a_j)$

**PROVED** (bookkeeping). Let $M N_i\le a^{-P_0}$ for all steps used (true with a fixed $P_0$ when $T_j\le a_j^{-1}$: the support grows by one lattice step per step transversally and by $R+1$ steps along a row). Require $n\bar\varepsilon\le a^{\sigma}$ with $n\le a^{-2}$. This holds for

$$
 R=R_a=\Big\lceil\frac{(P_0+\sigma+3)\log(1/a)}{-\log q_a}\Big\rceil\le(P_0+\sigma+3)\,a^{-2c}\log(1/a)
$$

(up to the rounding $+1$) eventually, by $-\log q_a\ge2e^{-2\beta_a}\ge a^{2c}$ for a fixed $c\in(b,1/2)$. Take $k_j=2s_j$ even. With $2s_ja_j=T_j$ the number of available steps is $n_j=\lfloor(b_a+s_j)/(R_a+1)\rfloor\ge T_ja_j^{2c-1}/(3(P_0+\sigma+3)\log(1/a_j))$ eventually. Then (6.1) gives

$$
 C_j(k_j)\le\big(\sqrt{v_{n_j}}+a_j^{\sigma}\big)^2 .
$$

So $C_j(k_j)\le4a_j^{\sigma}$, and the test at rate $\sigma/\eta$, follow from the single estimate

$$
 v_{n_j}=\big\|\mathrm{Loc}^{(n_j)}B_{a_j}^\circ\big\|^2_{L^2(\nu_{a_j})}\le a_j^{\sigma}\qquad\text{with }n_j\approx T_ja_j^{2c-1}/\log(1/a_j)\ \text{steps}.   \tag{6.3}
$$

The prefactor is $v_0=\operatorname{Var}_{\nu_a}(B_a)\le M^2$, polynomial in $1/a$.

**FAILED.** I cannot prove (6.3), and I expect it to be false for chains one link wide. Reasons:

- (6.2) shows $v_n$ stays above $\|\psi\|^2$ (up to the tiny error) for the first $\approx\ell/(2a(R+1))$ steps, whatever the families are. Any gain must come from later steps and is bounded below by the unknown.
- **PROVED (the sweep factor of a Gaussian model; CHECKED numerically by the author on one mode).** Take the massive free scalar on $\mathbb Z^{1+d_\perp}$, lattice mass $\mu=am$, with time columns at even and odd transverse parity as the two chain families. The conditional mean of an even column given the odd ones is $D(p_t)^{-1}$ times the sum of its $2d_\perp$ neighbouring columns, with $D(p_t)=2d_\perp+\mu^2+2-2\cos p_t$. So one full sweep (even, then odd) multiplies the Fourier mode $(p_t,p_\perp)$ of a linear observable by $\big(\sum_{i}2\cos p_i/(2d_\perp+\mu^2+2-2\cos p_t)\big)^2=1-(\mu^2+p^2)/d_\perp+O(p^4+\mu^4)$. So the amplitude of a mode of physical momentum $p$ loses $a^2(m^2+p^2)/d_\perp$ per sweep, and its variance twice that. A sweep is two steps, and each step costs at least one unit of $s$ in (6.1), so at most $s/2=T/(4a)$ sweeps are available. The rate that (6.1) pays in physical time is therefore at most $a(m^2+p^2)/(2d_\perp)$, which tends to $0$ with $a$, while the true rate is $\sqrt{m^2+p_\perp^2}\ge m$.
- **ARGUED.** For the Wilson field the updates are also local in the transverse directions with range one. A reversible local update relaxes a mode of lattice wavelength $1/(ap)$ in about $(ap)^{-2}$ sweeps. Only $n_j\ll1/a$ sweeps are available. So (6.1) with one-link chains pays a physical rate of order $a$ at best.

Guide (floating point, not a proof step; `guide_checks.py`, $96\times24$ periodic lattice, $\mu=0.25$, block observable, margin 4):

| $s$ | $C(2s)$ | $\operatorname{Var}(S^sA)$ | $\operatorname{Var}(S^{2s}A)$ |
|---|---|---|---|
| 0 | 3.44 | 83.4 | 83.4 |
| 4 | 0.398 | 25.4 | 10.6 |
| 8 | 0.0504 | 10.6 | 2.61 |
| 12 | 0.00666 | 5.06 | 0.785 |

Every row satisfies (6.1) with a wide margin. The reflected correlation falls at $2m_{\rm lat}=0.499$ per unit $s$. The swept variance falls at $0.15$–$0.19$ per sweep in this range; its limiting rate is $2\times0.0615=0.123\approx2\mu^2$ per sweep. In lattice units the first rate is of order $\mu$ and the second of order $\mu^2$, which is the statement above with $\mu=am$.

**Result of Attempt 2.** (6.1) is the strongest positive bound I have for the unknown. Its prefactor is $\operatorname{Var}_{\nu_a}(B_a)\lesssim a^{-8p_B}$. Its rate is whatever (6.3) supplies. Nothing is proved about that rate for the Wilson law. To pay a physical rate the hidden blocks must have physical size, and then their conditional mixing is no longer one-dimensional. That is the cube estimate G29 (20), (39), which is open.

## 7. Attempt 3: regeneration across a retained seam

**PROVED** (what LS (14) pays at the one separation). In LS (14) the first term is $2M_AM_Gq_{a,N}^{D}$, $q_{a,N}=\tanh(N\beta_a)$, $D\le d\le(T_j+O(\ell))/a_j$, with $N$ the number of internal spatial bonds of the seam. Since $2e^{-2x}\le-\log\tanh x\le2e^{-2x}/(1-e^{-2x})$ and $\beta_a=(b+o(1))\log(1/a)$,

$$
 -D\log q_{a,N}=(T_j+O(1))\,a_j^{\,2Nb-1+o(1)},
$$

with $d/3-2\le D\le d$, so the constant is absorbed in the $o(1)$. The guaranteed physical rate is $-a^{-1}\log q_{a,N}=a^{2Nb-1+o(1)}$ at every separation.

- If $2Nb<1$ the rate tends to infinity. The term pays every rate at every $T_j\to\infty$, with any polynomial prefactor.
- If $2Nb>1$ the rate tends to $0$. At $T_j=\eta\log(1/a_j)$, or any $T_j=a_j^{-o(1)}$, the exponent itself tends to $0$ and $q_{a,N}^D\to1$. At longer separations the term becomes small, but never at a positive physical rate.

With $b=11/(3\pi^2)$: $2b<1$ because $3\pi^2>27>22$, and $4b>1$ because $\pi<3.2$ gives $3\pi^2<30.72<44$. So

$$
 \boxed{\ \text{at the calibrated slope a seam regenerates at this separation only if }N<\frac1{2b}=\frac{3\pi^2}{22}\approx1.35,\ \text{i.e. }N=1.\ }
$$

The one-bond seam is the deleted column of LS. A two-bond seam has guaranteed physical rate $a^{4b-1+o(1)}\to0$. The second term of LS (14), the exterior covariance, stays unpaid at every $N$.

**ARGUED** (the worst case is real). The constant $e^{-2N\beta}$ is a worst case over the retained links. For a single column the single-link weights are von Mises–Fisher weights $\exp\{\beta\chi(x\Sigma)\}$ with $\Sigma$ the staple sum, which are unimodal. Several sites with frustrated staples can still produce two wells separated by a barrier of order $\beta$, so a rate of order $e^{-c\beta}=a^{cb}$ per step is the correct order for a bound uniform in the retained field. A bound for larger blocks must therefore use the typical retained field, not the uniform one.

**Result of Attempt 3.** Uniform regeneration pays for exactly the integration already done. On the retained covariance it pays rate $0$.

## 8. A further device: lattice time differences

**PROVED.** Suppose $\psi_j=(1-T_{a_j})\phi_j$ for vectors $\phi_j$ (a one-step time difference of a primitive word). Then $\mu_{\psi}(d\lambda)=(1-\lambda)^2\mu_\phi(d\lambda)$, and since $\max_\lambda\lambda^k(1-\lambda)^2\le4/(k+2)^2$,

$$
 C_j(k)\le\frac{4a_j^2\|\phi_j\|^2}{(T+2a_j)^2},\qquad F_j(E)\le a_j^2E^2\|\phi_j\|^2 .          \tag{8.1}
$$

If $a_j\|\phi_j\|\le a_j^{\sigma/2}$, this is a genuine $O(a_j^\sigma)$ bound and the test passes at rate $\sigma/\eta$ for *every* $\eta>0$. By Theorem 1(d) the limit vector then has no weight below any energy: it is the zero vector. If $a_j\|\phi_j\|$ stays bounded below, (8.1) is $O(T^{-2})$ and pays no rate. More generally, whenever $a_j\|\phi_j\|\to0$ the first bound in (8.1) at a fixed site time gives $U\equiv0$. So this device gives a power of $a$ only when the word is null in the limit. It is the reflected-time form of G29, line 377. A difference over a fixed physical time $\tau$ (G29 (35)) gives $(1-e^{-\tau E})^2$, no power of $a$, and a nonzero vector.

## 9. Strongest bounds, and the first unproved step

All statements are for the scalar word, $R=\lfloor d/3\rfloor$ or the fixed radius of Corollary 2.2, at separation $T_j=a_jk_j$.

| bound for the retained covariance / weight | status | prefactor | separations | rate paid (physical) |
|---|---|---|---|---|
| $|K|\le\|\psi\|^2+\varepsilon_a(2\|\psi\|+\varepsilon_a)$, from (4.2) and LS (1) | PROVED | $\sup_jC_j(0)<\infty$ | all | $0$ |
| $F^{\rm retained}_a(E)=F_a(E)\pm\varepsilon_a(2\|\psi\|+\varepsilon_a)$ | PROVED | — | all $E$ | — |
| conditional terms of LS (9), (10a) | CITED, PROVED in LS | $a^{-8p_B-3}$ | all | $\gamma_a/3\ge\tfrac23a^{2c-1}\to\infty$ |
| seam term of LS (14) with $N$ bonds | PROVED here (§7) | $2M_AM_G\sim a^{-8p_B}$ | all | $a^{2Nb-1+o(1)}$; $\to\infty$ for $N=1$, $\to0$ for $N\ge2$ |
| exterior term of LS (14) | — | $M_AM_G$ (Cauchy–Schwarz) | — | $0$ |
| sweep bound (6.1) | PROVED | $\operatorname{Var}_{\nu_a}(B_a)\lesssim a^{-8p_B}$ | even $k$ | unproved; $O(a)$ in the Gaussian model |
| time-difference bound (8.1) | PROVED | $a^2\|\phi\|^2$ | all | $0$ unless the vector is null |

**The rate actually paid on the retained covariance is $0$.** The prefactor of the only unconditional bound is $\sup_jC_j(0)$.

**First unproved step (W).** For one scalar word with $U(s_0)>0$ at some grid time and one $E>0$:

$$
 \liminf_{j\to\infty}F_j(E)=\liminf_j\mu_j\big([e^{-a_jE},1]\big)=0.                     \tag{W}
$$

**PROVED** (what (W) is worth). (W) at $E$ implies $\rho([0,E))=0$. Indeed, on a subsequence with $F_j(E)\to0$, at a grid time $s$ and $\kappa=s/a_j-1$, splitting (1.1) at energy $E$ gives $C_j(\kappa)\le F_j(E)+e^{-E(s-a_j)}C_j(0)$. In the limit $U(s)\le e^{-Es}\sup_jC_j(0)$ for all grid $s$. A weight $w>0$ of $\rho$ on $[0,E']$, $E'<E$, would give $U(s)\ge we^{-E's}$, which is impossible for large $s$. Conversely $\rho([0,E))=0$ implies, by Theorem 1(f) and (2.3), $F_j(x)\to0$ for every $x<E$ along the whole sequence. So (W) is the continuum gap of this one vector and is the test (2.1) with a slow $T_j$. For the prescribed $T_j=\eta\log(1/a_j)$ the needed form is (2.5): $F_j(x)\le a_j^{\eta(m-x)-o(1)}$ on $[0,m]$. By §3 and Theorem 2 each of these is the same statement for the retained source.

Nonvanishing of the word, $U(s_0)>0$, is a separate input. I did not find it proved in the files I read.

## 10. Common mass, dense mixed algebra, scope

**PROVED, conditional on the stated inputs.** Let $\mathcal Z$ be a family of positive-time words (scalar or mixed). Assume:

1. (joint limit) one limiting functional for all reflected, time-translated concatenations of words of $\mathcal Z$ at grid times, with the positivity and continuity needed for reconstruction. This gives one Hilbert space, one $H\ge0$, and vectors $u_Z$ with $U_Z(s)=\langle u_Z,e^{-sH}u_Z\rangle=\lim_jC^Z_j(s/a_j-1)$. For scalar words this is the release (`Inputs.moments`). For mixed words it is the open input of LS, line 241.
2. (one-separation test, common rate) for each $Z\in\mathcal Z$ there are a subsequence $J_Z$ and integers $k^Z_j$ with $a_jk_j^Z\to\infty$ and $C^Z_j(k^Z_j)\le\exp[-m\,a_jk^Z_j+o(a_jk^Z_j)]$ on $J_Z$. Only $m$ is common.
3. (totality) the vectors $e^{-sH}u_Z$, $Z\in\mathcal Z$, $s\ge0$, span a dense subspace of $\Omega^\perp$.

Then $H\ge m$ on $\Omega^\perp$ and the vacuum is unique in this representation.

*Proof.* By Theorem 1(c),(d) each $u_Z$ lies in $\mathcal H_m=\operatorname{Ran}\mathbf 1_{[m,\infty)}(H)$. This is a closed subspace invariant under $e^{-sH}$. So the closed span in 3 lies in $\mathcal H_m$. A vector fixed by all $e^{-sH}$ and orthogonal to $\Omega$ lies in $\mathcal H_m\cap\ker H=0$. $\square$

Differences from the fixed-cutoff hypothesis of LS, lines 237–252: the subsequence, the separation and the $o(\cdot)$ may depend on the word; no prefactor uniform in $a$ and no bound on $C^Z_j(0)$ is needed (Theorem 1(c), remark iii); the test is needed on a total set only, not on every finite combination, because the conclusion is taken in the limit space where $\mathcal H_m$ is linear and closed. The inputs 1 and 3 are unchanged, and for the mixed algebra they are open.

**PROVED** (scope check with an independent factor). Let the field be the Wilson field times an independent factor $X$ with its own reflection-positive translation-invariant law, and let $X$ carry spectrum down to $0$ on $\Omega_X^\perp$. Scalar Wilson words do not read $X$. Their $C_j$, $\mu_j$, and every statement of §2–§9 are unchanged. If all scalar words pass the test, the conclusion holds on the closed span of the scalar vectors, which is $\overline{\mathcal H_{\rm scalar}}\otimes\Omega_X$. On $\Omega\otimes\Omega_X^\perp$ the operator $H=H_{\rm YM}\otimes1+1\otimes H_X$ has no gap. So hypothesis 3 is necessary and must be stated for the full local space. The check also applies to methods: if a bounded function of $X$ is added to the word, it is a retained variable for every chain family of §4, every bound of LS (3)–(10a) and of §4–§7 holds verbatim, and the retained covariance contains the massless covariance of $X$. So LS (3)–(14) and §4–§7 together cannot imply (15) or (W). A proof must use a property of the retained-link law itself.

**GUESSED** (not verified; I read no primary source in this session). The chain-family arguments use only a compact group, a bounded class function and reflection positivity. They hold verbatim for compact U(1) in four dimensions, where a massless phase at weak coupling is expected. If so, a proof of (W) must use the non-abelian group.

## 11. Checks and provenance

**CHECKED** (author, same session). I read the proofs of LS (1)–(3) and (6)–(8) line by line and re-derived (2), (3) and (8). I did not re-prove LS (6), (7), (10a) or (14) independently; Theorem 2, §3 and §5–§7 use them as inputs proved in LS, which no other model has checked. I compared the quantifiers with `Stage0.lean:208–241`. The floating-point script `<tmp> (log `guide_checks.log` beside it) tested (2.2), (2.3), (2.4) on random measures (largest ratios $1.0000000000000056$, $0.99941$, $0.99984$ against the bound $1$; the first excess is rounding), the numbers $2b=0.743$, $4b=1.486$, and the Gaussian sweep factor on one mode (agreement to 12 digits). These are guides. No proof step uses them.

No exact finite computation is used by a proof, apart from $3<\pi<3.2$. No Lean job was run and no Lean file was written, so there is no kernel or axiom output for this row. Nothing was committed, pushed or posted. No repository file was edited.

Not done: a Lean statement of Theorem 1(c)–(d) as a replacement for `massGap_of_expClusters`; a proof of $U(s_0)>0$ for the chosen word; any check by another model.

RESULT: PROVED that the one-separation test is equivalent to the tail-weight bound (2.5), implies the fixed-time continuum bound (2.6) with exact handling of rounding and of the link-to-site offset, accepts vanishing low components and rejects surviving ones, and with a slow separation is equivalent to the continuum gap of that vector (Theorem 1); PROVED that the retained source is the same reflected vector up to a superpolynomially small norm, for the column integration and for every chain of such integrations (Theorem 2), the sweep comparison (6.1)–(6.2), and that at the calibrated slope a uniform seam regenerates only for one bond ($N<3\pi^2/22$). FAILED to obtain any positive rate for the retained covariance: second integration, slow-variable projection, seam regeneration and time differences each return the same unknown or a rate tending to zero; the strongest unconditional bound has prefactor $\sup_jC_j(0)$ and rate $0$. The first unproved step is (W): vanishing of the low-energy spectral weight $F_j(E)$ of one nonzero scalar word for one $E>0$ (in the form (2.5) for the prescribed $T_j=\eta\log(1/a_j)$), which Theorem 2 shows is the same statement for the retained-link covariance.
