lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-29T10:09:51Z

# LV5: fluctuation gap for the block-conditioned law, uniform in the background (row 1746)

Started 2026-11-28T22:09:51Z (date -u), at commit 4da5d780a, branch claude/ym4d-hard-route. Research-stage working state. No status is claimed. Labels: PROVED, CITED, ARGUED, GUESSED.

## 0. Plan (written before the reading)

The task, from FINISH row 1746: prove a fluctuation gap (conditional Langevin or Dirichlet form) for the block-conditioned law, uniform in the background, for N >= N0, with explicit constants. Or reduce it to one precise lemma. Or prove that it fails for a stated class of backgrounds, and say how Theorem B of row 1741 must change.

Steps, one per response, each appended here before the next:

1. Reading: ladders README and LANGEVIN; row 1741 (library/gap-largen-lv4-fable.md) in full, with check 1745; row 1753 (library/gap-cont-wellsearch-fable.md); rows 1708 and 1715 for the polymer-gas architecture; library/lit-balaban.md and library/sa-index/ for the large-field treatment at small coupling.
2. Repo search: grep library/open-core.md and the FINISH rows for each statement before it is called new.
3. The exact object: the block-conditioned law of Theorem B, its fluctuation variables, the gap that Theorem B reads.
4. Kill test first: is the sup-form gap false at large N (large-N form of the second well of row 1753)?
5. The positive statement that survives: gap on a good class of backgrounds with explicit constants, plus the changed Theorem B (bad backgrounds as a polymer gas).
6. U(1) and SU(2) twins of each statement.
7. Ladder update.

Each statement carries its own label in its section.

## Result in brief (written last)

Rung LV5 is **not closed**. No gap uniform in the background is proved outside a soft strong-coupling window, and none is refuted inside the ladder's window $\lambda\in[1,2]$. What this row gives:

1. **PROVED.** The sup form of (B1) holds for $\frac{256}{3\lambda}+2aL<1$ (Proposition S). It forces large-$N$ factorization at every background, and the pointwise (B2) is the same kind of statement (Proposition N). So (B1) and (B2) fail at the same backgrounds.
2. **PROVED.** Theorem B in a form that allows bad backgrounds: Theorem B′ (floor form), from Lemma T′ (two scales with a good set), Lemma D and Lemma G′. It gives exponential decay of the planar connected loop correlator ($N\to\infty$ before the volume). It does not give the fixed-$N$ target. Under (LOCBAD), Lemma GRIF shows that a frozen-background design cannot give it.
3. **PROVED.** A class of bad backgrounds in large-$N$ form, for frozen-exterior blocks: the tuned second well of row 1753 exists at every even rank (Lemma EMB, exact sign check); and the centre-frustrated ring has $2\lfloor N/(2n)\rfloor+1$ components of maximisers with **no** outer staples (Theorem RING-N). Order of the groups: U(1) two wells, SU(2) one, SU($N\ge2n$) at least three.
4. **PROVED inequalities, ARGUED reading.** The slow variable at such backgrounds is a filling number of a two-cut spectrum, at speed $N$ (Lemmas MC, MC′). An estimate from Pastur's equation in a 2D twin puts the two-cut threshold at $\pi^2\tau_p>T(T-\tau_p)$. A Monte Carlo guide for the hard ring with the Wilson weight puts the threshold near $\lambda=1$ (the line estimate gives $1.64$). So for $L=2$ and a hard kernel the window starts at the threshold; for $a$ of order one or $L\ge3$ it is one-cut (4.6). Undecided in four dimensions.
5. **PROVED.** No plaquette is small at order-one coupling: $\mathbb E\tau|1-U_p|^2\ge2\lambda'/(24+\lambda')$, and $\mathbb E\tau|V_c-W_c|^2\ge2/(1+2a')$ (Lemmas R, R2). ARGUED: Bałaban's small-field source of a fluctuation gap exists for $\lambda\le\lambda_0(L)$, rank-uniformly, and not in the window. So the crux in the window is the gap at a **typical** background, statement (FG-typ) of 7.1, of the kind of (PS). It is open, and it is not shown to be smaller than the target.

## 1. Reading log

- Between 22:10Z and 22:26Z (one date -u reading at 22:26Z). Read in full: ladders README, LANGEVIN, LD; row 1741 (library/gap-largen-lv4-fable.md); GOAL.md; the FINISH header sections. Read in part: check 1745 (verdict table, the tower correction, Theorem B correction); row 1753 (sections 1, 2, 5, 6, 7).
- Facts fixed by this reading (all CITED from those rows, not re-proved here):
  - The block-conditioned law of Theorem B is the fluctuation law $\hat\mu(dU|V)\propto\exp\Psi(U,V)\,dU$ on the **whole fine torus**, $\Psi=\Phi(U)+aN\sum_c\operatorname{Re}\operatorname{Tr}(V_c^*W_c(U))$, $W_c$ the straight path product of $L$ fine links. It is not a product over blocks. It is the Wilson law with a source of strength $a$ on the coarse lines.
  - (B1) of Theorem B asks for a Poincaré constant $\ge\gamma_f$ for this law, for every $V$, uniform in $M'$ and $N\ge N_0$.
  - The block of row 1753 (Theorem WELL) is a different object: 12 fine links of one coarse plaquette with $L_c=2$, the outside frozen, and tuned outer staples $f$. Its second well does not pass to the law above without an argument, because there the outside is integrated, not frozen. Section 3 below treats this point.
- Same interval. Read in part: row 1708 (library/gap-largen-build-fable.md, sections 1 and 7: (LD), (PS), Theorem T); check 1715 (sections 5 and 6: corrected (LD), the four missing steps of Theorem T); row 1709 (target, Lemma 1, Lemma 2); library/lit-large-field.md section 1; library/lit-balaban.md sections 0 to 2; library/sa-index/chunk-08.md (rows 8399 to 8548) and chunk-16.md (rows 17317 to 17851); ladder PS.

## 2. Repo search

Searched library/open-core.md and the FINISH rows (grep, case-insensitive) before the statements below were written.

| Term | open-core | FINISH rows | What the hits are |
|---|---|---|---|
| "weak Poincar", "Röckner", "floor form", "gap in probability", "conditional factoriz", "wire-frame", "frozen link" | 0 | 0 | none |
| "down to a floor" | 0 | 2 | Theorem Q of row 1708 (clustering down to a floor, linear loop frame). Other mechanism than section 5 below |
| "two-scale" | 0 | 14 | literature queues of rows 1379 ff. (Grunewald-Otto-Villani-Westdickenberg, Otto-Reznikoff, Menz, Piazza-Shen; reader reports only) and Lemma T of row 1741 |
| "good set" | 0 | 4 | rows 1379, 1397, 1413, 1465: a common good set under two Gibbs laws in the 2D O(4) reading; not a two-scale Poincaré statement |
| "p_plaq" | 0 | 2 | rows 1746 (this row) and 1753 |
| "Holley", "defective" | 0 | 3, 4 | not about the block law of row 1741 |

So the floor form of Theorem B (section 5), the necessary conditions (section 3) and Lemma R (section 4) have no earlier statement in these files. The architecture "large-field regions as a polymer gas with a small factor" is Bałaban's (CMP 95 to 122), as organised by Sussman and Alpoge (text written with Claude and Codex) in sections (2a) to (2e) of their outline; see section 6. The scheme (LD) plus (PS) is row 1708's, with the corrections of check 1715.

## 3. The object, and what is uniform in the background for free

### 3.1 The law

Notation of rows 1709 and 1741. $\tau=\operatorname{Tr}/N$, $|v|^2=\tau(v^*v)$, $E(v)=\sum_e|v_e|^2$. The link metric is $-N\operatorname{Tr}(vw)=N^2\operatorname{Re}\tau(v^*w)$. The Wilson log density is $\Phi=\frac{2N}\lambda\sum_p\operatorname{Re}\operatorname{Tr}U_p$. Fine torus of side $M=LM'$. For a coarse link $c$, $W_c(U)$ is the product of the $L$ fine links on its straight path. For a coarse field $V$,

$$\Psi_V(U)=\Phi(U)+aN\sum_c\operatorname{Re}\operatorname{Tr}(V_c^*W_c(U)),\qquad \mu_V(dU)=\hat\mu(dU|V)\propto e^{\Psi_V(U)}dU .$$

$\gamma(V)$ is the Poincaré constant of $\mu_V$: the largest $\gamma$ with $\operatorname{Var}_{\mu_V}(F)\le\gamma^{-1}\mu_V|\nabla F|^2$ for all smooth $F$. (B1) of Theorem B is $\inf_V\gamma(V)\ge\gamma_f>0$, uniform in $M'$ and $N\ge N_0$. I call this the **sup form**.

Three facts fix what kind of object $\mu_V$ is.

- It is one law on the whole fine torus. It is not a product over blocks. The coarse lines do not cut the torus.
- Only the $L$ links of each coarse line feel $V$. A fraction $1/L^3$ of the fine links lies on coarse lines.
- $\mu_V$ is invariant under fine gauge transformations at the sites that are not coarse sites, and under the coarse gauge transformations that fix $V$.

### 3.2 Proposition S (soft window): the sup form holds at strong coupling with a soft kernel

**PROVED (uses Theorem F and Corollary G3 of row 1741, both confirmed by check 1745).** For every $\lambda>0$, $a\ge0$, $L\ge2$, $N\ge2$, $M=LM'\ge3$, every $V$ and every tangent $v$:

$$\mathcal G^{\Psi_V}_NE=-E+\frac4\lambda T+2a\sum_cD_v^2\operatorname{Re}\tau(V_c^*W_c),\qquad \Big|\sum_cD_v^2\operatorname{Re}\tau(V_c^*W_c)\Big|\le L\,E(v). \tag{S1}$$

Hence, if $\sigma:=1-\frac{256}{3\lambda}-2aL>0$, then $\gamma(V)\ge\sigma/2$ for every $V$.

*Proof.* The lifted generator of a smooth log density $\Psi$ acts on $E$ by $\mathcal G E=-E+\frac2{N^2}D_v^2\Psi$ (row 1741, section 5.3; check 1745 writes the same line). The Wilson part gives $\frac4\lambda T$. The kernel part is $\frac2{N^2}\cdot aN\cdot N\sum_cD_v^2\operatorname{Re}\tau(V_c^*W_c)$. For one coarse link write $W(t)=U_1e^{tv_1}\cdots U_Le^{tv_L}$. Then $\frac{d^2}{dt^2}\operatorname{Re}\tau(V^*W(t))$ at $t=0$ is a sum of the terms $\operatorname{Re}\tau(\cdots v_i^2\cdots)$ and $2\operatorname{Re}\tau(\cdots v_i\cdots v_j\cdots)$, $i<j$, with unitaries in the gaps. The trace Cauchy-Schwarz inequality gives $|\tau(Av_iBv_j)|\le|v_i||v_j|$ for unitary $A,B$. So the second derivative is at most $(\sum_i|v_i|)^2\le L\sum_i|v_i|^2$ in absolute value. The paths of different coarse links have no common link. Sum over $c$. This is (S1). With $T\le\frac{64}3E$ (Theorem F): $\mathcal G^{\Psi_V}_NE\le-\sigma E$. The eigenfunction step of Corollary G3 (with no extra links and $\hat Q=E$) gives $\gamma(V)\ge\sigma/2$. $\square$

**Reading.** The bound $L\,E$ in (S1) is sharp ($V_c=-W_c$, $N$ even, all transported tangents equal). The window needs $\lambda>256/3$ and $a<1/(2L)$. Row 1741 already shows that a soft kernel returns less than it is given. So Proposition S adds nothing to the ladder. It is the only regime where the sup form is proved.

Twins. U(1): the generator has no term $-E$; no window. SU(2): holds as stated ($N=2$).

### 3.3 Proposition N (what the sup form would force)

**PROVED.** Suppose $\gamma(V)\ge\gamma_f$ for every $V$ (one $N$, one torus). Then for every $V$:

(N1) for every closed word $l$ of length $j$ in the fine links (repeats allowed), $\operatorname{Var}_{\mu_V}(\operatorname{Re}\tau(U_l))\le\dfrac{j^2}{\gamma_fN^2}$;

(N2) for every coarse tangent $w$, $\operatorname{Var}_{\mu_V}(D_w\Psi)\le\dfrac{a^2L}{\gamma_f}N^2E(w)$ (this is Lemma H (iv) of row 1741);

(N3) the pointwise number of (B2) satisfies $\Lambda'\le2a+2a^2L/\gamma_f$ ((H4) of row 1741).

And without any hypothesis, for every $V$ and $w$:

$$\Big|\frac{2}{N^2}\frac{D_w^2\Phi'(V)}{E(w)}-\frac{2}{N^2}\frac{\operatorname{Var}_{\mu_V}(D_w\Psi)}{E(w)}\Big|\le2a. \tag{N4}$$

*Proof.* (N1): each occurrence of a link in a normalized trace gives at most $1/N$ to the dual gradient (row 1709, proof of Lemma 2). So $|\nabla\operatorname{Re}\tau(U_l)|^2\le j^2/N^2$. Apply the Poincaré inequality. (N2), (N3): row 1741. (N4): (H1) of row 1741 reads $D_w^2\Phi'=\mathbb E[D_w^2\Psi|V]+\operatorname{Var}(D_w\Psi|V)$ with $D_w^2\Psi=aN\sum_c\operatorname{Re}\operatorname{Tr}(w_c^2V_c^*W_c)$, and $|\operatorname{Re}\operatorname{Tr}(w_c^2V_c^*W_c)|\le N|w_c|^2$. $\square$

**Reading (PROVED consequences).**

1. *The sup form is a statement of large-$N$ factorization at every background.* By (N1), a rank-uniform $\gamma_f$ forces every normalized loop to have conditional variance $O(N^{-2})$ at **every** $V$. A background at which the conditional law carries two different sets of loop values with weights of order one (a coexistence background) has $\operatorname{Var}\ge c>0$ for some loop, so $\gamma(V)\le j^2/(cN^2)$. In the large-$N$ form, "large field" therefore means "background of non-factorization". It does not mean "large in norm".
2. *The pointwise (B2) with $Q'=E$ has the same disease as the sup form of (B1).* By (N4), $\Lambda'<1$ implies $\sup_{V,w}\operatorname{Var}_{\mu_V}(D_w\Psi)/(N^2E(w))<\frac12+a$, and it is implied by this supremum being below $\frac12-a$. So for $a<1/2$ the pointwise (B2) is, up to the margin $2a$, the statement "the block force has conditional variance at most $\frac12N^2E(w)$ at every background". A coexistence background in the direction $w$ gives $\operatorname{Var}$ of order $N^4E(w)$ and $\Lambda'$ of order $N^2$. So (B1) and (B2) fail together at such backgrounds, and both need the same repair.
3. *The mean over backgrounds is always fine.* PROVED: for every left-invariant coarse field $w$, $\int\operatorname{Var}_{\mu_V}(D_w\Psi)\,\mu'(dV)\le aN^2E(w)$. Proof: $\int(D_w^2\Phi'+(D_w\Phi')^2)d\mu'=0$ by Haar invariance, so by (H1) $\int\operatorname{Var}\,d\mu'=-\int\mathbb E[D_w^2\Psi|V]d\mu'-\int(D_w\Phi')^2d\mu'\le aN^2E(w)$. So the block force factorizes on average at the scale $N^2$ at every coupling. The backgrounds that violate (N2) have small probability by Chebyshev. A bound at speed $N$ or $N^2$ for that probability is not proved here.

Twins. U(1): (N1) to (N4) and item 3 hold with $N=1$ and say nothing about rank. SU(2): they hold at $N=2$; "variance of order $N^{-2}$" has no content at fixed rank, and the role of $N$ is taken by $\beta$ (row 1753, Corollary W3).

Status of step 3 (22:26Z, date -u): done. Not yet done: the kill test for $\mu_V$ itself (section 4), the changed Theorem B (section 5), the Bałaban comparison (section 6).

## 4. Kill tests for the sup form

Verdict of this section, first: **the sup form of (B1) is not refuted here for the law $\mu_V$ of Theorem B at $\lambda\in[1,2]$.** It is refuted for frozen-exterior blocks in a weak-coupling range only: the tuned well of row 1753 at every even rank (Lemma EMB, 4.1), and, with no tuning and no outer staples, several wells of the centre-frustrated ring for even $N\ge2n$ (Theorem RING-N, 4.5). For $\mu_V$ four PROVED implications say what the sup form is equivalent to and what it forces (Lemmas GRIF, ORB and MC, Proposition N). None of them is closed into a counterexample. The mechanism of 4.5 (a two-cut spectrum with a fluctuating filling number, speed $N$) is the large-$N$ form of the bad backgrounds; it is ARGUED to act in $\mu_V$ at weak coupling. By 4.6 the window $\lambda\in[1,2]$ with $L=2$ and a hard kernel is at the two-cut threshold (2D twin: threshold near $\lambda=1$ by floats, $1.64$ by the line estimate); for $a$ of order one or $L\ge3$ it is one-cut.

### 4.1 Lemma EMB: the second well of row 1753 exists at every even rank

Block, links and $F$ as in row 1753, section 1 (12 fine links of one coarse plaquette, $L_c=2$, coarse links and exterior frozen). For $N=2n$ the SU($N$) block action with the same real coefficients is

$$F_N(U)=N\Big[b\sum_i\operatorname{Re}\operatorname{Tr}P_i+a\sum_i\operatorname{Re}\operatorname{Tr}(V_i^*A_iB_i)+\sum_l\operatorname{Re}\operatorname{Tr}(f_l^*U_l)\Big],$$

and the block law is $\propto e^{F_N}$ ($b=2/\lambda$ for the Wilson law). Embed a quaternion $q$ as $q\otimes1_n$.

**PROVED (by hand, plus one exact check of 20 signs; it rests on Theorem WELL of row 1753, which is an unchecked exact computation).** Let $u^*$ be a critical point of the SU(2) function $F_2$ with negative definite Hessian, at data $(V,f)$. Suppose every term of $F_2$ is positive at $u^*$: the 4 plaquette terms, the 4 block terms and the 12 numbers $\langle f_l,u^*_l\rangle$. Then for every even $N$, $U^*=u^*\otimes1_n$ is a critical point of $F_N$ at the embedded data with negative definite Hessian, and $F_N(u\otimes1_n)=N^2F_2(u)$ for all $u$. For the certificate of row 1753, section 5.2, the sign conditions hold. So the SU($N$) block has a strict local maximum that is not global, for every even $N$, at coarse holonomy $-1$.

*Proof.* $N\operatorname{Re}\operatorname{Tr}(q\otimes1_n)=Nn\operatorname{tr}_2q=N^2\operatorname{Re}q$. This gives $F_N=N^2F_2$ on embedded fields. Split $\mathfrak{su}(2n)=(\mathfrak{su}(2)\otimes\mathrm{Herm}_n)\oplus(1_2\otimes\mathfrak{su}(n))$ and write a tangent as $X_l=\sum_kx_l^k\otimes y_k+1\otimes z_l$, with $(y_k)$ an orthonormal basis of $\mathrm{Herm}_n$ for $\operatorname{tr}(yy')$. Every term of $F_N$ contains each link at most once. At an embedded point:

- First order: a direction $x\otimes y$ gives $N\operatorname{tr}(y)$ times the SU(2) derivative, which is zero. A direction $1\otimes z$ gives a real number times $\operatorname{Re}\operatorname{tr}z=0$.
- Second order on $\mathfrak{su}(2)\otimes\mathrm{Herm}_n$: the traces factor as $\operatorname{tr}_2(\cdots x^k\cdots x^{k'}\cdots)\operatorname{tr}(y_ky_{k'})$, so the form is $2N\sum_kH_2(x^k)$, with $H_2$ the Hessian of $F_2$. It is negative definite.
- Second order on $1\otimes\mathfrak{su}(n)$: $1\otimes z$ commutes with every embedded link, so a term $t$ with SU(2) value $\mathrm{val}_t$ gives $-2N\,\mathrm{val}_t\,\|\sum_{l\in t}\pm z_l\|_{HS}^2$. All $\mathrm{val}_t>0$, and each link has its own linear term, so the form is negative definite.
- Mixed terms: $\operatorname{tr}_2(\cdots x\cdots)$ is real and $\operatorname{tr}(yz)$ is imaginary for $y$ Hermitian and $z$ skew. The real part is zero.

Signs for the certificate: script `emb_signs.py` (fractions only, `python3 -I`, under the numeric lock, memory 71% free). It rebuilds $U^*$ from the vectors $w_l$ printed in row 1753 and evaluates the 8 term values and the 12 numbers $c_l-\sum_{t\ni l}\mathrm{val}_t=\langle f_l,U^*_l\rangle$ exactly. Output:

```
plaquette terms Re P_i : [0.9461960865484764, 0.9394988564947928, 0.9546058737025697, 0.9530358197218988]
block terms Re(V*_i A_i B_i): [0.9182202309998458, 0.8671932011251077, 0.8566441326487061, 0.8623161633501367]
<f,U*> on A: [0.14974394927825538, 0.13361071232641591, 0.0988570108565011, 0.026077962947293556]
<f,U*> on B: [0.008583682451677713, 0.09330794238009953, 0.12474999364872423, 0.15764801692796446]
<f,U*> on S: [0.0817680937296248, 0.10230505695673077, 0.09789526980263752, 0.07535830657553155]
F(U*) = 8.44761636247299 (row 1753 prints 8.44762)
all 8 term values and all 12 values <f_l,U*_l> strictly positive (exact): True
```

(The floats are displays of exact rationals. The value of $F(U^*)$ agrees with row 1753, which checks my reading of its conventions. First 16 hex digits of the sha256 of the script: 04dc453572deab50. The script is in the scratch folder /tmp/lv5-fable-1746/. It is not Lean-checked.) $F_N(U^{**})-F_N(U^*)=N^2\cdot0.02129>0$ by row 1753, item 5. The embedded outer staples occur, by the construction of Corollary W1 of row 1753 with embedded links. $\square$

**Corollary EMB-1. PROVED (constants not computed).** For every even $N$ the Poincaré constant of the block law $\propto e^{tF_N}$ is at most $C_Ne^{-t\delta_N/2}$ for all $t>0$, with some $\delta_N>0$. The proof of Corollary W3 of row 1753 applies at each fixed $N$.

**What Lemma EMB does not give. ARGUED.** It does not refute a rank-uniform gap at fixed $\lambda$. On embedded fields the well depth is $N^2b\,\delta$ with $\delta\le0.05$ (row 1753: floats). The block has $12(N^2-1)$ real dimensions. A ball of radius $\rho$ around $U^*$ has Haar mass of order $(\rho/C)^{12N^2}$. The bottleneck bound of W3 becomes $\exp[-N^2(b\delta/2-12\log(C/\rho))]$. It is small only if $b\,\delta>24\log(C/\rho)$. With $\delta=0.05$ and $\log(C/\rho)\approx3$ this is $b>1400$, $\lambda<1.4\cdot10^{-3}$. At $\lambda\in[1,2]$ the classical wells of row 1753 are far below the entropy scale $N^2$ per link. So at order-one $\lambda$ and large $N$ the question is not whether the action has two wells. It is whether the large-$N$ effective functional (action minus entropy, a functional of loop expectations) has two minimisers at some background. That is non-uniqueness of the conditional master field, which is Proposition N, item 1.

Odd $N$: not treated. U(1) twin: row 1753 has two wells with no outer staples (barrier $\ge0.828\min(a,b)$). SU(2): this is Theorem WELL itself.

### 4.2 Why the well of row 1753 does not pass to $\mu_V$

**ARGUED (a limit of what is proved, not a no-go).** Theorem WELL needs outer staples $f_l$ with $|f_l|\le0.33\,b$ on the eight boundary links, where five outer staples of size $b$ meet. So the exterior plaquettes are far from their maximum, at an action cost of order $b$ each. In the block of row 1753 the exterior is frozen. In $\mu_V$ the exterior fine links are integrated and only the coarse lines are held, softly. In the classical regime the exterior relaxes and the tuned staples are lost. With no outer staples on the boundary links, Theorem RING of row 1753 gives one well for SU(2). So row 1753 gives no second well of $\mu_V$. A second well of $\mu_V$ must be made by the coarse field alone, on the whole fine torus. No exact one is known, and none was searched for here: the smallest torus ($L=2$, $M=4$) has 1024 links. Section 4.5 gives a mechanism that needs no tuned exterior at rank above two.

### 4.3 Lemma GRIF: in large volume, "almost every background" is the sup form over local patterns

**PROVED (an implication).** Fix $N,\lambda,a,L$. Let $R$ be a finite set of coarse links in a coarse box of side $r$, $O\subset SU(N)^R$ open and not empty, and $g_0>0$. Suppose (LOCBAD): on every torus with $M'\ge r$, every $V$ whose restriction to some translate of $R$ lies in (the translate of) $O$ has $\gamma(V)\le g_0$. Then

$$\mu'\{V:\gamma(V)\le g_0\}\ \ge\ 1-(1-\delta)^{\lfloor M'/r\rfloor^4},\qquad\delta=\mathrm{Haar}(O)\,e^{-2aN^2|R|}.$$

*Proof.* Given $U$, the coarse links are independent and $V_c$ has the density $e^{aN\operatorname{Re}\operatorname{Tr}(V_c^*W_c)}/z_a\ge e^{-2aN^2}$ against Haar measure. So given $U$ each of the $\lfloor M'/r\rfloor^4$ disjoint translates carries the pattern with probability at least $\delta$, independently. $\square$

**Reading.** At fixed $N$ the law of $V$ has finite energy. Every local pattern occurs somewhere in a large volume. So a quenched statement "(B1) for $\mu'$-almost every $V$, uniformly in $M'$" is not weaker than the sup form over all local patterns that are bad for every exterior. This is the Griffiths mechanism of disordered systems. Consequence for the design: at fixed $N$ a two-scale proof with a **frozen** background cannot be volume-uniform unless no such pattern exists. The background must be integrated together with the fine field in the bad regions (Bałaban's large-field step does this; section 6). (LOCBAD) itself is open for SU($N$): the pattern of row 1753 is not bad for every exterior (4.2).

### 4.4 Lemma ORB: colour order at a central background gives a gap of order 1/volume

**PROVED (an inequality).** Let $V$ be central-valued ($V_c\in Z_N$ for all $c$; for example $V=1$, or for even $N$ a field of signs with every coarse plaquette equal to $-1$). Let $x_1,\dots,x_n$ be coarse sites and $\ell_i$ a closed fine path of length $j$ based at $x_i$, the paths with pairwise disjoint link sets. Put $\bar O=\frac1n\sum_iU_{\ell_i}$ and let $K_0(\bar O)$ be the trace-free skew part of $\bar O$. Then

$$\gamma(V)\ \le\ \frac{j^2}{n\;\mathbb E_{\mu_V}|K_0(\bar O)|^2}. \tag{O1}$$

The same holds with the trace-free Hermitian part.

*Proof.* A constant gauge transformation $g$ fixes $V$ and $\Phi$, so $\mu_V$ is invariant under $U_e\mapsto gU_eg^{-1}$. Take $B$ skew, trace-free, $|B|=1$, and $F=\operatorname{Re}\tau(B\bar O)=\tau(BK_0(\bar O))$. By invariance $\mathbb E\bar O$ is scalar, so $\mathbb EF=0$, and $\operatorname{Var}F=\mathbb E\int dg\,\tau(gBg^{-1}K_0)^2=\mathbb E|K_0|^2/(N^2-1)$, because the adjoint representation is irreducible of dimension $N^2-1$. Each link of each path gives at most $1/(nN)$ to the dual gradient, so $|\nabla F|^2\le j^2/(nN^2)$. Divide. $\square$

**Reading.** $\mathbb E|K_0(\bar O)|^2\ge m>0$ uniformly in $n$ is long-range order of the colour direction of small loops, with no parallel transport between the sites: the coarse field $V$ is the transport. If it holds at one central background, then $\gamma(V)\le j^2/(nm)$ and the sup form fails as $M'\to\infty$, at every $N$. So: **the sup form forces $\mathbb E|K_0(\bar O)|^2\le j^2/(n\gamma_f)$ at every central background.**

**ARGUED — where order is expected.** At $V=1$ and finite $a$ the transport along a coarse link is $W_c$, which is not pinned to $V_c$ (on average over backgrounds $\mathbb E\operatorname{Re}\tau(V_c^*W_c)\le2a'/(1+2a')<1$, Lemma R2 of section 6), and the correlation of two colour directions decays with the number of coarse links between them. No order is expected. At a centre-frustrated $V$ in the classical regime the minimiser carries its flux in one colour direction $n$ (Theorem RING (iii) of row 1753 for the ring), the direction is a global zero mode, and a change of $n$ between neighbouring blocks costs kernel energy of order $aN$. In four dimensions a continuous symmetry breaks at low temperature. So order is expected there for stiff $a$ and small $\lambda$. It is not proved, and at $\lambda\in[1,2]$, large $N$, I have no argument for either answer.

Twins. U(1): the adjoint action is trivial and (O1) is empty; the U(1) twin has two wells instead (row 1753, section 6). SU(2): (O1) holds with $N=2$; $K_0$ of a loop is the vector part of its quaternion.

Status of step 4 (22:30Z, date -u): done. Three failed routes to a counterexample for $\mu_V$ are recorded: the transfer of row 1753's well (4.2), a local bad pattern (4.3, hypothesis open), colour order (4.4, input open).

### 4.5 Theorem RING-N: at large rank the centre-frustrated ring has several wells with no outer staples

Row 1753 found: U(1) has two wells at coarse flux $\pi$ with no outer staples; SU(2) has one (Theorem RING) and needs tuned staples for a second. The next statement gives the answer for all even ranks. It changes the picture at large $N$.

**Theorem RING-N. PROVED (by hand, author only).** Let $n\ge3$, $N\ge2$ even, and

$$\mathcal C=\{(R_1,\dots,R_n)\in SU(N)^n:\ R_nR_{n-1}\cdots R_1=-1\},\qquad\mathcal E=\sum_{i=1}^n\operatorname{Re}\operatorname{Tr}R_i .$$

(i) $\max_{\mathcal C}\mathcal E=Nn\cos(\pi/n)$.
(ii) The maximisers are exactly the points $R_1=\dots=R_n=\cos(\pi/n)+i\sin(\pi/n)\,S$ with $S=S^*$, $S^2=1$, and $k=\frac12(N+\operatorname{tr}S)$ subject to $2k-N\in2n\mathbb Z$.
(iii) The set of maximisers has exactly $2\lfloor N/(2n)\rfloor+1$ connected components, one Grassmannian $\mathrm{Gr}(k,N)$ for each allowed $k$. For $N<2n$ there is one component ($k=N/2$). For $N\ge2n$ there are at least three.

*Proof.* (i) Scalar step: if $\alpha_i\in[0,\pi]$ and $\sum_i\alpha_i\ge\pi$, then $\sum_i\cos\alpha_i\le n\cos(\pi/n)$, with equality only at $\alpha_i=\pi/n$. Indeed cosine decreases on $[0,\pi]$, so assume $\sum\alpha_i=\pi$. If all $\alpha_i\le\pi/2$, use strict concavity of cosine on $[0,\pi/2]$. If $\alpha_1>\pi/2$, the others sum to $x=\pi-\alpha_1<\pi/2$ and by concavity the sum is at most $h=-\cos x+(n-1)\cos\frac x{n-1}$; $dh/dx=\sin x-\sin\frac x{n-1}>0$ for $0<x<\pi/2$, so $h$ is below its value at $x=\pi/2$, which is a value of the first case with unequal angles.
Matrix step. Fix an orthonormal basis $(e_j)$ of $\mathbb C^N$ and put $\psi^j_0=e_j$, $\psi^j_i=R_i\psi^j_{i-1}$. Each family $(\psi^j_i)_j$ is an orthonormal basis, so $\operatorname{Re}\operatorname{Tr}R_i=\sum_j\operatorname{Re}\langle\psi^j_{i-1},\psi^j_i\rangle=\sum_j\cos\alpha^j_i$, where $\alpha^j_i\in[0,\pi]$ is the distance of the two unit vectors on the real sphere $S^{2N-1}$. The constraint gives $\psi^j_n=-e_j$, at distance $\pi$ from $e_j$. By the triangle inequality $\sum_i\alpha^j_i\ge\pi$. The scalar step and the sum over $j$ give $\mathcal E\le Nn\cos(\pi/n)$. The points of (ii) reach the bound: $R=e^{i(\pi/n)S}$ and $R^n=e^{i\pi S}=-1$.
(ii) Let $\mathcal E$ reach the bound. Every unit vector $\psi$ is a member of a basis, so its chain $\psi_i=R_i\cdots R_1\psi$ has all steps equal to $\pi/n$ and total length $\pi$. A chain of total length $\pi$ between antipodal points lies on one great half circle: $\psi_i=\cos(i\pi/n)\psi+\sin(i\pi/n)\eta$ with $\operatorname{Re}\langle\psi,\eta\rangle=0$, $|\eta|=1$. For $i=1$: $\operatorname{Re}\langle\psi,R_1\psi\rangle=\cos(\pi/n)$ for all unit $\psi$, so the Hermitian part of $R_1$ is $\cos(\pi/n)$, and $R_1=\cos(\pi/n)+i\sin(\pi/n)S$ with $S$ Hermitian. Unitarity gives $S^2=1$. Then $\eta=iS\psi$ and $\psi_i=e^{i(i\pi/n)S}\psi=R_1^i\psi$ for all $\psi$, so $R_i\cdots R_1=R_1^i$ and $R_i=R_1$. Last, $\det R_1=e^{i(\pi/n)(2k-N)}=1$.
(iii) $k$ is continuous and integer-valued on the set of maximisers, and each $\mathrm{Gr}(k,N)$ is connected. The allowed $k$ are $N/2+nm$ with $|m|\le N/(2n)$. $\square$

**Where the ring occurs. PROVED (same reductions as row 1753, which do not read the group).** (a) Hard kernel: one coarse plaquette with $L_c=2$, the eight boundary links frozen with coarse holonomy $-1$, no outer staples on the four spokes. With $R_i=S_iK_iS_{i+1}^{-1}$ the block action is $bN\,\mathcal E$ with $n=4$, and the remaining variable $S_1$ is free. So for even $N\ge8$ the block has at least three components of global maximisers. For $N=8$ they are $k=0$ and $k=8$ (all four fine plaquettes equal to the centre element $e^{\mp i\pi/4}$) and $k=4$. (b) Soft kernel with $a=b$ and no outer staples: Lemma RED of row 1753 gives the ring with $n=8$; even $N\ge16$.

**Corollary RING-N1. PROVED (constants not computed).** In case (a) or (b) with at least three components, the block law $\propto e^{t\,bN\mathcal E}$ has Poincaré constant at most $Ce^{-t\delta/2}$ for all $t>0$, with $\delta>0$. The wells persist for all outer staples of size below some $f_0>0$. *Proof.* Let $\mathcal M_k$ be one component, $r$ less than half its distance to the others, and $\delta$ the gap between $\max\mathcal E$ and the maximum of $\mathcal E$ on the shell $r/2\le\operatorname{dist}(\cdot,\mathcal M_k)\le r$; $\delta>0$ by compactness. Use the test function of Corollary W3 of row 1753 with the ball replaced by the $r$-neighbourhood of $\mathcal M_k$. A perturbation of sup norm below $\delta/4$ keeps a gap $\delta/2$ on the shell. $\square$

**Twin table for the centre-frustrated ring with no outer staples** ($n$ bonds, equal couplings):

| group | components of maximisers | source |
|---|---|---|
| U(1) | 2 | row 1753, section 6 |
| U($N$) | $N+1$ (no determinant condition; ARGUED from the proof above) | this row |
| SU(2) | 1 (a 2-sphere) | row 1753, Theorem RING; (iii) with $N=2$ |
| SU($N$), even, $N<2n$ | 1 | (iii) |
| SU($N$), even, $N\ge2n$ | $2\lfloor N/(2n)\rfloor+1\ge3$ | (iii) |

Not treated: odd $N$ (then $-1\notin SU(N)$; for a central twist $e^{2\pi im/N}$ the bound of (i) is not reached and the maximisers are not found here); unequal couplings (ARGUED, not proved: the bond angles then differ, and for generic couplings the determinant conditions leave only $k=N/2$ as an exact maximiser; the other sectors stay as near-maximisers with a deficit of order $(2k-N)^2/N$).

**Lemma MC (the test function for a fluctuating filling number). PROVED (an inequality).** Let $\ell$ be a closed fine path of length $j$ that uses each link once, $g$ a smooth real function on the circle, and $F=\tau(g(U_\ell))=\frac1N\sum_kg(\theta_k)$, $\theta_k$ the eigenvalue angles of $U_\ell$. For every law $\nu$ on fine fields with Poincaré constant $\gamma$,

$$\gamma\operatorname{Var}_\nu(F)\le\frac j{N^2}\,\mathbb E_\nu\Big[\frac1N\sum_kg'(\theta_k)^2\Big]\le\frac{j\,\|g'\|_\infty^2}{N^2}\,\mathbb E_\nu\big[\text{fraction of the }\theta_k\text{ in }\operatorname{supp}g'\big]. \tag{MC}$$

*Proof.* $g(U)=\sum_m\hat g_mU^m$, so $F$ is smooth and its derivative along $U_\ell e^{tZ}$ is $\tau(-ig'(U_\ell)Z)$. A unit step on one link gives a skew $Z$ with $|Z|=1/N$. By the trace Cauchy-Schwarz inequality each link gives at most $|g'(U_\ell)|^2/N^2$ to $|\nabla F|^2$. $\square$

**Lemma MC′ (odd rank: the variance is free). PROVED (an inequality).** Let $N$ be odd and let $\nu$ be a law on fine fields that is invariant under complex conjugation $U\mapsto\bar U$. Let $\ell$ be as in Lemma MC, $0<\varepsilon<\pi/2$, and $A_\varepsilon$ the event that $U_\ell$ has an eigenvalue within angle $\varepsilon$ of $1$ or of $-1$. Then the Poincaré constant of $\nu$ satisfies

$$\gamma\ \le\ \frac{C\,j}{\varepsilon^2}\cdot\frac{\nu(A_\varepsilon)}{1-\nu(A_\varepsilon)},\qquad C\ \text{a numerical constant}. \tag{MC′}$$

*Proof.* Take $g$ smooth and odd on the circle, $g=\frac12$ on $(\varepsilon,\pi-\varepsilon)$, $\|g'\|_\infty\le2/\varepsilon$, and $G=\operatorname{Tr}g(U_\ell)$. Off $A_\varepsilon$, $G=\frac12(k_+-k_-)$ with $k_\pm$ the numbers of eigenvalues in the upper and lower half circle; $k_++k_-=N$ is odd, so $|G|\ge\frac12$. Take $h$ smooth and odd with $h(x)=\operatorname{sign}x$ for $|x|\ge\frac12$, $|h'|\le4$, and $F=h(G)$. Off $A_\varepsilon$: $F=\pm1$ and $\nabla F=0$. On $A_\varepsilon$: $|\nabla F|^2\le16|\nabla G|^2\le16j\|g'\|_\infty^2$ by the proof of Lemma MC. Conjugation maps $\theta_k\mapsto-\theta_k$ and $F\mapsto-F$, so $\mathbb E_\nu F=0$ and $\operatorname{Var}_\nu F\ge1-\nu(A_\varepsilon)$. $\square$

So at odd rank a conjugation-invariant frustrated background needs **one** estimate to give a small gap: the probability of an eigenvalue near $\pm1$. The U(1) two-well statement of row 1753 is the case $N=1$ (the "eigenvalue" is the plaquette angle and $\nu(A_\varepsilon)\le e^{-c\beta}$). For U($N$), $N$ odd, twist $-1$, at fixed $N$ and large $\beta$ this gives a gap $\le e^{-c\beta}$ with no count of components. For even $N$ the filling number can be $N/2$ and one needs its variance (Lemma MC).

**Reading (ARGUED).** Take $g=1$ near one group of eigenvalue angles and $g=0$ near the other. Then $NF$ is the filling number $k$ and $g'$ lives in the gap between the groups. If, at a background, the eigenvalue density of $U_\ell$ has two arcs (two cuts) and $k$ fluctuates, then $\operatorname{Var}(NF)\ge c$ and the right side of (MC) is the probability of an eigenvalue in the gap, of order $e^{-\kappa N}$. So $\gamma\le Ce^{-\kappa N}$. The determinant does not lock $k$: a shift of $k$ by one is repaired by a common phase of size $1/N$ on all colours, at an action cost of order $b(2k-N)^2/N$ per plaquette. The eigenvalue repulsion gives an imbalance $m=k-N/2$ an energy of order $m^2$, so $k$ has a variance of order one (not zero). This gives the large-$N$ form of the large-field problem:

- The bad backgrounds are those at which some loop has a **two-cut** conditional spectrum. The slow variable is the filling number. The bottleneck is one eigenvalue crossing the gap: speed $N$, not $N^2$. A centre-frustrated coarse plaquette (holonomy $-1$ on $r\ge1$ colours) is such a background when the coupling is weak enough that the arcs at $\pm\pi/L^2$ do not merge. The price of the background is $e^{-cNr}$.
- The U(1) wells are the case $N=1$ ("one eigenvalue, two arcs"). SU(2) is the exception: its two eigenvalues are tied, $k=1$ always, and the two U(1) wells are joined by a rotation (Theorem RING). From $N=3$ on the filling number is free again. So the one-well property of SU(2) does not extend to large rank. (For $N\ge3$ odd and for small even $N$ this is ARGUED from the soft determinant; the exact classical statement is (iii).)
- Whether this kills the sup form at $\lambda\in[1,2]$ is a question about one number: do the arcs merge? Section 4.6 estimates it. Result (ARGUED, with a float guide): for $L=2$ and a hard kernel the threshold of the 2D twin is near $\lambda=1$, the lower end of the window; for $a$ of order one or $L\ge3$ the spectrum is one-cut in the window. The threshold is rank-uniform, in contrast to the classical wells of 4.1, which need $\lambda\lesssim10^{-3}$.

For $\mu_V$ the mechanism needs no tuned exterior (each colour sits in a U(1) well, and row 1753 shows the U(1) wells need no outer staples). So, ARGUED: at weak coupling (two-cut range) the sup form fails for $\mu_V$ at centre-frustrated backgrounds, with $\gamma(V)\le e^{-\kappa N}$. Not proved: it needs the two-cut large-deviation estimate for $\mu_V$.

Status of step 4b: done (time on the next line).
- Step 4b closed at 22:37Z (date -u).
- Float guide for Theorem RING-N (i) (proves nothing; numpy, under the numeric lock, memory 69% free; script `/tmp/lv5-fable-1746/ringn_float.py`, seed 1): random ascent on $\{R_n\cdots R_1=-1\}$, four starts each. $(N,n)=(2,4)$: values 5.6567 to 5.6568, bound 5.65685. $(4,4)$: 11.295 to 11.300, bound 11.3137. $(8,4)$: 21.71 to 22.06, bound 22.627 (ascent not converged). $(4,3)$: 5.993 to 5.995, bound 6. No value above the bound. The ascent always ended in the sector $k=N/2$; it did not sample the sectors $k=0,8$ of $N=8$.

### 4.6 Estimate of the two-cut threshold (ARGUED; it corrects my first guess)

My first guess used the Gross-Witten arc of a free plaquette and gave "one cut in the window". That guess was wrong in two places: the arcs of a frustrated plaquette hold half of the eigenvalues each, and the product constraint makes each plaquette stiffer. The estimate below replaces it.

**The twin.** In two dimensions the fine plaquettes are independent. Take the heat-kernel action, $K_\tau(e^{i\theta})\approx e^{-N\sum\theta_j^2/(2\tau)}$ for small $\tau$; the Wilson weight $e^{(2N/\lambda)\operatorname{Re}\operatorname{Tr}}$ matches $\tau=\lambda/2$ at Gaussian order, and a kernel bond of strength $a$ matches $\tau=1/a$. For a ring of bonds with times $\tau_i$, $T=\sum\tau_i$, and central twist $-1$, the law of one bond variable is exactly

$$R_p\ \sim\ K_{\tau_p}(R)\,K_{T-\tau_p}(-R^{-1})/K_T(-1)$$

(convolution of heat kernels; the twist is central). This is the law at time $\tau_p$ of a Brownian bridge on the group from $1$ to $-1$ in time $T$.

**Line approximation.** Drop the winding sectors. Then the eigenvalue angles of $R_p$ are those of the Hermitian matrix $\frac{\tau_p}T\pi S+\sigma\,\mathrm{GUE}$, with $S$ a sign matrix (half $+1$, half $-1$), $\sigma^2=\tau_p(T-\tau_p)/T$, GUE normalised to the semicircle of radius 2.

**The criterion for that Hermitian model (derived here from Pastur's equation; Pastur 1972, CITED from memory, as are Brézin and Hikami 1998, Bleher and Kuijlaars 2004, Tracy and Widom 2006, who treat the same closing of a gap).** For $M=\alpha S+\sigma\,\mathrm{GUE}$ the Stieltjes transform solves $G=u/(u^2-\alpha^2)$, $u=z-\sigma^2G$. At $z=0$ put $G=ig$: either $g=0$ or $\sigma^4g^2=\sigma^2-\alpha^2$. So the density at $0$ is positive if and only if $\alpha<\sigma$. **Two cuts if and only if $\alpha>\sigma$.**

**Result.** With $\alpha=\pi\tau_p/T$:

$$\text{two cuts}\iff\pi^2\tau_p>T\,(T-\tau_p). \tag{2C}$$

Hard kernel, $n$ equal bonds: $\tau<\pi^2/(n(n-1))$. In the 2D twin a coarse plaquette of side $L$ is a ring of $n=L^2$ fine plaquettes.

| case (2D twin, $\tau=\lambda/2$; values of the line estimate (2C), lowered by the float guide below) | two cuts for |
|---|---|
| $L=2$, hard kernel ($n=4$) | $\tau<\pi^2/12=0.822$, $\lambda<1.64$ |
| $L=2$, kernel $a$ (ring of row 1753: four bonds $\tau$, four bonds $1/a$), $\lambda=1$ | $a>8.2$ |
| same, $\lambda=1.5$ | $a>33$ |
| same, $\lambda=2$ | no $a$ |
| $L=3$, hard kernel ($n=9$) | $\lambda<0.27$ |

**Corrections not made.** (i) On the circle the two groups also repel around the back ($\theta=\pi$). A first-order count moves the hard $L=2$ threshold from $0.82$ to about $0.7$ ($\lambda\approx1.4$). (ii) The Wilson weight is softer than its Gaussian match at angles near $\pi/4$; this lowers the threshold in $\lambda$ further. (iii) In four dimensions a fine plaquette is stiffer than in two (the mean of $1-\operatorname{Re}\tau U_p$ is $\lambda/8$ against $\lambda/4$ at weak coupling). GUESSED: the effective time is $\tau\approx\lambda/4$; then (2C) gives two cuts at $\lambda=2$ for $a>8.2$ and at $\lambda=1$ for $a>5.7$. (iv) The filling number must fluctuate (variance of order one) and an eigenvalue in the gap must cost $e^{-\kappa N}$; both are standard for two-cut ensembles and are not proved here.

**Float guide (Monte Carlo; it proves nothing).** Script `ring_mc2.py` (numpy, Metropolis, under the numeric lock, memory 72% free; sha256 starts a7995a50aecfb259). Model: the hard-kernel ring itself with the Wilson weight, $n=4$ matrices of $SU(N)$ with $R_4R_3R_2R_1=-1$ and weight $e^{(2N/\lambda)\sum\operatorname{Re}\operatorname{Tr}R_i}$; start at the $k=N/2$ maximiser; 80,000 steps; seed 2. Pass and fail criteria were written in the script before the run: two arcs show as an eigenvalue density at angle $0$ that goes to zero as $N$ grows. Printed: the density of the eigenvalue angles of $R_1$ and $R_4$ in $|\theta|<0.03$, in units of the uniform density.

| $\lambda$ | 0.4 | 0.6 | 0.8 | 1.0 | 1.2 |
|---|---|---|---|---|---|
| $N=24$ | 0.000 | 0.010 | 0.227 | 0.757 | 1.226 |
| $N=48$ | 0.000 | 0.000 | 0.061 | 0.485 | 0.983 |
| variance of the filling number, $N=48$ | 0.000 | 0.000 | 0.004 | 0.047 | 0.110 |

Reading of the run: two arcs at $\lambda\le0.8$; one arc at $\lambda=1.2$; the threshold of this twin is near $\lambda=1$ (between 0.8 and 1.2; the density at $0$ still falls with $N$ at both $\lambda=1.0$ and $1.2$, by the factors 0.64 and 0.80). So (2C) with the Gaussian match overstates the two-cut range by a factor of about 1.6; corrections (i) and (ii) are larger than the first-order count. Limits of the run: two sizes only, one seed, a short chain, a start inside one sector, no error bars. An earlier run at $N=12$ could not resolve the gap (bins too wide). In the two-arc range the filling number did not move during the run. This is the slow variable of Lemma MC, seen in the Markov chain; it is also the reason why the chain cannot measure the variance of the filling number there.

**Reading.** In the 2D twin with a hard kernel and $L=2$ the two-cut threshold is near $\lambda=1$ (floats), against $1.64$ from (2C). The ladder's window $\lambda\in[1,2]$ starts at this threshold. In four dimensions a fine plaquette is stiffer (correction (iii), GUESSED factor 2 in $\lambda$), which would put the threshold near the upper end of the window. A soft kernel moves the threshold down: by (2C) scaled to the float value, at $\lambda=1$ no $a$ gives two cuts in the 2D twin. For $L\ge3$ the threshold is far below the window. So: **whether the centre-frustrated plaquettes are two-cut in the window is undecided; for $L=2$ with a hard or very stiff kernel the window is at the threshold.** If they are two-cut, Lemma MC gives $\gamma(V)\le e^{-\kappa N}$ there and the sup form fails in the window; the design can avoid this with $L\ge3$ or a kernel of order one. Theorem B wants a stiff kernel for (B2) (row 1741, section 6), which pushes toward the threshold. None of this is a proof. It names the bad set and the one number that decides it.

## 5. How Theorem B must change: the floor form (Theorem B′)

The sup form is proved only in the soft window (3.2), and both of its inputs have the same weak point (3.3, item 2). This section proves the version of Theorem B that allows a set of bad backgrounds. Its conclusion is weaker: clustering down to a floor. It gives the planar ($N\to\infty$ first) statement. It does not give the fixed-$N$ target; 5.4 says why and what is missing.

Definition. A law $\nu$ with Dirichlet form $\nu|\nabla F|^2$ satisfies a **weak Poincaré inequality** $(C,\varepsilon)$ if $\operatorname{Var}_\nu(F)\le C\,\nu|\nabla F|^2+\varepsilon\operatorname{osc}(F)^2$ for all smooth $F$. (The name and the use for decay rates are due to Röckner and Wang, J. Funct. Anal. 185 (2001); CITED from memory, not read in this session. The three proofs below are self-contained.)

### 5.1 Lemma T′ (two scales with a good set)

**PROVED.** Setting of Lemma T of row 1741: $\nu$ a law on $SU(N)^\Lambda$ with a smooth positive density, kernel $k_a$, joint law $\hat\nu$, coarse marginal $\nu'$, $n_c$ coarse links. Let $G$ be a Borel set of coarse fields and $p=\nu'(G^c)$. Suppose

- (a) for every $V\in G$ the conditional law $\hat\nu(\cdot|V)$ has Poincaré constant $\ge\gamma_f$;
- (b) $\nu'$ satisfies a weak Poincaré inequality $(C',\varepsilon')$.

Then $\nu$ satisfies the weak Poincaré inequality $(C,\varepsilon)$ with

$$C=\frac1{\gamma_f}+\frac{a^2L}{\gamma_f^2}\,C',\qquad\varepsilon=\varepsilon'+\frac p4\big(1+a^2N^2n_c\,C'\big). \tag{T′1}$$

*Proof.* Let $F$ be smooth on the fine field, $\bar F(V)=\mathbb E[F|V]$. Then $\operatorname{Var}_\nu(F)=\mathbb E\operatorname{Var}(F|V)+\operatorname{Var}_{\nu'}(\bar F)$.

First term. On $G$ use (a). On $G^c$ use $\operatorname{Var}(F|V)\le\operatorname{osc}(F)^2/4$. So $\mathbb E\operatorname{Var}(F|V)\le\gamma_f^{-1}\nu|\nabla F|^2+\frac p4\operatorname{osc}(F)^2$.

Second term. By (b), $\operatorname{Var}_{\nu'}(\bar F)\le C'\nu'|\nabla_V\bar F|^2+\varepsilon'\operatorname{osc}(\bar F)^2$, and $\operatorname{osc}(\bar F)\le\operatorname{osc}(F)$. For a coarse tangent $w$ of length one, $D_w\bar F=\operatorname{Cov}(F,D_w\Psi|V)$, so $(D_w\bar F)^2\le\operatorname{Var}(F|V)\operatorname{Var}(D_w\Psi|V)$. On $G$, as in Lemma T, this is at most $\gamma_f^{-2}a^2L\,\mathbb E[|\nabla_UF|^2|V]$ ((a) twice and (P5)). On $G^c$: $|D_w\Psi|=aN|\sum_c\operatorname{Re}\operatorname{Tr}(w_cV_c^*W_c)|\le aN^2\sum_c|w_c|\le aN\sqrt{n_c}$ for $N^2E(w)=1$, so $(D_w\bar F)^2\le\frac14\operatorname{osc}(F)^2a^2N^2n_c$. Take the supremum over $w$, integrate, and add. $\square$

With $G$ the whole space, $p=0$ and $\varepsilon'=0$ this is Lemma T.

### 5.2 Lemma D and Lemma G′ (decay and clustering down to a floor)

**PROVED — Lemma D.** Let $P_t$ be the Langevin semigroup of a law $\mu$ on a product of copies of $SU(N)$ with a smooth positive density. If $\mu$ satisfies the weak Poincaré inequality $(C,\varepsilon)$, then for all smooth $F$ and $t\ge0$: $\operatorname{Var}_\mu(P_tF)\le e^{-2t/C}\operatorname{Var}_\mu(F)+\varepsilon\operatorname{osc}(F)^2$.

*Proof.* $y(t)=\operatorname{Var}_\mu(P_tF)-\varepsilon\operatorname{osc}(F)^2$ has $y'=-2\mu|\nabla P_tF|^2\le-\frac2C(\operatorname{Var}_\mu(P_tF)-\varepsilon\operatorname{osc}(P_tF)^2)\le-\frac2Cy$, because $\operatorname{osc}(P_tF)\le\operatorname{osc}(F)$. So $y(t)\le e^{-2t/C}y(0)$ if $y(0)\ge0$, and $y(t)\le0$ if not. $\square$

**PROVED — Lemma G′.** Fix $\lambda>0$, $N\ge2$, $M\ge3$ and put $c=48e/\lambda$. If the Wilson law $\mu$ satisfies the weak Poincaré inequality $(C,\varepsilon)$, then for all smooth $F,H$ with link supports $A,B$ at distance $d$, with $m=1/(1+cC)$,

$$|\operatorname{Cov}_\mu(F,H)|\le\Big(\frac1c+C\Big)L(F)L(H)e^{-md}+\sqrt{2\varepsilon C}\,e^{-md/2}\big[L(F)\operatorname{osc}(H)+L(H)\operatorname{osc}(F)\big]+2\varepsilon\operatorname{osc}(F)\operatorname{osc}(H). \tag{G′1}$$

*Proof.* As in Lemma G of row 1741: $\operatorname{Cov}_\mu(F,H)=\mu[\operatorname{Cov}_{P_T(U,\cdot)}(F,H)]+\operatorname{Cov}_\mu(P_TF,P_TH)$. By (4) of row 1709 with $\rho=1$ and $c_1\le c$ the first term is at most $L(F)L(H)e^{-d}e^{2cT}/c$. For the second term, $\operatorname{Var}_\mu(F)\le C\,L(F)^2+\varepsilon\operatorname{osc}(F)^2$ and Lemma D give $\operatorname{Var}_\mu(P_TF)\le e^{-2T/C}C\,L(F)^2+2\varepsilon\operatorname{osc}(F)^2$, so $\operatorname{Var}_\mu(P_TF)^{1/2}\le e^{-T/C}\sqrt C\,L(F)+\sqrt{2\varepsilon}\operatorname{osc}(F)$. Use Cauchy-Schwarz and choose $T=d/[2(c+1/C)]$: then $-d+2cT=-2T/C=-md$. $\square$

### 5.3 Theorem B′ and the planar corollary

**PROVED, conditional — Theorem B′ (floor form of Theorem B).** Fix $\lambda>0$, $N\ge2$, $L\ge2$, $n\ge1$, $M=L^nM'\ge3$ and a tower as in row 1741 with $a_k\le a$. Let $G_k$ be a Borel set of level-$k$ fields, $p_k=\mu_k(G_k^c)$, and $n_k$ the number of level-$k$ links. Suppose

- **(B1′)** for $k=1,\dots,n$ and every $V^{(k)}\in G_k$, the law of $V^{(k-1)}$ given $V^{(k)}$ has Poincaré constant $\ge\gamma_f>0$;
- **(B2′)** the top law $\mu_n$ satisfies a weak Poincaré inequality $(C_n,\varepsilon_n)$.

Define downward $C_{k-1}=\gamma_f^{-1}+\theta C_k$, $\theta=a^2L/\gamma_f^2$, and $\varepsilon_{k-1}=\varepsilon_k+\frac{p_k}4(1+a^2N^2n_kC_k)$. Then the Wilson law satisfies the weak Poincaré inequality $(C_0,\varepsilon_0)$, and (G′1) holds with $C=C_0$, $\varepsilon=\varepsilon_0$.

*Proof.* Lemma T′ for $\nu=\mu_{k-1}$, from $k=n$ down to $k=1$ (the constants are monotone in $\gamma_f$ and $a_k$). Then Lemma G′. $\square$

With $G_k$ everything and $\varepsilon_n=0$ this is Theorem B of row 1741 in the form of check 1745.

**PROVED — Corollary B′-planar.** Let the hypotheses hold for all $N\ge N_0$ with $\gamma_f,C_n,a,L,n$ independent of $N$ and $M'$, and let $N^2\varepsilon_0(N,M')\to0$ as $N\to\infty$ along a family of tori (for example $\varepsilon_n=0$, $p_k\le e^{-\kappa N}$ and $n_1\le e^{\kappa N/2}$). Then for normalized loops $l,l'$ of lengths $j,j'$ at distance $d$,

$$\limsup_{N\to\infty}N^2\big|\operatorname{Cov}_\mu(\operatorname{Re}\tau U_l,\operatorname{Re}\tau U_{l'})\big|\le\Big(\frac1c+C_0\Big)jj'\,e^{-md},\qquad m=\frac1{1+cC_0}.$$

*Proof.* $L(\operatorname{Re}\tau U_l)\le j/N$ and $\operatorname{osc}\le2$ in (G′1). $\square$

This is exponential decay of the leading connected loop correlator, uniform in the volume in the stated order of limits. At fixed $N$ it holds for distances up to $d\approx\frac1m\log\frac1{8N^2\varepsilon_0}$, which is of order $\kappa N/m$ in the example.

### 5.4 What Theorem B′ does not give, and why the frozen-background design stops here

1. **Not the target of row 1709.** The target is uniform in the volume at fixed $N\ge N_0$. In (T′1) the floor carries the factor $p\,n_c$. For a per-block bad probability $q$ one has $p\approx q\,n_c$ at best. So $\varepsilon_0\to\infty$ with the volume at fixed $N$.
2. **The volume factor is not a defect of the proof alone.** PROVED under (LOCBAD) by Lemma GRIF: at fixed $N$, in a large volume, almost every background contains every local pattern. A design that freezes the background and asks the fluctuation law for a gap is then exactly as strong as the sup form. ARGUED: to reach the fixed-$N$ target the bad regions must not be frozen. They must be integrated with their own a priori bound (a small factor per bad block from the action of the configuration itself), and the gap or decay must be proved only through good regions. This is the architecture of Bałaban's large-field step (section 6) and of Theorem T of row 1708; check 1715, section 6, items 2 and 3, lists the two estimates it needs (a response estimate on good regions with holes and fixed exteriors; factorization across good regions). Sections 4.1 to 4.3 add one constraint to that list: the response estimate cannot be uniform in the frozen exterior of a good region either (row 1753 and Lemma EMB are exactly a frozen exterior that makes a second well). "Good" must be a property of the whole neighbourhood, fine field included.
3. **Equivalence test (rule "equivalent is not progress").** I cannot show that (B1′) with (B2′) is smaller than the target. For $a\to0$ the fluctuation law tends to the Wilson law and (B1′) is the target. For a stiff kernel (B1′) is a one-scale statement (correlations are cut at the block scale $L$ by the pinned lines), and (B2′) carries the multi-scale part. No proof route for the stiff case at $\lambda\in[1,2]$ is on file; section 6 says why Bałaban's route does not apply there. So Theorem B′ is a correct replacement of Theorem B. It is not a reduction of the crux.

Twins. Lemma T′, Lemma D, Lemma G′ (with the U(1) form of Lemma 2 of row 1709) and Theorem B′ hold for every compact group; they do not read the group. For U(1) at weak coupling (B2′) fails for every finite tower (the top law is massless), so nothing false follows. SU(2): all hold at $N=2$; the floor is small only if $p_k$ is small, and at fixed rank the only small parameter for $p_k$ is $e^{-c\beta}$.

Status of step 5 (22:31Z, date -u): done.

## 6. What Bałaban's method and the Sussman-Alpoge account do with large fields, and the large-$N$ count

### 6.1 The method at small coupling (CITED)

Sources as indexed here; I did not open the source lines in this session. Bałaban, CMP 95 to 122 (1984 to 1989), through library/lit-balaban.md and library/lit-large-field.md. Sussman and Alpoge (text written with Claude and Codex), outline `YM4_sketch_500.tex` at commit 31a47c543775, through library/sa-index/chunk-08.md and chunk-16.md. Line numbers are those of the outline as the index gives them. All statuses are the index's ("sketched", "assumed", "proved in detail"); none is checked by me.

1. **No estimate is uniform in the background.** The fluctuation analysis is made only on regular backgrounds: the background theorem (outline 9660, "(U)") and the propagator bounds (outline (1c), 10107 ff.; Bałaban CMP 99, 389-434, Theorems 3.1 and 3.3 as cited in lit-balaban) hold for $\varepsilon_1$-regular data. Its core is a gap of the constrained quadratic form on small fields (outline 8396 to 9582: "a gap for the classical flat fluctuation precision"; CF9, 8521 to 8548: curvature averaging is a contraction in dimension four, proved in detail).
2. **Large fields are found by tests on the configuration itself**, at each scale (outline (2a), 17315 to 17346: step tests, boxing, regions; a test also fails when its object is undefined).
3. **Each failed test pays a small factor from the positive action of that configuration** (outline Lemma 2.5, 17676 to 17682, sketched; the energy of averages, 17684 to 17691, sketched; "no integration is undone", 17693, citing Bałaban CMP 122, p. 383). The factor is $e^{-p_0(g)}$ with $p_0$ a power of $\log g^{-2}$, taken from $e^{-c\varepsilon^2/g^2}$.
4. **Bounds at a fixed exterior do not multiply; pointwise majorants do** (outline 17808 to 17822: "fixed-exterior integral bounds cannot be multiplied, but component-local pointwise majorants yield a whole-label estimate"). This is the same point as Lemma GRIF and item 2 of 5.4: a frozen exterior is the wrong object.
5. **Large-field regions are integrated, not conditioned on** (outline (2b), 17497 ff.; the R operation of Bałaban CMP 122, 175-202 and 355-392, not readable here per lit-large-field).
6. **The block average** is a mean over all contours of a block (outline 7931 ff., 8465 ff.: plain and straight averaging over the $n^4$ sites of a centred block). Row 1741 uses one straight path per coarse link. So only a fraction $L^{-3}$ of the fine links feels the kernel. ARGUED: in the Gaussian picture at $U=1$ the form $\frac4\lambda|dv|^2+2a\sum_c|\sum_{e\in c}v_e|^2$ still has a positive lower bound on fields transverse to the fine gauge directions, of order $\min(a/L^2,\ \lambda^{-1}L^{-3})$ instead of Bałaban's $L^{-2}$ (a smooth mode can avoid the lines at a curl cost of order $L$ per coarse link). Not computed exactly.

So the architecture that the lead's note asks for (large-field regions as a separate polymer gas) is Bałaban's, and Theorem B in its sup form is not what his method proves at any coupling.

### 6.2 The same split at large $N$: where it exists and where it does not

**PROVED — the small factor at large $N$.** If $\|1-U_p\|_{op}\ge\varepsilon$, then $N-\operatorname{Re}\operatorname{Tr}U_p\ge\varepsilon^2/2$, so the Wilson weight of that plaquette is at most $e^{-N\varepsilon^2/\lambda}$ times its maximum. (One eigenvalue $e^{i\theta}$ has $|1-e^{i\theta}|\ge\varepsilon$, and $1-\cos\theta=|1-e^{i\theta}|^2/2$.) With $g^2=\lambda/N$ this is Bałaban's $e^{-\varepsilon^2/g^2}$. The cost of a rank-$r$ large field is $e^{-Nr\varepsilon^2/\lambda}$: speed $N$, as in 4.5.

**PROVED — Lemma R (no plaquette is small at order-one $\lambda$).** For the Wilson law on a torus of side $M\ge3$, every $N\ge2$ and $\lambda>0$, with $\lambda'=\lambda(1-N^{-2})$ and $w=\mathbb E\operatorname{Re}\tau(U_p)$:

$$w\le\frac{12}{\lambda'}(1-w^2),\qquad\text{hence}\qquad\mathbb E\,\tau(|1-U_p|^2)=2(1-w)\ \ge\ \frac{2\lambda'}{24+\lambda'} . \tag{R1}$$

*Proof.* Fix a link $e$ and write $f=\sum_{p\ni e}\operatorname{Re}\operatorname{Tr}U_p=\operatorname{Re}\operatorname{Tr}(U_e\Sigma)$, $\Sigma$ the sum of the six staples. For the basis $(X_a)$ of the link metric, $\sum_aX_a^2=-(1-N^{-2})$, so $\sum_aD_{e,X_a}^2f=-(1-N^{-2})f$. Integration by parts in $U_e$ gives $\mathbb E\sum_aD_{e,X_a}^2f=-\mathbb E\sum_a(D_{e,X_a}f)(D_{e,X_a}\Phi)$, and $D_{e,X}\Phi=\frac{2N}\lambda D_{e,X}f$. Also $\sum_a(D_{e,X_a}f)^2=|\pi(\Sigma U_e)|^2$ with $\pi$ as in row 1709. So $\sum_{p\ni e}\mathbb E\operatorname{Re}\tau(U_p)=\frac2{\lambda'}\mathbb E|\pi(\sum_{p\ni e}h_p)|^2$, where $h_p$ is the plaquette holonomy based at the end of $e$. For a unitary $h$, $|\pi(h)|^2\le\tau(1-(\operatorname{Re}h)^2)\le1-(\operatorname{Re}\tau h)^2$. So $|\pi(\sum_ph_p)|^2\le6\sum_p(1-(\operatorname{Re}\tau U_p)^2)$. All plaquettes have the same mean $w$ by the lattice symmetries, and $\mathbb E(\operatorname{Re}\tau U_p)^2\ge w^2$. This gives $6w\le\frac{72}{\lambda'}(1-w^2)$. Then $w\le\frac{24}{\lambda'}(1-w)$. $\square$

Numbers: at $N=\infty$, $\mathbb E\tau|1-U_p|^2\ge0.080$ at $\lambda=1$ and $\ge0.154$ at $\lambda=2$. The weak-coupling value is $\lambda'/4$ (equipartition; ARGUED), so (R1) is within a factor about 3 for small $\lambda$. Since $\|1-U_p\|_{op}^2\ge\tau|1-U_p|^2\in[0,4]$: $\Pr\{\|1-U_p\|_{op}\le\varepsilon\}\le1-\frac14\big(\frac{2\lambda'}{24+\lambda'}-\varepsilon^2\big)$ for each plaquette.

**PROVED — Lemma R2 (the block field is never close to the block average).** Under the joint law, given $U$, $V_c=W_c\xi_c$ with the $\xi_c$ independent, of density $\propto e^{aN\operatorname{Re}\operatorname{Tr}\xi}$. With $a'=a/(1-N^{-2})$,

$$\mathbb E\operatorname{Re}\tau(V_c^*W_c)\le\frac{2a'}{1+2a'},\qquad\mathbb E\,\tau(|V_c-W_c|^2)\ge\frac2{1+2a'} . \tag{R2}$$

*Proof.* The same integration by parts for one link with $\Phi=aN\operatorname{Re}\operatorname{Tr}\xi$ gives $(1-N^{-2})m=a\,\mathbb E|\pi(\xi)|^2\le a(1-m^2)\le2a(1-m)$ for $m=\mathbb E\operatorname{Re}\tau\xi$. $\square$ (At $N=\infty$, $a\ge1$ the exact value is $1/a$, from the Gross-Witten solution; CITED from memory. So (R2) is nearly sharp.)

**ARGUED — the three regimes.**

- *Small $\lambda$, stiff $a$, rank-uniform.* The fluctuation $v=\sqrt{\lambda/N}\times$(matrix with entries of order one) has operator norm of order $\sqrt\lambda$, not $\sqrt{\lambda N}$. So a small-field test $\|1-U_p\|_{op}\le\varepsilon$ with $\varepsilon=C\sqrt\lambda$ passes with probability $1-e^{-cN}$, and convexity of the constrained form needs $C\sqrt\lambda$ below a constant $\varepsilon_0(L)$. So Bałaban's split makes sense for $\lambda\le\lambda_0(L)$ with $\lambda_0$ independent of $N$, with the small factor $e^{-cN}$. There the statement to prove is: a fluctuation gap on backgrounds that pass the tests, and a factor $e^{-cN}$ per failed test. This is Bałaban's theorem in large-$N$ form. It is not written anywhere here and not attempted. By 4.5 its bad set must contain the two-cut backgrounds.
- *$\lambda\in[1,2]$ (the ladder's window).* By Lemma R the mean square of $1-U_p$ is at least $0.08$ to $0.15$ for every plaquette, and by Lemma R2 that of $V_c-W_c$ is at least $2/(1+2a)$. No field is small. The typical configuration fails every test of the Bałaban kind with a fixed small $\varepsilon$. There is no small-field region in which convexity gives the gap. Row 1709 and row 1741 show the same from the other side: $Q=E$ fails for $\lambda\le64$.
- *$\lambda>256/3$.* Proposition S: no split is needed.

**Consequence for LV5.** In the window $[1,2]$ the missing estimate is not a large-field estimate. It is the fluctuation gap at a **typical** background. Bałaban's method treats large fields given that estimate; it does not supply it, and its own source for it (convexity at small fields) is absent in the window. The large-field part proper has a clear large-$N$ form (4.5, the factor above) and is the easier half.
- Step 6 closed at 22:39Z (date -u).

## 7. What the rung reduces to, and the attacks that failed

### 7.1 The corrected rung

**(FG) — fluctuation gap at typical backgrounds (open).** Fix $\lambda\in[1,2]$, $L=2$ and a kernel strength $a>0$. There are $\gamma_f>0$, $\kappa>0$ and $N_0$ such that for all $N\ge N_0$ and all $M'$,

$$\mu'\{V:\ \gamma(V)<\gamma_f\}\ \le\ n_c\,e^{-\kappa N} .$$

Here $\gamma(V)$ is the Poincaré constant of the law $\mu_V$ of 3.1 and $n_c=4M'^4$. The speed $N$ (not $N^2$) is forced by 4.5 and 6.2: a rank-one bad field costs only $e^{-cN}$.

With (FG), Theorem B′ at $n=1$ needs one more input, (B2′) for the blocked law $\mu'$, and returns the planar statement of Corollary B′-planar. For $n>1$ it needs (B1′) at the higher levels, where the prior is the unknown blocked action.

(FG) is one precise statement. It is not shown to be smaller than the target (5.4, item 3). Its two halves are of unequal weight:

- **(FG-typ)**: $\gamma(V)\ge\gamma_f$ on a set $G$ given by finitely many tests on $V$ (and, in an annealed version, on $U$). This is the crux. At $N=\infty$ it is a Poincaré inequality on loop functions for the conditional master field: planar stability with a source on the coarse lines, of the same kind as (PS) of row 1708 (ladder PS; open on the weak side, row 1744).
- **(FG-rar)**: $\mu'(G^c)\le n_ce^{-\kappa N}$. Tools on file: the half-turn bound (H3) of row 1741 (exact, speed $N$, needs no gap), and the factor of 6.2. At effective strong coupling the log-Sobolev route of check 1715 gives speed $N^2$ about the finite-volume means.

### 7.2 Attacks on (FG-typ) and on the sup form, and why each stops

1. **Pointwise curvature (Bakry-Émery with $Q=E$).** Proposition S. It gives the sup form, but only for $\frac{256}{3\lambda}+2aL<1$. Below $\lambda=64$ the form $Q=E$ fails for the Wilson part alone (rows 1709, 1741), and the kernel term has the wrong sign by up to $2aL$.
2. **Small-field convexity plus rarity (Bałaban's method in large-$N$ form).** Section 6.2. The split exists for $\lambda\le\lambda_0(L)$, rank-uniform. In the window $[1,2]$ no field is small (Lemmas R and R2), so the small-field source of the gap is absent.
3. **Limits in the kernel strength.** For $a\to0$, (FG) is the target. For a hard kernel the fluctuation law is the Wilson law with the coarse lines held; Proposition S covers it only for $\lambda>256/3$ (with $v=0$ on held links, identity (F1) of row 1741 still applies; ARGUED for the gauge-fixed form, not written out). No expansion in $a$ or $1/a$ reaches the window.
4. **A counterexample to the sup form in the window.** Sections 4.1 to 4.5. Classical wells are below the entropy scale at $\lambda\in[1,2]$ (4.1). The well of row 1753 needs a frozen exterior (4.2). Colour order needs an unproved input (4.4). The two-cut mechanism (4.5) is rank-uniform and needs no tuning; 4.6 puts its threshold at the lower end of the window for a hard kernel with $L=2$ in the 2D twin (line estimate $1.64$; floats near $1.0$), so it does not decide the window, and it lacks the large-deviation estimate that would make it a proof.

Reductions made in this row: two (Theorem B to Theorem B′ with (FG); (FG) to (FG-typ) and (FG-rar)). Neither is a closure. By rule 4 of "How we work" I stop here and report.

### 7.3 A test that can decide the window (estimated in 4.6, not proved)

The open number is the two-cut threshold of the centre-frustrated ring. Section 4.6 estimates it in the 2D heat-kernel twin by (2C). The exact statement to prove, as one lane: for the law $K_{\tau}(R)K_{T-\tau}(-R^{-1})/K_T(-1)$ on $SU(N)$, (a) the limit eigenvalue density has two arcs if and only if $\tau<\tau_2(T)$, with the exact $\tau_2$ (winding sectors included); (b) in the two-cut phase the filling number has variance bounded below and $\Pr\{\text{an eigenvalue in the gap}\}\le e^{-\kappa N}$. With (a) and (b), Lemma MC gives $\gamma\le Ce^{-\kappa N}$ for the ring. Exact tools: the character expansion and the determinant form of $K_\tau$. The twin does not read the dimension of space-time (same caveat as row 1753, section 6); the four-dimensional number needs the conditional law of a fine plaquette inside $\mu_V$.

## 8. Statements of this row

| # | Statement | Label | Where |
|---|---|---|---|
| 1 | Proposition S: sup form of (B1) for $\frac{256}{3\lambda}+2aL<1$, $\gamma(V)\ge\sigma/2$, every $V$, $N\ge2$, $M$ | PROVED (uses Theorem F, Corollary G3 of row 1741) | 3.2 |
| 2 | Proposition N: the sup form forces factorization at every background; (N4): pointwise (B2) is, within $\pm2a$, a uniform bound on the conditional variance of the block force; the mean over backgrounds is $\le aN^2E(w)$ | PROVED | 3.3 |
| 3 | Lemma EMB: the second well of row 1753 exists for every even $N$ (frozen exterior) | PROVED by hand plus an exact check of 20 signs; rests on the unchecked certificate of row 1753 | 4.1 |
| 4 | The well of row 1753 does not pass to $\mu_V$ | ARGUED | 4.2 |
| 5 | Lemma GRIF: under (LOCBAD), almost every background is bad in large volume at fixed $N$ | PROVED (implication); (LOCBAD) open | 4.3 |
| 6 | Lemma ORB: $\gamma(V)\le j^2/(n\,\mathbb E|K_0(\bar O)|^2)$ at central backgrounds | PROVED (inequality); colour order ARGUED | 4.4 |
| 7 | Theorem RING-N: the centre-frustrated SU($N$) ring has $2\lfloor N/(2n)\rfloor+1$ components of maximisers; wells with no outer staples for even $N\ge2n$; Corollary RING-N1 | PROVED by hand (float guide agrees with (i)) | 4.5 |
| 8 | Lemma MC: filling-number test function; Lemma MC′: at odd rank and conjugation symmetry, $\gamma\le Cj\varepsilon^{-2}\nu(A_\varepsilon)/(1-\nu(A_\varepsilon))$ | PROVED (inequalities); two-cut reading ARGUED | 4.5 |
| 9 | Lemma T′, Lemma D, Lemma G′, Theorem B′, Corollary B′-planar | PROVED (Theorem B′ conditional on (B1′), (B2′)) | 5 |
| 10 | The frozen-background design cannot reach the fixed-$N$ target | PROVED under (LOCBAD); else ARGUED | 5.4 |
| 11 | Lemma R: $\mathbb E\tau|1-U_p|^2\ge2\lambda'/(24+\lambda')$; Lemma R2: $\mathbb E\tau|V_c-W_c|^2\ge2/(1+2a')$ | PROVED | 6.2 |
| 12 | Bałaban's split exists for $\lambda\le\lambda_0(L)$ rank-uniformly and not in $[1,2]$ | ARGUED | 6.2 |
| 13 | Two-cut criterion $\pi^2\tau_p>T(T-\tau_p)$ for the centre-frustrated ring (2D heat-kernel twin, line approximation); float guide for the hard ring: threshold near $\lambda=1$. At $L=2$ the window is at the threshold for a hard kernel, one-cut for $a$ of order one and for $L\ge3$ | ARGUED (Pastur step derived; the rest estimates and floats) | 4.6 |
| 14 | (FG), (FG-typ), (FG-rar) | open | 7.1 |

Twins, in one place. U(1): statements 2, 5, 8, 9 hold and do not read the group; 1 has no U(1) form (no Ricci term); 6 is empty; 7 gives two wells. SU(2): all hold at $N=2$; 7 gives one component (row 1753); the filling number of 8 is locked. Large $N$: 7 and 8 give wells again. So the order is U(1) two wells, SU(2) one, SU($N\ge2n$) many. A design that relies on the SU(2) one-well property does not pass to large rank.

## 9. Not done, and scripts

- No Lean check and no other-provider check of anything in this row.
- (FG) is not proved for any stiff kernel at any $\lambda\le256/3$. The sup form is not refuted in the window.
- The two-cut threshold is estimated (4.6), not proved: line approximation, Gaussian matching, 2D twin, and a Monte Carlo guide with two sizes and one seed. The large-deviation estimate that turns Lemma MC into $\gamma\le e^{-\kappa N}$ is not proved.
- Lemma EMB rests on row 1753's certificate (author only). Odd $N$ is not treated in 4.1 and 4.5. Unequal couplings in 4.5: only the exact maximiser statement is recorded.
- The fixed-$N$ polymer form is not written. Check 1715, section 6, lists its missing estimates; 5.4 adds one constraint.
- Sources not opened in this session: the Bałaban papers and the Sussman-Alpoge outline lines (used through the indexes); Röckner-Wang, Gross-Witten, Pastur, Brézin-Hikami, Bleher-Kuijlaars, Tracy-Widom (from memory; the step taken from Pastur is re-derived in 4.6).
- Scripts (scratch, outside the repository, `/tmp/lv5-fable-1746/`): `emb_signs.py` (exact, fractions, `python3 -I`; output printed in 4.1); `ringn_float.py` (floats, guide only; output summarised in 4.5); `ring_mc.py`, `ring_mc2.py` (Monte Carlo, guide only; output in 4.6). All ran under `scripts/lab_ops.py numeric-lock` with 69 to 71 percent memory free.

## Ladder update

Proposed changes to `library/ladders/LANGEVIN.md` (the lead decides):

| Rung | Statement | Status after this row | Gate |
|---|---|---|---|
| LV5 | Fluctuation gap for the block-conditioned law, uniform in the background | **Not closed. Sup form: PROVED only for $\frac{256}{3\lambda}+2aL<1$ (Proposition S); not refuted in the window; refuted for frozen-exterior blocks at weak coupling (row 1753; all even $N$ by Lemma EMB; with no outer staples for even $N\ge2n$ by Theorem RING-N).** Replace by LV5a to LV5d | other-provider check of Theorem RING-N, Lemma EMB, Theorem B′ |
| LV5a (new) | Theorem B′: floor form of Theorem B with good sets (Lemma T′, Lemma D, Lemma G′); planar corollary | PROVED conditional (unchecked), row 1746 | other-provider check |
| LV5b (new) | (FG-typ): gap at backgrounds that pass finitely many tests, $\lambda\in[1,2]$, stiff kernel | open; the crux; same kind as (PS) with a source (ladder PS, rung PS8w) | one proof lane after LV5c |
| LV5c (new) | Two-cut threshold of the centre-frustrated ring in the 2D heat-kernel twin, with the filling-number variance and the gap probability (7.3 (a), (b)) | ESTIMATED (4.6, ARGUED): line criterion $\pi^2\tau_p>T(T-\tau_p)$ (hard ring: $\lambda<1.64$); float guide for the hard Wilson ring: threshold near $\lambda=1$. So for $L=2$ and a hard kernel the window is at the threshold; one-cut for $a$ of order one or $L\ge3$. Proof open; the 4D number open | one proof lane; then the 4D number |
| LV5d (new) | (FG-rar): bad backgrounds have probability $\le n_ce^{-\kappa N}$; the bad set contains the two-cut backgrounds if LV5c says two cuts | open; tools: (H3) of row 1741, factor of 6.2 | after LV5b fixes the tests |
| LV5e (new) | Fixed-$N$ form: bad regions integrated, not frozen (Lemma GRIF; Bałaban's large-field step; Theorem T of row 1708 with check 1715) | not written | after LV5b |

Reroute advice. (1) Theorem B in the sup form should not be the target of any lane. Use Theorem B′ for the planar statement. (2) The crux in the window is the typical-background gap, LV5b. It is not a large-field problem, and Bałaban's method does not supply it there. (3) Row 1753's note to LV5 (bound $p_{plaq}$) is right for the easier half: at large $N$ the bad plaquettes are the two-cut ones, the slow variable is a filling number, and the price is $e^{-cN}$ per rank. By 4.6 the choice of kernel matters: with $L=2$ a hard kernel puts centre-frustrated plaquettes at the two-cut threshold in the window; $a$ of order one or $L\ge3$ keeps them one-cut (2D twin; the 4D number is open). (4) Ladder CONT should read 4.5: at rank above two the frustrated ring has several wells with no tuned staples, so the SU(2) reading of row 1753 ("the group is read at zero boundary staples") is special to $N=2$.

Steps 7 to 9 and the ladder update closed at 22:40Z (date -u).

Section 4.6 inserted and sections 7.3, 8, 9 aligned with it at 22:43Z (date -u).

Lemma MC′ added at 22:44Z (date -u).


Monte Carlo guide of 4.6 run and recorded; dependent statements aligned at 22:50Z (date -u).

RESULT: LV5 not closed. PROVED (author only, unchecked): the sup form of (B1) is proved only for 256/(3 lambda) + 2aL < 1 (Proposition S), is not refuted in the window, and forces factorization at every background, as does pointwise (B2) (Proposition N); Theorem B' (floor form with good sets: Lemma T', Lemma D, Lemma G') gives planar clustering, not the fixed-N target (Lemma GRIF, conditional); bad backgrounds in large-N form for frozen-exterior blocks: Lemma EMB (row 1753's well at every even N, exact sign check) and Theorem RING-N (the centre-frustrated ring has 2*floor(N/2n)+1 maximiser components with no outer staples; U(1) two, SU(2) one, SU(N >= 2n) at least three); Lemmas MC, MC', ORB (test-function bounds); Lemmas R, R2 (no small field at order-one coupling). ARGUED: the bad backgrounds are two-cut spectra with a filling number at speed N; line estimate pi^2 tau_p > T(T - tau_p) in a 2D twin (hard ring: lambda < 1.64) and a Monte Carlo guide (threshold near lambda = 1): for L = 2 and a hard kernel the window [1,2] starts at the threshold; one-cut for a of order one or L >= 3; undecided in 4D. OPEN: (FG-typ), the fluctuation gap at typical backgrounds in the window (kind of (PS); not shown smaller than the target); (FG-rar); the two-cut threshold as a theorem; the fixed-N polymer form.
