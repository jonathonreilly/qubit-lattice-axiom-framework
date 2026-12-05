# Repo search

Row 1729. Codex cross-provider research check of Claude Fable 5.2's row 1724 at `5218b73f0615ea51b8317f625d2b2bfffc6cf02c`. Queue assignment: gpt-6.2-astra, xhigh. This note grants no status. Line numbers without a filename refer to [row 1724](gap-largen-t1-fable.md).

The lead searched main and PRs 10114, 10133, 10134 and 10141. The November 8 digest covers other targets. I checked its closest plaquette hit, PR 10114, `MASS_GAP_LOCAL_BLOCK_ASTRA.md` 106–149. It estimates a one-time-step correlation. The main-branch noncompact Wilson-loop curvature note, lines 120–145, estimates a Maxwell covariance by a Hessian bound. Neither gives the response equation here. There is no row-specific prior note or competing registry entry for this check.

The direct inputs are [row 1708](gap-largen-build-fable.md), lines 48–91 and 159–199, and [check 1715](gap-largen-build-fable-check-astra62.md), §§1, 4–6. The former supplies the summed finite-rank identity. The latter checks its coefficients and gives the two diagnostics. The earlier [SU(2) calculation](gap-loop-eq-opus.md), lines 35–70, covers the one-loop Pauli contraction. The [literature record](prior/gap-lit-loops.md), entry on Jafarov's Theorem 8.1, credits the finite-rank master loop equation. [Check 1727](gap-largen-ps7-fable-check-astra62.md), §6, already corrects the source count and the passage to a planar derivative. I use that correction below. Row 1730 owns the follow-on centre and multiplicity problems. This file checks what row 1724 hands to them.

I searched the outline chunk index, its obligations, and the CA-I index for the loop equation, Schwinger–Dyson identity, planar moments, large rank, spectator, long-word and response terms. The nearby outline passage at 28179–28210 tracks the derivative of a cutoff law in Gaussian coordinates. Lines 31871–31882 explain the separate gap test. CA-I 42790–42812 assumes bounds on a background current. None supplies the Wilson loop-sequence estimate. Credit for these passages belongs to Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, at `31a47c543775`.

**Plan.** Check the unsummed Haar identity and its source, recompute both ranks, then check each norm estimate, the floor, the restricted centre norm and the two proposed open inputs. **PROVED** denotes a written argument, including an implication with its hypotheses. **CITED** identifies prior work. **ARGUED** and **GUESSED** mark claims that lack a proof here.

## 1. Which links obey the identity? Lines 38–78

**Lemma 0 and source support — HOLDS AFTER CORRECTION (PROVED).** Write $K_e(dU)=Z_e^{-1}e^{S_e}dU$ for the conditional probability on the active link, given all other links. Orient each incident plaquette through $+e$. Let $L_e f=\sum_a(d_a^2f+d_aS_e\,d_af)$ and $\Gamma_e(f,H)=\sum_a d_af\,d_aH$, bilinear even for complex traces. The Haar integral of $\sum_a d_a(e^{S_e}Y\,d_af)$ is zero. Thus

$$
 K_e(Y L_e f+\Gamma_e(f,Y))=0. \tag{1}
$$

This works for any staples, hence for fixed exteriors and holes wherever the two laws have the same Wilson conditional kernel on the full configurations. Subtraction preserves (1). For $\rho=\mathrm{Cov}_\mu(\,\cdot\,,g)$, apply (1) with $Yg$ and subtract the mean times (1). The right side becomes $-E_\mu[Y\Gamma_e(f,g)]$. An insertion independent of $U_e$ gives zero there even when it is merely bounded. The displayed derivative at an insertion link requires differentiability there (or a weak derivative and a defined pairing). For a general bounded insertion use the residual $\rho(Y L_e f+\Gamma_e(f,Y))$ at that link.

For two exteriors, (1) gives zero on all common integrated links with the shared full-configuration kernel. If exterior variables are eliminated first, changed staples can create a source in the adjacent collar. An exterior-only observable may also change its value on a frozen link. Zero residual does not require zero response at the link. Conditioning on a hard good event is a separate operation. A smooth cutoff $\chi$ inserts $Y\Gamma_e(f,\chi)$ on *every* link the cutoff reads. The unconditioned moment assumption used later avoids that term. It does not derive an identity on a law conditioned to be good.

**Distinguished-loop identity (SD′) — HOLDS AFTER CORRECTION to the proof (PROVED for the Wilson responses).** Line 74 substitutes $fY$ into (H). This yields $Y L_e f+f L_e Y+2\Gamma_e(f,Y)$. The desired identity contains $Y L_e f+\Gamma_e(f,Y)$. Use (1), differentiating $Y\,d_af$, with $f=\mathrm{tr}\,U_{\ell_1}$. For the broader definition using (H) alone one can recover (1). Disintegrate the finite signed measure against its total variation marginal on the other links. Testing (H) with products of an exterior test and a fibre test gives $L_e^*\nu=0$ on almost every fibre (use a countable $C^2$-dense set of fibre tests). Relative to Haar measure this is

$$
 \operatorname{div}\big(e^{S_e}\nabla(e^{-S_e}\nu)\big)=0
$$

in distributions. Elliptic regularity for a smooth elliptic operator on the compact Lie group gives a smooth density for $u=e^{-S_e}\nu$ (**CITED** for this abstract extension). Testing with $\bar u$ gives $\int e^{S_e}|\nabla u|^2=0$. Connectedness gives a constant. Each signed fibre is consequently a multiple of $K_e$. The Wilson cases above require only Haar invariance.

For clarity, the two-index contraction in the metric $-\mathrm{Tr}(XY)$ is
$-\delta_{il}\delta_{jk}+\delta_{ij}\delta_{kl}/N$. Trace-dual matrix units give the first tensor. Removing $iI/\sqrt N$ gives the second. Applying the tensor twice within the distinguished trace gives $-Nn f$, $-N\sum_{x\ne y}\epsilon_x\epsilon_y f'f''$ and $t_1^2f/N$, with ordered pairs. Applying it across a spectator gives

$$
 \Gamma_e(f,f_i)=N^{-1}\left[-\sum_{x,y}\epsilon_x\epsilon_y\,\mathrm{tr}\,m_{xy}
                                  +t_1t_i f f_i\right].
$$

Constant shifts only affect the undifferentiated spectators. The action differentiates the positive plaquette trace minus its inverse. The exchange contraction thus gives the minus deformation followed by subtraction of the plus deformation. The scalar contraction gives $+f(\mathrm{tr}\,p-\mathrm{tr}\,p^{-1})$ with the same $\beta\epsilon_x/2$ after division by $N$. These coefficients give lines 65–70. Opposite orientations cancel the cut letters in the split or merger. With raw trace spectators, summing the distinguished identities counts each ordered cross pair once and recovers row 1708. For shifted spectators one must first expand the constants by multilinearity. Restoring the central generator for $U(N)$ removes the three scalar contractions, including the entire spectator trace-product term.

**Exact test specified before execution.** In one plaquette, put $q_j=\mathrm{Tr}(V^j)/N$, $q_0=1$. Test both signs of the marked power, several spectators with constant shifts, and the four-copy row at rank two. Every coefficient through order three in the unnormalised Gibbs expectation must vanish. Dropping a scalar contraction, a merger, or the action drift must give a nonzero rational coefficient somewhere. I use character tensor multiplicities for Haar integration, a different path from the author's Weyl integration. The hand proof above bears the general claim.

### Exact SU(2) and SU(3) recomputation

**HOLDS at both ranks in the tested cases.** The program used exact Gaussian rationals for the basis tensor and exact rational character polynomials for the integrated rows. Here are the results. The last six entries count row/order pairs that fail if the indicated term is omitted. A row/order pair is one choice of marked power, spectators and Taylor coefficient.

| Rank | Tensor entries checked | Zero row/order residuals | Self | Split | Merger | Spectator scalar | Action deformation | Action scalar |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SU(2) | 16 | 88/88 | 54 | 36 | 42 | 38 | 39 | 0 |
| SU(3) | 81 | 88/88 | 70 | 44 | 54 | 51 | 59 | 51 |

The zero in the last SU(2) column is required. Every trace there equals its inverse trace. At SU(3), for $k=1,Y=1$, order one, the self, deformation and action scalar on the right give $1/18,1/2,-1/18$. As a hand check at either rank, take $k=1,Y=q_{-1}$ at order zero. Haar orthogonality gives $E q_1q_{-1}=1/N^2$. The three surviving terms on the right are $1/N^4,\ 1/N^2,\ -1/N^4$. This tests both signs of the merger contraction.

For reproduction, $H=N^2(q_1+q_{-1})/2$. For marked power $k$, $h=|k|$, $s=\operatorname{sign}k$, and spectators $Y=\prod_i(q_{u_i}+b_i)$, the program integrates the following equality against $e^{\beta H}dV$:

$$
\begin{aligned}
 hq_kY={}&(k^2/N^2)q_kY-hY\sum_{j=1}^{h-1}q_{sj}q_{k-sj}\\
 &+N^{-2}\sum_i k u_i(q_kq_{u_i}-q_{k+u_i})Y_i\\
 &+(\beta k/2)Y[\,q_{k-1}-q_{k+1}+q_k(q_1-q_{-1})\,].
\end{aligned}
$$

Equality means equality of integrals. At order $r$, multiply the constant part by $H^r/r!$ and the drift by $H^{r-1}/(r-1)!$, with zero drift at order zero. The partition function cancels. Newton's identities give the power traces as polynomials in the fundamental character and its dual. For SU(2), multiplication by the fundamental moves the integer highest weight by $+1,-1$. For SU(3), multiplication by the fundamental changes the Dynkin labels by $(1,0),(-1,1),(0,-1)$. The dual reverses these steps. Discard a negative label. The coefficient of the trivial representation is the Haar integral. The separate tensor test uses the real skew and imaginary symmetric off-diagonal generators and $i\,\mathrm{diag}(1,\ldots,1,-j,0,\ldots)$, divided in the contraction by their squared lengths $2$ and $j(j+1)$.

The runnable code also appears at the end of this note. The scratch runner and log are `check.py` and `check.log` in `/tmp/sa-gap-largen-t1-fable-check-astra62.gsFkzN/`. Runner SHA-256: `176160a6aeeb4d87b04ee4813bbe09196f060773c32bf922adf495b55f78ea27`. CPython and SymPy performed the calculation. No Lean kernel or compiled proof evaluator was used. The finite tests are diagnostics. The general identity rests on (1) and the trace contraction.

## 2. The centred and sourced equations. Lines 80–105, 230–244

**Proposition E and locality — HOLDS AFTER CORRECTION to its input, as in §1 (PROVED).** Put $x_\ell=q_\ell-W_\ell$, $q_\ell=\mathrm{tr}\,U_\ell$, $\delta_Y(\ell)=\rho(x_\ell Y)$. Expand both products at a split and at a plaquette attachment. Their constant terms, together with the single-trace terms of order $N^0$, give $\rho(Y)n(W-F_\beta^e(W))=0$. Their two first variations give (84–86), including $(W_p-W_{p^{-1}})\delta_Y(\ell)$. The product of the two variations gives exactly $E_{\rm up}$. Keeping all three finite-rank contractions gives $E_N$ in line 96. In particular the top-level diagonal is $t_1(t_1+\sum_{i\ge2}t_i)/(nN^2)$. The lower-level scalar terms remain. With an insertion the source has the **plus** sign $E[Y\Gamma_e(q_\ell,g)]/(nN)$ after solving for $\delta_Y$. For fixed exteriors and for rough $g$ use the support and regularity statements of §1.

**The identification with line 1 of (RESP) — FAILS as printed; the finite-rank formula HOLDS AFTER CORRECTION (PROVED).** Let $h$ be the source word, $g=\Re(cq_h)$, $|c|=1$, with $\rho=N^2\mathrm{Cov}(\cdot,g)$, $Y=1$. Let $A_x,B_y$ be the two holonomies read from the generator slots. Conjugating the source reverses its derivative sign. The exact source for $D^e$ is

$$
 \frac{1}{2n}\sum_{x,y}\epsilon_x\epsilon_y\,
 E[\,\bar c\,q(A_xB_y^{-1})-c\,q(A_xB_y)\,]
 +\frac{t_\ell t_h}{2n} E[\,q_\ell(cq_h-\bar c q_{h^{-1}})\,]. \tag{2}
$$

Here $q(A)=\mathrm{Tr}(A)/N$. There are $n\,n_e(h)$ pairs. The exchange coefficient sum is at most $n_e(h)$. For general $c$, multiply the bound by $|c|$. Line 241's extra divisor $n$ is false, as check 1727 §6 already found. An exact 4D example uses Haar links at $\beta=0$, $N=3$, $\ell=h=p^4$, $c=1$. The exchange term is $2(1-E q_{p^8})=2$, whereas $n_e(h)/n=1$. The plaquette is Haar, and a centre rotation forces $E q_{p^8}=0$.

The scalar part of (2) factorises, *if* the required limit exists, to $i\,t_\ell t_h W_\ell\Im(cW_h)/n$. The printed real part gives the wrong parity. With an inversion-even real plaquette background and a differentiable planar family satisfying the **sourced** Maxwell row, the odd term of $D^e-D_0^e$ cancels this scalar upon passing to $D_0^e$. At a source link that row need not be homogeneous. Finite-rank errors small relative to a weighted norm need not vanish as $N$ tends to infinity in the scaled covariance. First-order factorisation, convergence of the derivatives and membership in the planar response class still need proof. This is a finite-rank hierarchy with a local source. It supplies no equality between two limiting objects by itself.

## 3. Every error bound. Lines 107–134

**Proposition B — HOLDS (PROVED).** Use unreduced words as specified in line 38, $\beta\ge0$, and $0<\eta\le1$. Omit an empty *centred loop*, whose factor is identically zero. The empty *sequence* has response zero. For a sequence of $k\ge1$ nonempty loops the weight and norm are

$$
 w(s)=\eta^{k-1}e^{m\lambda(s)}\prod_i\frac{a^{h_i}}{h_i^2},\qquad
 \Psi=\sup_{s}\frac{|\psi(s)|}{w(s)} .
$$

Here $\lambda(s)$ is the largest site value on the sequence. The supremum includes **all** sequences of positive length. It does not compare an error with the response in its own row, which can vanish.

Put $h=|\ell_1|$, $h_i=|\ell_i|$, $n_i=n_e(\ell_i)$. For a nonzero split with daughter lengths $j,j'$, the ratio of weights is at most $\eta a^{j+j'-h}h^2/(jj')^2$. With equal signs $h=j+j'$. With opposite signs $h=j+j'+2\le2(j+j')$. Both ratios are at most $16\eta/\min(j,j')^2$. For fixed $x$ and fixed sign of $y$, its distance along the word determines $j$. There are at most two positions for a given minimum, hence at most four for both signs. Summing gives $64\zeta(2)\eta<106\eta$. Division by $n$ averages over $x$. Each of the 12 current attachments costs at most $(\beta/2)\eta a^4e^m/16$. Each added site lies within sup-distance one of a site of $e$. Thus the stated $C_{\rm up}=106+3\beta a^4e^m/8$ works at **every** length.

The following bounds are in units of $w(s)\Psi/N^2$. Write $c_j=\sup_{u\ge2}u^j a^{-u/2}$. Deleting one loop of length $u$ costs at most $u^2a^{-u}/\eta$ in the weight. Splits, mergers and deletions do not increase the spatial maximum. In the table, a constant means a factor $W$ of modulus at most one.

| Part of $E_N$ | Bound | Reason |
|---|---:|---|
| Self, centred | $L$ | $t_1^2/n\le h$ |
| Self, constant | $c_3/\eta$ | Delete the marked loop and use $h^3a^{-h}\le c_3$ |
| Merger, centred | $4L^3/\eta$ | Its length $u$ is $h+h_i$ or $h+h_i-2$, so $u\ge(h+h_i)/2$. The ratio is at most $4h_i^2/\eta$. Sum $n_i h_i^2\le L^3$ |
| Merger, constant | $L c_2c_3/(2\eta^2)$ | Delete both loops, absorb $n_i\le h_i$ into $h_i^3a^{-h_i}$, and sum at most $L/2$ spectators |
| Spectator current, both centred | $L$ | $\sum_{i\ge2}\lvert t_1t_i\rvert/n\le\sum_{i\ge2} n_i\le L$ |
| Spectator current, marked constant | $L c_2/\eta$ | Delete the marked loop |
| Spectator current, spectator constant | $L c_3/(2\eta)$ | Delete loop $i$ and absorb $n_i$ into $h_i^3a^{-h_i}$ |
| Spectator current, both constant | $L c_2c_3/(2\eta^2)$ | Same two deletions as the merger |

For $L\ge2$, $L\le L^3/4$ and $1\le L^3/8$. The sum is bounded by $C_N L^3/\eta^2$ with the printed $C_N=5+(c_2+c_3+c_2c_3)/4$. These are row sums from local counting. Neither the number of sites nor the shape of a hole enters them. A short input row can read longer outputs. Replacing $\Psi$ by a supremum only up to $L$ would change the assertion.

## 4. Pinning, truncation and the floor. Lines 136–176

**A priori moment bound — HOLDS (PROVED).** For $1\le\sigma\le Q$, Hölder gives $E\prod_{i=1}^{\sigma}|x_i|\le\prod_i(E|x_i|^Q)^{1/Q}\le\epsilon^\sigma$, also for repeated loops. Bound $F$ by its supremum. Subtract two probability laws satisfying the bound, or multiply by $g-Eg$, to obtain $\tau=2$ or $2\|g\|_\infty$, respectively. The case $\sigma=0$ controls total variation. For $0<\epsilon\le1$, the proposed probability tail makes the two contributions to the $Q$-th moment at most $(\epsilon/2)^Q$ each if $Q\log(4/\epsilon)\le cN^2$. This implication needs a tail about $W$ in the actual law, uniform over the stated exteriors. Check 1715 §5 explains the missing bias estimate when concentration is only about the finite-rank mean.

The distinction from hard pinning can be tested inside the model. Take SU(2), $\beta=0$, one Haar plaquette, $q=\mathrm{tr}\,U_p$, $W_p=0$. The contraction gives $L_e q=-3q/2,\ \Gamma_e(q,q)=(1-q^2)/2$. Hence $L_e(q^2)=1-4q^2$. Condition on $|q|\le1/4$, an event of positive probability. The conditional expectation of $L_e(q^2)$ is at least $3/4$. Even this one good trace changes the equation on its links. A pinning event alone cannot justify using (H) inside it.

**Theorem R and its $N^{2/3}$ floor — HOLDS as a conditional bound (PROVED).** Use a stability constant $\kappa$ for which $\eta=(4\kappa C_{\rm up})^{-1}\le1$. One may enlarge $\kappa$ to at least one before choosing the other constants. Fix $\beta,m>0$ (the same proof covers $\beta=0$), $a>1$, the bounded planar solution, and this stability constant independently of the volume, rank and exterior. Set

$$
 b=(\eta^2/(4\kappa C_N))^{1/3},\quad L=\lfloor bN^{2/3}\rfloor,\quad
 N_0=16\sqrt{\kappa C_N}/\eta,\quad C_A=4c_3+36\beta c_2 .
$$

Then $N\ge N_0$ gives $L\ge4$. Take $K,\epsilon,Q$ as in line 155. Keep the response $\psi(s)=\rho(x_s)$ for sequences in $G$ with at most $Q$ short loops. Set it to zero elsewhere.

1. For each short loop use $b_\ell=\epsilon$, and for each loop longer than $K$ use $b_\ell=2$. Both satisfy $b_\ell\le \eta a^{|\ell|/2}/|\ell|^2$. The moment bound controls any retained row by $\tau\prod b_\ell$. It follows that $\|\psi\|_w=\Psi\le\tau\eta$. For fixed spectators $Y$, any marked slot is bounded by $2\tau B_Y,\ B_Y=\prod_{i\ge2} b_{\ell_i}$, by treating that slot as a bounded test. If $Y$ alone breaches the mask then the whole slice vanishes.
2. If $s\subset G,\ e\in G_0,\ |s|\le L$, every output stays in $G$ and has at most $k+1\le L/2+1\le Q$ loops. Thus the mask preserves the **whole** equation. Section 3 makes the weighted residual at most $(C_{\rm up}\eta+C_NL^3/(\eta^2N^2))\Psi\le\Psi/(2\kappa)$.
3. On any other row with nonzero slice, the absolute coefficients of $I-D^e$ sum to at most $1+2(n-1)+6\beta+12\beta$. The two drift counts include both orientations and both linear terms in the trace product. The $2\tau B_Y$ estimate gives a weighted residual at most

   $$
    \tau(4h+36\beta)h^2a^{-h}a^{-|Y|/2}e^{-m\lambda(s)}
    \ \le\ C_A\tau a^{-|s|/2}e^{-m\lambda(s)}.
   $$

   Here $|Y|$ counts spectator letters. If $|s|>L$ use the length factor. Otherwise $e\notin G_0$ or a link of $s$ is outside $G$. The row touches $V$. With $R=\mathrm{dist}(s_0,V)$ and $\lambda(x)=(R-\mathrm{dist}(x,V))_+$ one has $\lambda(s)=R$ on that row and $\lambda(s_0)=0$. If $V$ is empty use $\lambda=0$ and discard the boundary term.

4. For each fixed $Y$, $\delta(\ell)=\psi(\ell,Y)$ is bounded, even if $k$ varies between slices. It is zero at the empty loop. Apply (PS-Lip) with $x\mapsto\max(\lambda(x),\lambda(Y))$, taking $\lambda(Y)=0$ for no spectators. The spectator factor in $1/w$ is constant on the slice. Take the supremum over slices. For $B=\max(e^{-mR},a^{-L/2})$ this gives $\Psi\le\max(\Psi/2,\kappa C_A\tau B)$, hence the claimed bound (157) at $s_0$.

Precisely, $e^{-(\log a)bN^{2/3}/2}\le a^{-L/2}\le\sqrt a\,e^{-(\log a)bN^{2/3}/2}$. This is an upper estimate on the residual response at large separation, with a length-dependent prefactor for the measured sequence. It supplies no positive lower bound on the response. At fixed rank the estimate leaves a nonzero upper bound as $R\to\infty$. The geometric uniformity is conditional on uniform (PS-Lip) and the specified full-law (AP) with its $\tau$. Neither input is proved for 4D weak-coupling Wilson theory.

## 5. Check 1715's diagnostics. Lines 178–184

**Zero planar moments and long words — HOLDS (PROVED).** The split formula is additive for every $W$, including $W_{\ell'}=0$. Its quadratic residual gains one factor of $\eta$ in the global norm. A zero linear coefficient causes no division by zero. For odd $j\ge3$, check 1715 §6 gives SU matrices with the same first $j-1$ power traces and distinct $j$-th traces. Repeat the complete sets of $j$-th and $(j+2)$-th roots to the common rank $j(j+2)$. Their determinants are one, and their $j$-th traces are 1 and 0. Theorem R uses only $|x_\ell|\le2$ past $K$, so this example respects the estimate. Choose $K$ from the stated inequality $2h^2a^{-h/2}\le\eta$ for every $h>K$. The logarithmic scale in line 182 describes its leading order only.

**Common sign — HOLDS AFTER CORRECTION (PROVED).** Let $X_x=W_x+cZ$, $c=\min(\epsilon/2,1/N)$, with one fair sign. Then $\mathrm{Cov}(X_x,X_y)=c^2$ at all separations. Taking the bounded insertion $g=(X_y-W_y)/c=Z$ gives response $c$ at any $x$. It also gives zero response to the product of two centred sign variables. This shows exactly what pinning alone permits. The example supplies no Wilson conditional law and no vanishing single-loop residual. For instance, at $\beta=0$ a simple plaquette has $n=1$, no split, and $D^e\delta(p)=0$. A constant value $\delta(p)=c$ has residual $c$. The claim in line 184 that this example has zero residual **FAILS**. Vanishing of one level-two response also leaves the finite-rank contractions to check.

If a Wilson response actually has the pinning, homogeneous interior rows **and** (PS-Lip), (157) bounds its plaquette value by $\kappa C_A\tau a^4\max(e^{-mR},a^{-L/2})/16$. For $c=1/N,\tau=2$, the floor falls below the required scale at large $N$, and depth greater than $m^{-1}\log(\kappa C_Aa^4N/8)$ excludes this value once the floor term is also small enough. This is a test of the joint hypotheses. It neither realizes the sign law as a Wilson law nor excludes all responses below the floor.

## 6. The centre row and the restricted class. Lines 201–210, 220–274

**Group dependence — HOLDS AFTER CORRECTION (PROVED).** The order-one SU term has both its first variation in $D^e$ and its quadratic term in $E_{\rm up}$. At order $N^{-2}$ the self and spectator scalar terms are SU-specific in full, including the terms of lower degree in (105). The merger also occurs for $U(N)$. With an insertion there is the scalar term of (2). After these changes the counting and the conditional inversion apply to either group. The proof selects neither a group nor a phase. The quoted numerical lower bound on $N_0$ in line 210 uses a choice of constants. Any large sufficient threshold from this proof yields no small-rank corollary. The weak-phase winding and atom families in the one-plaquette model are **CITED** from rows 1722 and 1727, §§2–3 of the latter. They test linear stability there. They do not determine the 4D operator. An approximate planar moment solution need not be the difference of two finite-rank Gibbs laws, so its polynomial defect cannot simply be identified with their $E_{\rm up}$ in line 227.

**Centre rotation (Z-lin) — HOLDS (PROVED), with a rank restriction on the expansion.** For $T U_e=e^{2\pi i/N}U_e$, direct substitution in the common conditional integral gives
$\rho((F\circ T)e^{S_e\circ T-S_e})=\rho(F)$ on homogeneous Wilson fibres. For an insertion independent of $e$ its density stays fixed on the fibre. A source that changes under $T$ instead has its own source term. At $F=1$, remove the constant from the exponent using $\rho(1)=0$. With real $W_p$, set $h=2\pi/N$ and $\Theta=N^2\beta\sum_p[(\cos h-1)\Re x_p-\sin h\,\Im x_p]$. The finite-rank exponential series converges absolutely since the traces are bounded. For $N\ge3$ it gives

$$
 \beta\sum_p\rho(\Im x_p)
 =-\beta\tan(\pi/N)\sum_p\rho(\Re x_p)
   +\frac{1}{N^2\sin h}\sum_{j\ge2}\frac{\rho(\Theta^j)}{j!}.
$$

At $N=2$, the undivided change of variables holds, $\sin h=0$, and plaquette traces are real. The first coefficient for $N\ge3$ is $\tan(\pi/N)\le2\pi/N$, rather than literally $\pi/N$. The two-law, no-spectator bound $12\beta\tan(\pi/N)$ follows by applying Jensen to each probability law for $T^{\pm1}$ and subtracting. It is an absolute bound on homogeneous links.

The coefficient of $\Im x_p$ in $\Theta$ grows like $N$ for fixed positive $\beta$. For fixed $j$, before constants and $j!$, the degree-$j$ term in the divided series costs $N^{j-1}\eta^{j-1}$ in the relative norm (expand each real or imaginary part in the two orientations). This estimate gives no uniformly small remainder at fixed $\eta$. An order-one tilt at the fluctuation scale $1/N$ is consistent with this count. A uniform 4D fluctuation law at that scale is **ARGUED**, not derived here. For spectators $F=Y$, (Z-lin) differentiates or rotates $Y$ as well. In $U(N)$ a continuous central rotation gives the exact Ward relation on a homogeneous fibre,

$$
 \beta\sum_{p\ni e}\rho(Y\Im q_p)
    =\frac{i}{N^2}\sum_{i\ge2}t_i\rho(q_iY_i).
$$

This follows from the integral of the trace-direction derivative of $Y e^{S_e}$. Only $Y=1$, or a fibre-independent $Y$, removes the spectator derivative. A general source contributes its own derivative too.

**(RESP-Lip) — HOLDS AFTER CORRECTION as a conditional estimate. The centre defect in (265) FAILS.** Orient $p$ through $+e$. Define the odd row of the masked slice by

$$
 C_e(\psi_Y)=\frac{\beta}{2i}\sum_{p\ni e}
       [\,\psi(p,Y)-\psi(p^{-1},Y)\,].
$$

For $Y$ with $d$ loops of lengths $h_i$, let $\lambda(e)$ be the maximum on its two endpoints. The exact extra term in step (d) is the single number

$$
 Z_*=\sup_{Y,e}
 \frac{16a^{-4}\exp[-m\max(\lambda(e),\lambda(Y))]}
      {\eta^{d}\prod_{i\ge2}(a^{h_i}/h_i^2)}
 \,|C_e(\psi_Y)|. \tag{3}
$$

The spatial weight is common to the six plaquettes. Their individual site maxima can differ. Formula (3) follows by applying (261) with the spectator shift in its Lipschitz function. It yields

$$
 \Psi\le \kappa\max\{\Psi/(2\kappa),\,C_A\tau B,\, Z_*\}.
$$

This is the corrected implication, including $\tau=0$ without dividing by it.

Even for a real signed response and conjugation-even background, a complex spectator makes $\delta_Y(p^{-1})$ differ from $\overline{\delta_Y(p)}$. For an algebraic test, place $zI,\bar z I,I$ on one SU(3) link, with $z=e^{2\pi i/3}$, and set the other links to $I$. Take the signed law with weights $1/2,1/2,-1$. For $Y=q_p-W_p$ with real $W_p=W_{p^{-1}}$, conjugation symmetry makes $\Im\rho(x_pY)=0$. Yet $\rho((\Im q_p)Y)=3i/4$. The six positively oriented plaquettes at that link even have the same holonomy. Thus putting the imaginary part outside the response loses the centre signal. This example tests the claimed identification of the norms. It needs no stability assumption.

**Taking the planar spectral class as $\mathrm{Cl}$ — FAILS for the proposed mask.** The conditional estimate above is valid for any class containing every masked slice. The specific class in row 1722 consists of Hermitian functionals continuous in the master field's $C^*$-seminorm. There are two separate obstructions. A complex spectator can destroy Hermiticity. Even for $Y=1$, take a retained loop $\ell$ with nonzero response inside a proper finite $G$. Append an excursion $\gamma\gamma^{-1}$ to the loop, with $\gamma$ traversing a link outside $G$. Every unitary configuration gives exactly the same holonomy to both words. Their difference is zero in the loop algebra and has zero seminorm in every representation. The mask in line 161 sets the response of the extended word to zero and keeps the response of $\ell$. No linear functional on that algebra takes these two values. This obstruction persists even under perfect spectral support control. An application needs a class and estimate on the masked word functions, or an extension and localization argument that respects the loop relations. Also $\tau$ for $N^2\mathrm{Cov}(\cdot,g)$ from the elementary moment bound is $2N^2\|g\|_\infty$. The region-uniform estimate from that bound alone does not control the scaled response uniformly in rank at fixed separation.

## 7. What remains open. Lines 186–219, 268–287

**(T2-N) — HOLDS AFTER CORRECTION as a sufficient input. The uniform high-multiplicity estimate is open.** For $N^2$ copies of the same positively oriented plaquette, mark one copy and one of its links. Then $n=t_1=1,\ t_e(s)=N^2$. The explicit diagonal coefficient of $E_N$ is 1. Moving it to the left cancels that diagonal. In the summed identity the same calculation is $N^2-(N^2)^2/N^2=0$. This is an exact coefficient test for SU(N). It neither makes the other contractions vanish nor gives a singularity of a physical observable. In particular $(q_p-W_p)^{N^2}$ is the centred row in (R), while $q_p^{N^2}$ is the raw row in (SD).

If (AP) holds at all orders and (195) holds with $\theta<1/(4\kappa)$, then every interior row is available. Its weighted residual costs at most $(1/(4\kappa)+\theta)\Psi+C\tau e^{-mR}$, with the previous short-row bound used up to $L$. Absorption gives a floor-free conditional bound with prefactor at most $\kappa\max(C_A,2C)\tau$. Retaining the old $C_A$ without a relation to $C$ is unjustified. At finite $Q$, a row can instead fail because a new short loop breaches the moment cutoff. High multiplicity and the finite order of pinning are two distinct obligations.

For example, with a Haar plaquette, $W_p=0$ and $\epsilon<1$, an open neighbourhood of the identity has $|q_p|>\epsilon'>\epsilon$ with positive mass, for any $\epsilon'<1$ chosen above $\epsilon$. Hence $E|q_p|^Q\ge P(|q_p|>\epsilon')(\epsilon')^Q$. The positive-law pinning input fails for large $Q$. The finite-$\beta$ Wilson fibre also has full support. This argument concerns moment pinning of a law. A special signed response, such as zero, may still obey (AP) at all orders. See [row 1730](gap-largen-t1c-fable.md), §4.4 for its quantitative finite-$Q$ test at nonzero $W_p$.

Line 199 identifies a limitation of the proof. Control of the values above $L$ alone does not directly control the high-row residual for an arbitrary word function. At $\beta=0$ a backtrack $ee^{-1}$ followed by a loop $B$ avoiding $e$ gives the linear split $\delta(B)$ with coefficient one. Its length is two less than that of the original word. A bound only on long values leaves this shorter term. This observation does not prove that every possible floor-free proof must use (195). The proposed suppression of high degrees by the boundary density is **GUESSED**. Row 1730 §4 owns the multiplicity refinement.

**(T1-C) — HOLDS AFTER CORRECTION as an open input for the 4D weak-coupling problem.** Use $Z_*$ in (3). The sufficient bound is $Z_*\le\theta\Psi+C\tau e^{-mR}$, $\kappa\theta<1/2$. The same absorption as above keeps the floor from the long rows. With the endpoint convention in (3), the elementary estimate in row 1730 §2.4 gives $Z_*\le6|\beta|e^m\Psi$. The six plaquettes have length four and $\lambda(p)\le\lambda(e)+1$. Thus the centre row is already small if $6\kappa|\beta|e^m<1/2$. This supplies no estimate on $\kappa$ or on the weak side. The tilt series does not give the required small constant there.

Row 1730 §3.1 already tests the sourced Maxwell identity in the one-plaquette model (also check 1727 §6). At rank two an odd insertion $\Im q_p$ is zero, whereas the proposed Maxwell forcing uses $E\Re q_p>0$ for $\beta>0$. This disproves that finite-rank identity. A defect **at the source** does not by itself refute a 4D interior estimate that explicitly allows $C\tau e^{-mR}$ at the source. The proposed mechanism based on fluctuations of $N\sum_p\Im q_p$ is **GUESSED**. The raw rank-two rotation supplies no sine estimate. No uniform weak-side bound for (3) follows here.

**Consumer verdict.** T1 supplies a local finite-rank equation on common Wilson fibres, relative error bounds through $L$, and the conditional decay estimate (157). A law cut down to a random good region still needs control of the cutoff terms. T3 lacks that step. T6 lacks the limit of the scaled response and a localization compatible with its planar class. T5 still needs floor-free decay at fixed rank. The ladder's stronger claims in lines 280–285 should be read with these qualifications.

<details>
<summary>Exact rank-check code</summary>

Run with Python 3 and SymPy. The generator test covers every index quadruple. The character test covers the indicated one-plaquette words and Taylor orders.

```python
"""Row 1729. Exact symbolic coefficients; no floating-point quadrature."""
from collections import Counter
from functools import cache
from itertools import product
from math import factorial, prod
from resource import getrusage, RUSAGE_SELF
from sympy.polys.domains import QQ, QQ_I
from sympy.polys.rings import ring

R, X, B = ring("X,B", QQ)

def tensor_check(N):
    # Orthogonal anti-Hermitian basis with rational squared lengths.
    eye = QQ_I.imag_unit
    basis = []
    for j in range(1, N):
        diag = {(r,r): eye for r in range(j)}
        diag[j,j] = -j * eye
        basis.append((diag, j*(j+1)))
        for i in range(j):
            basis += [({(i,j): 1, (j,i): -1}, 2),
                      ({(i,j): eye, (j,i): eye}, 2)]
    for i,j,k,l in product(range(N), repeat=4):
        found = sum(QQ_I.convert(A.get((i,j),0)*A.get((k,l),0))/d for A,d in basis)
        expected = -int(i==l and j==k) + QQ(int(i==j and k==l), N)
        assert found == QQ_I.convert(expected), (i,j,k,l,found,expected)
    return N**4

@cache
def power_trace(N, j):
    if j < 0:
        P = power_trace(N, -j)
        return P if N==2 else R.from_dict({(b,a): v for (a,b),v in P.items()})
    if j == 0:
        return N * R.one
    if j == 1:
        return X
    if N == 2:
        return X*power_trace(N,j-1) - power_trace(N,j-2)
    if j == 2:
        return X**2 - 2*B
    return X*power_trace(N,j-1) - B*power_trace(N,j-2) + power_trace(N,j-3)

@cache
def tensor(N, a, b):
    # Dynkin labels: decompose X^a B^b, adding one fundamental or dual.
    if a+b == 0:
        return {(0,0):1}
    dual = b > 0
    prev = tensor(N, a-int(not dual), b-int(dual))
    out = Counter()
    for (r,s), coeff in prev.items():
        if N == 2:
            labels = ((r+1,0),(r-1,0))
        elif dual:
            labels = ((r,s+1),(r+1,s-1),(r-1,s))
        else:
            labels = ((r+1,s),(r-1,s+1),(r,s-1))
        for t in labels:
            if min(t) >= 0:
                out[t] += coeff
    return out

def haar(N, P):
    return sum(v*tensor(N,a,b).get((0,0),0) for (a,b),v in P.items())

def check(N):
    q = lambda j: power_trace(N,j) * QQ(1,N)
    H = (q(1)+q(-1)) * QQ(N*N,2)
    qchecks = [(1,()),(-1,()),(2,()),(-3,()),(1,(1,)),(1,(-1,)),
               (2,(-2,)),(-2,(1,-1)),(3,(2,-1)),(-3,(-1,2)),
               (1,(1,1,1)),(2,(-1,2,-3)),(4,(1,-2,1))]
    names = ("self", "split", "join", "spectator scalar", "drift", "drift scalar")
    mutations = Counter()
    first = {}
    count = 0
    for k, words in qchecks:
        h, sign = abs(k), (1 if k>0 else -1)
        # Keep the four-copy and no-shift cases literal. Also test shifted factors.
        for shift in ((0, 1) if words else (0,)):
            factors = [q(v) + shift*QQ((-1)**i*(i+1),i+3) for i,v in enumerate(words)]
            omit = lambda i: prod(factors[:i]+factors[i+1:],start=R.one)
            Y = prod(factors,start=R.one)
            A = q(k)*Y
            split = -h*Y*sum((q(sign*j)*q(k-sign*j) for j in range(1,h)),R.zero)
            join = sum((-QQ(k*v,N*N)*q(k+v)*omit(i) for i,v in enumerate(words)),R.zero)
            proj = sum((QQ(k*v,N*N)*q(k)*q(v)*omit(i) for i,v in enumerate(words)),R.zero)
            parts = (A*QQ(k*k,N*N), split, join, proj,
                     Y*(q(k-1)-q(k+1))*QQ(k,2), A*(q(1)-q(-1))*QQ(k,2))
            for r in range(4):
                weight = H**r * QQ(1,factorial(r))
                lower = H**(r-1)*QQ(1,factorial(r-1)) if r else R.zero
                left = haar(N,h*A*weight)
                terms = [haar(N,T*(weight if i<4 else lower)) for i,T in enumerate(parts)]
                assert left == sum(terms), (N,k,words,shift,r,left,terms)
                for name, coeff in zip(names, terms):
                    if coeff:
                        mutations[name] += 1
                        first.setdefault(name,(k,words,shift,r,str(coeff)))
                count += 1
    assert all(mutations[name] for name in names[:5])
    assert (mutations[names[5]] > 0) == (N == 3)
    print("SU",N,"basis entries",tensor_check(N),"row/order checks",count,
          "nonzero omissions", [mutations[name] for name in names])
    print("first witnesses",first)
    assert getrusage(RUSAGE_SELF).ru_maxrss < 1_000_000_000

for rank in (2,3):
    check(rank)
```

</details>

RESULT: HOLDS for the finite-length error bounds and the conditional exp(-c N^(2/3)) floor. The distinguished identity and local response HOLD AFTER CORRECTION. The printed sourced coefficient, centre defect and planar-class substitution FAIL. T2-N at finite moment order and weak-side T1-C remain open in 4D.
