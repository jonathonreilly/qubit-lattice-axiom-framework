# Row 2238 · Neutral coherence: rank-one witnesses, replica blocks and the dephased twin

Provenance: Claude Opus 5.5 (high), laptop subagent, 2026-12-05. Record read at
`~/ym4d-lead/clone` commit `4d170dc06ca075a6e2c87a0ea4b78a1af1d85443`. Lane folder
`.claude/science/physics-loops/ym4d-hard-route-20261030` (below: "the lane").
No independent review of this note. The cited estimates (6), (12), (20)–(23) of
`library/cmte-opencrux-astra62.md` are written proofs by Codex gpt-6.2-astra
max, recorded as "not yet checked" in FINISH row 2203. Every result below that
uses them is conditional on them, and says so.

**Short answer.** No order-one lower bound on purity is proved here. The
rank-one witness, the replica form of the off-diagonal blocks and the closed
torus all reduce to one scalar: the excited sum
$s_+(u)=\sum_{i\ge1}(\lambda_i/\lambda_0)^u$ of the neutral transfer at the
required period. The cap contributes only a second nonnegative term. The
coherent picture and its dephasing in the chord labels have the same label law.
So no argument that reads only the label law can decide passing. These are
proved below. The first unproved step is the closed-torus bound
$\log(1+s_+(u))\le\tfrac12\log(625/457)$ (or $s_+\le4/21$, which passing forces).

## 0. Setting and notation

**CITED.** The test is `passingCutoffs` in
`lean/gapchain/GapChain/PurIo.lean`, lines 24–27: on every cube of side
$\ell L^k$, $457/625\le$ `purity` $\Gamma\,\beta_k\,(\text{side}/512)$. The
definition of `purity` is the ratio
$\operatorname{Tr}(P_0T^{2u})/\operatorname{Tr}(P_0T^u)^2$
(`lean/gapchain/GapChain/Purity.lean`, lines 24–28). The electric placement
$F=C^{1/2}W^2C^{1/2}$ on the neutral gauge-invariant space has the same nonzero
spectrum, with multiplicities, as the magnetic transfer $T_{\rm m}=WCW$
(`library/cmte-opencrux-astra62.md`, lines 29–45).

Fix a cube and the calibrated $\beta_k$. Write $\mathcal H$ for the neutral
gauge-invariant space. $F\ge0$ is compact, and $F^t$ is trace class for
$t\ge2$. Take an orthonormal eigenbasis $e_0,e_1,\dots$ with eigenvalues
$\lambda_0\ge\lambda_1\ge\dots\ge0$. Put $u=n/512$ and
\[
 x_i=(\lambda_i/\lambda_0)^u,\qquad s_+=s_+(u)=\sum_{i\ge1}x_i,\qquad
 Z_u=\operatorname{Tr}F^u=\lambda_0^u(1+s_+),\qquad \rho=F^u/Z_u .
\]
Then
\[
 P=\operatorname{Tr}\rho^2=\frac{1+\sum_{i\ge1}x_i^2}{(1+s_+)^2},\qquad
 \lambda_{\max}(\rho)=\frac1{1+s_+}.                                   \tag{0.1}
\]
Write $\theta=\sqrt{457}/25$, so $\theta^2=457/625$, and
$s_\theta=1/\theta-1$. (GUIDE decimals: $\theta\approx0.85510$,
$s_\theta\approx0.16945$, $\log(1/\theta)\approx0.156534$.)

**ARGUED (simple top eigenvalue).** `library/gap-wmix-solve-neon.md`, line 55,
records that the kernel of $P_0T^v$ is smooth, symmetric and strictly
positive. Jentzsch's theorem then gives a simple top eigenvalue with an a.e.
positive eigenfunction $\Omega_T$. The equality of nonzero spectra transfers
simplicity to $F$. Only §1.4 uses this.

## 1. The rank-one witness, exactly

For a unit cap $v$ and an integer $w\ge1$ put $c_i=\langle e_i,v\rangle$,
$\psi=F^wv/\|F^wv\|$ and
$\operatorname{Ov}(v,w)=\langle\psi,\rho\psi\rangle$.

**PROVED (1.1, spectral form).** With
$a_i=|c_i|^2\lambda_i^{2w}/\sum_j|c_j|^2\lambda_j^{2w}$, a probability vector,
\[
 \operatorname{Ov}(v,w)=\frac{\langle v,F^{u+2w}v\rangle}
      {\langle v,F^{2w}v\rangle\,Z_u}
 =\frac{\sum_i a_i x_i}{1+s_+} .                                       \tag{1.1}
\]
Proof: expand $v$ in the eigenbasis. Divide numerator and denominator by
$\lambda_0^u$. $\square$

**PROVED (1.2, the witness is sufficient).** $\operatorname{Ov}\le\lambda_{\max}(\rho)\le\sqrt P$
and $P\le\lambda_{\max}(\rho)$. Hence $\operatorname{Ov}\ge\theta$ implies
$P\ge457/625$. It also implies $s_+\le s_\theta$.
Proof: $\langle\psi,\rho\psi\rangle\le\|\rho\|_{\rm op}$. Next
$\lambda_{\max}^2\le\sum\lambda^2=P\le\lambda_{\max}\sum\lambda=\lambda_{\max}$.
Use (0.1). $\square$

**PROVED (1.3, the witness is not necessary; exact slack).** The two-level
density with eigenvalues $21/25,\,4/25$ has purity exactly $457/625$ and top
eigenvalue $21/25<\theta$ (integer facts kernel-checked, §8). So, as a
criterion on positive operators, the rank-one threshold is strictly stronger
than passing. The loss is small when the excited weights are small. Put
$\delta=x_1=\max_{i\ge1}x_i$. If $\lambda_{\max}(\rho)<\theta$ then
\[
 P<\theta^2\,(1+\delta s_\theta)=\tfrac{457}{625}(1+\delta s_\theta). \tag{1.2}
\]
Proof: $\sum x_i^2\le\delta s_+$, so $P\le f(s_+)$ with
$f(s)=(1+\delta s)/(1+s)^2$. For $0\le\delta\le1$,
$f'(s)$ has the sign of $\delta(1+s)-2(1+\delta s)=\delta-2-\delta s<0$.
$\lambda_{\max}<\theta$ means $s_+>s_\theta$. So $P<f(s_\theta)=\theta^2(1+\delta s_\theta)$. $\square$

**PROVED (1.4, the cap only matters at finite $w$).** The map
$w\mapsto\operatorname{Ov}(v,w)$ is nondecreasing. If $\lambda_0$ is simple and
$c_0\ne0$, its limit is $\lambda_{\max}(\rho)=1/(1+s_+)$. If $c_0=0$, the
limit is at most $x_1/(1+s_+)$.
Proof: $t\mapsto\log\langle v,F^tv\rangle$ is convex (a log of a positive
combination of exponentials). So $\log\langle v,F^{t+u}v\rangle-\log\langle v,F^tv\rangle$
is nondecreasing in $t$. In (1.1), $a_0\to1$ by dominated convergence when
$c_0\ne0$, because $\lambda_i/\lambda_0\le\lambda_1/\lambda_0<1$ and
$\sum|c_i|^2=1$. If $c_0=0$, all $x_i\le x_1$ in the support. $\square$

**ARGUED (a positive class with $c_0\ne0$).** For $v=C^{1/2}Wv'$ with $v'\ge0$
nonzero, $\langle v,F^tv\rangle=\langle v',T_{\rm m}^{t+1}v'\rangle$ and
$c_0\propto\langle v',\Omega_T\rangle>0$. This uses the positivity of §0.

**Consequence (PROVED from 1.1–1.4).** Over all caps with $c_0\ne0$ and all
$w$, the best overlap is exactly $\lambda_{\max}(\rho)$. The witness route is
therefore the top-eigenvalue statement $s_+(u)\le s_\theta$, plus a cap error
at finite $w$. A top eigenvector is the optimal cap. Its overlap is not an
independent unknown: it is $1/(1+s_+)$, a closed-torus quantity.

## 2. The budget after the bulk cancels

For $c_0\ne0$ put
$g_t=\sum_{i\ge1}|c_i/c_0|^2(\lambda_i/\lambda_0)^{2t}$, the cap's excited
weight after propagation $t$ relative to its vacuum weight.

**PROVED (2.1, exact split).**
\[
 \Phi(v,w):=-\log\operatorname{Ov}(v,w)
 =\underbrace{\log(1+s_+(u))}_{\text{closed torus}}
 +\underbrace{\log\frac{1+g_w}{1+g_{w+u/2}}}_{\text{cap term}\ \ge0} . \tag{2.1}
\]
Proof: $\langle v,F^tv\rangle=|c_0|^2\lambda_0^t(1+g_{t/2})$. In the ratio of
the two open cylinders the bulk $\lambda_0^{u}$ and the boundary factor
$|c_0|^2$ cancel exactly against the closed bulk $\lambda_0^u$ in
$Z_u=\lambda_0^u(1+s_+)$. The cap term is nonnegative since $g_t$ decreases in
$t$. $\square$

The witness passes iff $\Phi\le\log(1/\theta)=\tfrac12\log(625/457)$. The
"signed boundary free-energy difference after the bulk cancels" is the cap
term. Its sign is fixed: it is never negative. So no choice of cap can pay
for the closed-torus term. The residual against the threshold is
\[
 \log(1+s_+(u))+\text{cap term}\ \le\ 0.156534\ (\text{GUIDE decimal}).
\]

**PROVED (2.2, the replica reading of the closed term).** With
$h_j=\log(1+s_+(2^ju))$ and $P(t)=Z_{2t}/Z_t^2$,
\[
 \log(1+s_+(u))=\sum_{j\ge0}2^{-j-1}\bigl(-\log P(2^ju)\bigr),\qquad
 \tfrac12(-\log P(u))\le\log(1+s_+(u))\le-\log P(u).                   \tag{2.2}
\]
Proof: $-\log P(t)=2\log(1+s_+(t))-\log(1+s_+(2t))$ by (0.1) with
$\sum x_i^2=s_+(2t)$. Telescope with weights $2^{-j-1}$. The tail
$2^{-J-1}h_{J+1}\to0$ since $s_+(t)\to0$. The two-sided bound is
$1/(1+s)^2\le P\le1/(1+s)$ from (0.1). $\square$

So the witness's closed term, the replica purity and Fact PUR
(`library/gap-wmix-solve-neon.md`, line 138) all measure the same scalar
$s_+(u)$, within a factor two in the logarithm.

## 3. The off-diagonal blocks are a doubled-torus probability

Let $Q_A,Q_B$ be any orthogonal projections on $\mathcal H$ (for example
unions of joint chord-label projections $Q_\alpha$). Define
\[
 \Pr_{2u}(A;B)=\operatorname{Tr}(Q_AF^uQ_BF^u)/Z_{2u}
 =\operatorname{Tr}\bigl[(F^{u/2}Q_AF^{u/2})(F^{u/2}Q_BF^{u/2})\bigr]/Z_{2u}\ \ge0 .
\]
For commuting partitions this is the joint law of the two measurements at
antipodal times on the torus of period $2u$. Write
$\Pr_u(A)=\operatorname{Tr}(Q_A\rho)$.

**PROVED (3.1, block identity).**
\[
 \|Q_A\rho Q_B\|_{\rm HS}^2=P\cdot\Pr_{2u}(A;B)\ \le\ \Pr_u(A)\,\Pr_u(B). \tag{3.1}
\]
Proof: $\|Q_A\rho Q_B\|_{\rm HS}^2=\operatorname{Tr}(Q_A\rho Q_B\rho)$ by
cyclicity, which is $\operatorname{Tr}(Q_AF^uQ_BF^u)/Z_u^2$, and
$Z_{2u}/Z_u^2=P$. The upper bound is the factorization
$(Q_A\rho^{1/2})(\rho^{1/2}Q_B)$ used in (20) of the opencrux note. $\square$

**PROVED (3.2, consequences).**
1. *Exact purity formula.* With $p=p^{(u)}$ the single-period label law,
 \[
 P=\mathbb E_{\alpha,\gamma\sim p\otimes p}\,\kappa(\alpha,\gamma),\qquad
 \kappa(\alpha,\gamma)=\frac{\|Q_\alpha\rho Q_\gamma\|_{\rm HS}^2}{p_\alpha p_\gamma}
 =\frac{P\,p^{(2u)}(\alpha;\gamma)}{p_\alpha p_\gamma}\in[0,1].
 \]
 A pure state has $\kappa\equiv1$ on its support. The dephased state below has
 $\kappa=0$ off the diagonal. Passing means average block coherence
 $\ge457/625$ over two independent typical configurations.
2. *Necessary condition for passing (a refutation tool).* For every pair of
 projections,
 \[
 \Pr_{2u}(A;B)\le\tfrac{625}{457}\,\Pr_u(A)\Pr_u(B) .                  \tag{3.2}
 \]
 A single pair $A,B$ that violates (3.2) on a cube shows that this cube fails.
 In a gapped phase the antipodal slices of the doubled torus are nearly
 independent with marginals near $p^{(u)}$, so (3.2) is expected to hold
 (ARGUED, not proved).
3. *The unknown $X$ of (23) is $P$ times a probability.* With $\mathcal F$ the far
 typical pairs of (23), $X=P\cdot\Pr_{2u}(\mathcal F)$. So a lower bound on
 $X$ is a lower bound on $P$ times the doubled-torus probability that the two
 antipodal label configurations are far apart and both typical. Given (20),
 (6) and (12) (CITED, unreviewed), $\Pr_{2u}(\mathcal F)\ge1-2\delta_{2u}-e^{-c_\epsilon n^3}/P$.
 So $X$ is not a quantity independent of $P$; bounding it is the target itself.

**CHECKED (author, novelty against the lane).** The parity special case
($Q_A$ = parity sectors, $Q_B$ = a centre-flip Fourier mode) is
`library/gap-solve4-astra62.md` §7, lines 236–263 (FINISH row 1149).
The doubled-torus identity (3.1) for arbitrary projections, the formula
$P=\mathbb E_{p\otimes p}\kappa$ and the necessary condition (3.2) were not
found in targeted greps of the lane library for "antipodal", "rank-one
witness", "dephas" and "Rayleigh". That is a search record, not a priority claim.

## 4. What the near blocks and the tails cost any witness

Let $\psi$ be any unit vector (not only $F^wv/\|F^wv\|$).

**PROVED given (20) (CITED, unreviewed).** Let $\rho_{\mathcal N}$ be the sum of
the blocks $Q_\alpha\rho Q_\gamma$ over the near pairs of (20). The near
relation is symmetric, so $\rho_{\mathcal N}$ is self-adjoint. The blocks are
orthogonal in Hilbert–Schmidt space. Hence
\[
 |\langle\psi,\rho_{\mathcal N}\psi\rangle|\le\|\rho_{\mathcal N}\|_{\rm op}
 \le\|\rho_{\mathcal N}\|_{\rm HS}\le e^{-c_\epsilon n^3/2}.            \tag{4.1}
\]
A witness gets its overlap from the far blocks only, up to $e^{-c_\epsilon n^3/2}$.

**PROVED given (6), (12) (CITED, unreviewed).** With $Q$ the shell projection and
$\delta_u=\operatorname{Tr}((I-Q)\rho)$,
\[
 \bigl|\langle\psi,\rho\psi\rangle-\langle Q\psi,\rho Q\psi\rangle\bigr|
 \le2\sqrt{\delta_u}+\delta_u\le C_\eta e^{-c_\eta n/2}.                  \tag{4.2}
\]
Proof: split $\rho^{1/2}\psi=\rho^{1/2}Q\psi+\rho^{1/2}(I-Q)\psi$ and use
$\|\rho^{1/2}(I-Q)\|_{\rm op}\le\|\rho^{1/2}(I-Q)\|_{\rm HS}=\sqrt{\delta_u}$. $\square$

**PROVED (label-sparse witnesses fail; unconditional part).** For any label set
$A$,
\[
 \langle\psi,\rho\psi\rangle\le\bigl(\sqrt{\Pr_u(A)}+\|(I-Q_A)\psi\|\bigr)^2 . \tag{4.3}
\]
Proof: the same split, with $\|\rho^{1/2}Q_A\|_{\rm op}^2\le\operatorname{Tr}(Q_A\rho)$
and $\|\rho\|_{\rm op}\le1$. $\square$
So $\operatorname{Ov}\ge\theta$ forces $\|(I-Q_A)\psi\|\ge\sqrt\theta-\sqrt{\Pr_u(A)}$
for every $A$.

**PROVED given (22) (CITED, unreviewed).** Taking $y=0$ in (22) on a
face-disjoint set of $\ge c\,r$ chords gives
$\max_\alpha p_\alpha\le e^{Cn^3}(C/\sqrt{\beta})^{cr}\le e^{-c'n^3\log\beta}$
at late depths. So every set $A$ of at most $e^{c'n^3\log\beta/2}$
configurations has $\Pr_u(A)\le e^{-c'n^3\log\beta/2}$. A passing witness must
then put norm-squared at least $\theta-o(1)\approx0.855$ outside every such set.

## 5. The discriminator: a coherent density and its dephasing

For a density $\sigma$ on $\mathcal H$ put
$D(\sigma)=\sum_\alpha Q_\alpha\sigma Q_\alpha$ (dephasing in the joint chord
labels).

**PROVED.**
1. $\sigma$ and $D(\sigma)$ have the same joint label law, hence the same shell
 probabilities.
2. $P(D(\sigma))=\sum_\alpha\|Q_\alpha\sigma Q_\alpha\|_{\rm HS}^2\le\sum_\alpha p_\alpha^2\le\max_\alpha p_\alpha$,
 and $\lambda_{\max}(D(\sigma))\le\max_\alpha p_\alpha$. So every rank-one
 witness has overlap at most $\max_\alpha p_\alpha$ with $D(\sigma)$.
3. Choose unit vectors $f_\alpha\in\operatorname{ran}Q_\alpha$ for $p_\alpha>0$.
 The coherent density $|\Psi\rangle\langle\Psi|$,
 $\Psi=\sum_\alpha\sqrt{p_\alpha}f_\alpha$, has the same label law, purity one,
 $\kappa\equiv1$, and witness overlap one at $\psi=\Psi$.
4. The proofs of (20) and (22) use only the label law and the bound
 $\|Q_\alpha\sigma Q_\gamma\|_{\rm HS}^2\le p_\alpha p_\gamma$, which holds for
 every density (`library/cmte-opencrux-astra62.md`, lines 750–777). The tail
 estimates (6), (12) concern only the label law. So all of them hold
 equally for $\sigma$, $D(\sigma)$ and $|\Psi\rangle\langle\Psi|$.

**Consequence (PROVED, given (22) for the numeric size).** Any argument whose
input is only the joint chord-label law of the period-$u$ state cannot decide
passing. On the actual law the possible purities range from at most
$\max_\alpha p_\alpha\le e^{-c'n^3\log\beta}$ to $1$. For the actual $\rho$,
passing is equivalent to
$\|\rho-D(\rho)\|_{\rm HS}^2=P-P(D(\rho))\ge457/625-e^{-c'n^3\log\beta}$.
This is the label-basis generalization of the parity statement in
`library/gap-solve4-astra62.md`, lines 257–263 (FINISH row 1149).

**ARGUED (which picture is physical).** The weak-coupling vacuum is a magnetic
wavefunction concentrated near flat connections. In the Peter–Weyl basis it
is a coherent superposition with labels of size $\sqrt\beta$. For a pure
vacuum, $\kappa\equiv1$ and the doubled-torus pair law is $p\otimes p$. The
dephased picture describes a torus whose remaining time "records" the electric
labels. Which picture holds at period $u$ is decided by $s_+(u)$ alone, by
§§1–3. The label law does not decide it, by item 4.

## 6. Pricing on a fixed physical side

None of the following is a proof about the Wilson state. Each item says what
it is.

**PROVED in the free model; decimals GUIDE.** Take the one-loop Gaussian model:
three colours of free lattice photons, two polarizations each, energy
$E_k\approx|k|$ for the thermally relevant modes, zero modes excluded. Its
neutral transfer is a Fock transfer with
$1+s_+(t)=\prod_k(1-e^{-tE_k})^{-1}$. At aspect $n/u=512$ put
$a=2\pi/512$ and $S_1=\sum_{j\in\mathbb Z^3}e^{-a|j|}\approx8\pi/a^3$ (leading
Poisson term; the other terms are $O(a)$). Then
\[
 \log(1+s_+)\approx6\,\zeta(4)\,S_1\approx8.83\times10^7,\qquad
 -\log P\approx12\,\tfrac{\pi^4}{96}\,S_1\approx1.66\times10^8 .
\]
The allowances are $0.1565$ and $0.3131$. Output:
`cmteg-neutralcoh-opus/guide_numbers.out`. The residual global colour-singlet
condition changes these logarithms by $O(\log n)$ (ARGUED).

**ARGUED (relevance).** At period $u$ the thermally populated modes have
wavelengths of order $\ell/81$ or more in physical units. If $\ell/81$ is short
compared with the confinement length, those modes are perturbative at late
depth by asymptotic freedom, and the Gaussian price applies to leading order.
Then that side fails by a factor of about $10^8$ in the logarithm. So a passing
side must be long compared with the confinement length. The required input is
non-perturbative suppression of about $10^7$ perturbative infrared modes.

**GUESSED (free glueball gas model).** If the neutral spectrum near the bottom is a
free gas of particles of mass $m$ and degeneracy $d$, then
$s_+\approx d\,(512/2\pi)^3\int d^3\kappa\,e^{-\sqrt{\mu^2+\kappa^2}}$ with
$\mu=m\ell/512$. The witness's closed term fits the allowance only if
$\mu\gtrsim22.6$ ($d=1$), $24.5$ ($d=6$), $25.2$ ($d=12$). That is
$\ell\gtrsim1.2\times10^4/m$ (GUIDE decimals).

**PROVED in the free bosonic model (a cap term).** A Gaussian cap that squeezes
mode $k$ by $r_k$, $|r_k|<1$, has $|c_{2m}/c_0|^2=r_k^{2m}\binom{2m}{m}4^{-m}$
on that mode, so
\[
 1+g_w=\prod_k(1-r_k^2e^{-4wE_k})^{-1/2}\le(1+s_+(4w))^{1/2}.
\]
Hence the cap term is at most $\tfrac12\log(1+s_+(4w))$. For $w\ge u/4$,
$\Phi\le\tfrac32\log(1+s_+(u))$. In a gapped free model every Gaussian cap
therefore costs at most half the closed term, once $w\ge u/4$.
In the massless free model a cap whose Gaussian kernel $\omega'(k)$ is smooth
in $k$ (a cap "optimized at a shorter scale") has $|r_k|\to1$ as $k\to0$, since
$r_k=(\omega'(k)-|k|)/(\omega'(k)+|k|)$. The cap term increases in $r_k^2$, so
the envelope $r_k=\pm1$ is approached in the infrared. That envelope at
$w=\kappa u$ is $3\zeta(4)S_1[(4\kappa)^{-3}-(4\kappa+2)^{-3}]$: about
$4.9\times10^5$ at $\kappa=1$, $3.2\times10^3$ at $\kappa=4$, $15$ at
$\kappa=16$, $0.06$ at $\kappa=64$ (GUIDE decimals). In that model a local cap
needs $w$ of order $60u$, and the closed term fails anyway.

**Residual against the threshold (no Wilson estimate).** For the actual
neutral Wilson transfer at late $\beta_k$ on one fixed $\ell$: needed
$\log(1+s_+(u))+\text{cap term}\le0.1565$; proved: both terms $\ge0$, the cap
term $\to0$ as $w\to\infty$ for $c_0\ne0$, and nothing about $s_+(u)$ beyond
$s_+\ge0$. The off-diagonal family priced on the actual state is the near
family of (20), at most $e^{-c_\epsilon n^3}$, and its effect on any witness,
(4.1). No far family is priced on the actual state.

## 7. What a failure rules out

- **One cap $v$ at one $w$:** only that pair. $\operatorname{Ov}$ is nondecreasing in $w$ (1.4).
- **All caps with $c_0\ne0$, all $w$ (the rank-one class):** collectively
 equivalent to $\lambda_{\max}(\rho)\ge\theta$. A failure of this class does not
 refute the Wilson purity bound. By (1.2) it bounds $P<\frac{457}{625}(1+x_1s_\theta)$, so it refutes
 passing only up to relative slack $x_1s_\theta\le0.17\,x_1$.
- **Label-sparse witnesses** (norm concentrated on at most
 $e^{c'n^3\log\beta/2}$ configurations): ruled out at late depth, given (22).
- **Witnesses reading only near blocks or only atypical labels:** ruled out,
 given (20), (6), (12).
- **Any argument that uses only the joint chord-label law:** cannot decide
 passing (§5). This rules out a class of methods, not the bound.
- **Local Gaussian caps on the perturbative sector:** fail in the free model
 for $w\lesssim60u$. GUIDE only for Wilson.
- **The Wilson purity bound itself:** not refuted. Finitely many failing cubes
 would not refute an infinite passing set anyway.

## 8. Checks and records

**CHECKED (Lean 4.36.0 kernel on the Mac mini).** File
`/Volumes/SANDISK SSD/lean-replay/r2238/Row2238.lean` (copy:
`cmteg-neutralcoh-opus/Row2238.lean`). Plain `decide`, no `sorry`, no
`native_decide`. One thread, `-M 4000`. `memory_pressure` reported 65 percent
free before launch. Output, verbatim:

```text
Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
'Row2238.twoLevelPurity' does not depend on any axioms
'Row2238.topBelowWitness' does not depend on any axioms
'Row2238.factPurEdge' does not depend on any axioms
```

They check $21^2+4^2=457$, $21^2<457$ and $625(21^2+4^2)=457\cdot25^2$, the
integer content of (1.3) and of the Fact PUR edge $s_+=4/21$.

**GUIDE (floating point, not a proof step).** `guide_numbers.py` and its output
`guide_numbers.out` in `cmteg-neutralcoh-opus/`, run with `nice`, one BLAS
thread, under 100 MB.

**Not checked.** No independent reader has checked this note. The cited
estimates (6), (12), (20)–(23) are unreviewed written proofs (row 2203). The
free-model statements are standard Gaussian algebra written out here, not
re-derived by a second method. The physical relevance claims in §6 are ARGUED
or GUESSED as labelled.

RESULT: PROVED (generic, any positive neutral transfer) that the rank-one witness overlap equals $(\sum_ia_ix_i)/(1+s_+)$, is at most $\lambda_{\max}(\rho)=1/(1+s_+)\le\sqrt P$, is nondecreasing in the propagation $w$ and tends to $1/(1+s_+)$ for every cap with nonzero vacuum overlap; that after the bulk cancels $-\log\operatorname{Ov}=\log(1+s_+(u))+\log[(1+g_w)/(1+g_{w+u/2})]$ with both terms nonnegative, so no cap pays for the closed term; that the witness threshold is strictly stronger than passing (spectrum $21/25,4/25$, Lean-checked integers) but loses only the relative slack $x_1s_\theta$; that $\|Q_A\rho Q_B\|_{\rm HS}^2=P\cdot\Pr_{2u}(A;B)\le\Pr_u(A)\Pr_u(B)$, giving $P=\mathbb E_{p\otimes p}\kappa$, the necessary condition $\Pr_{2u}(A;B)\le\frac{625}{457}\Pr_u(A)\Pr_u(B)$ and $X=P\cdot\Pr_{2u}(\text{far typical})$; and that the dephased twin $D(\rho)$ has the same label law but purity at most $\max_\alpha p_\alpha$, so label-law-only arguments cannot decide passing. Given the unreviewed (6), (12), (20), (22): near blocks, atypical labels and label-sparse witnesses contribute at most $e^{-cn^3/2}$, $C e^{-cn/2}$ and $e^{-c n^3\log\beta/2}$. Priced only in models: the one-loop Gaussian closed term at aspect 512 is about $8.8\times10^7$ against the allowance $0.1565$, and a free glueball gas needs $m\ell/512\gtrsim22.6$. FAILED: no lower bound on purity and no subthreshold upper bound on the actual Wilson state; no far-block family priced on it. First unproved step: the closed-torus bound $\log(1+s_+(u))\le\frac12\log(625/457)$ (equivalently, within a factor two in the logarithm, the purity itself) for the neutral Wilson transfer at $\beta_k$ on one fixed side $\ell$ along infinitely many $k$.
