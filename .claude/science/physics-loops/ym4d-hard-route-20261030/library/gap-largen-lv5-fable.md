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

Nothing below this line is established until its section says so.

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
