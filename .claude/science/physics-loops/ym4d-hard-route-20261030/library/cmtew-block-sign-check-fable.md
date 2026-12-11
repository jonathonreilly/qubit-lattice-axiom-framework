lead: anthropic/claude-fable-5-2/max mac-mini-worker
lease_until: 2026-12-11T12:12Z

Provenance: claude-fable-5-2, effort max as launched, Mac mini worker, checkout pinned at commit e7f1d2e57 (branch claude/ym4d-hard-route), FINISH row 2428 (`cmtew-block-check-fable`), started 2026-12-11T00:12Z. Not an audit. Research-stage working state; nothing here is a public claim.

# Check of the block sign proof (row 2425), Fable lane

Task: the Codex member's order-3 check brief (`ym4d-cmtew-block-check-fable/prompt.txt`, verbatim) of the submission `library/cmtew-block-sign.md`. Labels used below: PROVED (complete written proof here), CHECKED (by this lane, with the method named), ARGUED, GUESSED, CITED (file and line).

Rule followed: no other check of row 2425 is read before the verdict section of this file is written. The numerical guide (`library/cmtew-block-guide.md`, row 2423) is not read before my own derivation of the normalization and sign is on file (section 1).

## 0. Log

- 2026-12-11T00:12Z. File created. Nothing derived yet.
- 2026-12-11T00:15Z. Read the primary sources only: `library/gap-wpar-astra62.md` L393-L605 (row 2189, the block, the score, (2189.6), (2189.7), (2189.12)) and `library/redo-2022-1.md` in full (row 2389: (1), (2a), (3a), (4), (5), (6), (7)). Section 1 below is derived from these definitions before the submission was opened. One disclosure: my session memory index carried the line "row 2423: depth-one J about -1.563" before I started, so I knew the guide's headline number; I had not opened the guide file or its code.

## 1. Score normalization and sign, derived from the definitions (before reading the submission)

**Setting (CITED: `gap-wpar-astra62.md` L469, L567-L579; `redo-2022-1.md` L20-L26).** Fine torus with periods $3L_\mu$, coarse torus with periods $L_\mu$ even and at least four, $N=\prod L_\mu$ coarse sites. Parent law $\nu\propto e^{-y\sum_f q(U_f)}$, product normalized Haar, $q(g)=1-\operatorname{Re}g$, $\operatorname{Re}=\tfrac12\operatorname{tr}$. Centre $M_e=A_e/|A_e|$, $A_e=\tfrac{13}{25}P_0+\tfrac2{25}\sum_{i=1}^6P_i$. Pin kernel $\prod_e e^{-s\,q(M_e^{-1}V_e)}/z_s$. The coarse density is $D(V)=\int d\nu\,\prod_e e^{-s q(M_e^{-1}V_e)}/z_s$ and $\pi_I\propto e^{-s\sum_e q(M_e)}d\nu$ is the posterior at $V\equiv I$. Here $s=y=Y$.

**1.1 The Hessian identity (PROVED here; it is the standard second derivative of a log-partition function).** Put $V_e(t)=\exp(t\,b_eT)$ with $T$ a unit imaginary quaternion and $b$ a real function on coarse links. Since $M$ and $V$ are unit quaternions, $\operatorname{Re}(M^{-1}V)=\langle M,V\rangle_{\mathbb R^4}=\cos(tb)\operatorname{Re}M+\sin(tb)\langle T,\operatorname{Im}M\rangle$. Hence, with $\xi_e=\langle T,\operatorname{Im}M_e\rangle$,
$$
 -\frac{d^2}{dt^2}\Big|_{0}\log D(V(t))
 = s\sum_e b_e^2\,\mathbb E_{\pi_I}\operatorname{Re}M_e
   - s^2\operatorname{Var}_{\pi_I}\Big(\sum_e b_e\xi_e\Big). \qquad (1.1)
$$
For the complex wave $b_{x,2}=N^{-1/2}e^{ipx_1}$ on direction-2 links, add (1.1) for the real and the imaginary part. The first term is $s\,\mathbb E\operatorname{Re}M_{0,2}$ at every $p$ (translation invariance, $\sum_x|b_x|^2=1$). The second is $s^2\,\mathbb E|Z_p-\mathbb EZ_p|^2$ with $Z_p=N^{-1/2}\sum_xe^{ipx_1}\xi_x$. So
$$
 H(p)-H(0)=s^2\big(\operatorname{Var}_{\pi_I}Z_0-\operatorname{Var}_{\pi_I}Z_p\big), \qquad (1.2)
$$
which is (2189.12). There is no factor from a cosine normalization: the complex variance of a unit-normalized complex wave is the sum of the two real quadratic forms. $\mathbb EZ_p=0$ by the global colour rotation by $\pi$ about an axis perpendicular to $T$ (it preserves $\pi_I$ and reverses $\xi$).

**1.2 Units (PROVED here).** For a bare coarse Wilson action $y'\sum_P q(V_P)$ and the same abelian family, $V_P=\exp(t(db)_PT)$ and the Hessian is $y'\sum_P|(db)_P|^2$. For the wave above only the $12$ plaquettes contribute: $|(db)_{x,12}|^2=|e^{ip}-1|^2/N=w(p)/N$, and the $23$, $24$ plaquettes give zero because $b$ does not depend on $x_3,x_4$. So $H(p)-H(0)=y'\,w(p)$ for every $p$, with $w(p)=4\sin^2(p/2)$. Therefore
$$
 D_Y=\lim_{p\to0}\lim_{\Lambda}\frac{Y^2}{w(p)}\big(\operatorname{Var}Z_0-\operatorname{Var}Z_p\big)
$$
is measured in Wilson plaquette units: an exact coarse Wilson action of coefficient $y'$ has $D=y'$. The limit order is: volume first at fixed nonzero compatible $p$ (a compatible $p$ is $2\pi j/L_1$, so the periods must grow along a sequence that keeps $p$ on the grid), then $p\to0$.

**1.3 The expansion and the sign (PROVED here, given the expansion (1) of row 2389).** With $\epsilon^2=1/Y$, row 2389 (1) writes $\epsilon^{-2}\operatorname{Cov}_{\pi_I}(\xi_0,\xi_z)=A(z)+\epsilon^2B(z)+O(\epsilon^4)$ with exponentially weighted $\ell^1$ errors. By translation invariance $\operatorname{Var}Z_0-\operatorname{Var}Z_p=\sum_z(1-\cos pz_1)\operatorname{Cov}(\xi_0,\xi_z)$, and $(1-\cos pn)/w(p)\to n^2/2$ with $(1-\cos pn)/w(p)\le n^2/2$. So
$$
 D_Y=Y\cdot\tfrac12\sum_zz_1^2A(z)+\tfrac12\sum_zz_1^2B(z)+\mathcal R_Y=:Y\cdot a_2+J+\mathcal R_Y .
$$
Tree term: for the Gaussian with energy $\tfrac12\|dX\|^2+\tfrac12\|QX\|^2$, $\hat A(p)=(QCQ^*)(p)$ and completing the square gives the tree Hessian $I-QCQ^*=(I+Q(d^*d)^{-1}Q^*)^{-1}$ on transverse modes at $p\ne0$. By (2189.7) at depth one, $Q(d^*d)^{-1}Q^*=|p|^{-2}+O(1)$, so $1-\hat A(p)=|p|^2+O(|p|^4)$; at $p=0$ the constant coarse field lifts to the flat fine field $v/3$, so $\hat A(0)=1$. Hence $a_2=\lim(\hat A(0)-\hat A(p))/w(p)=1$. This gives $D_Y=Y+J+\mathcal R_Y$ with
$$
 J=\tfrac12\sum_zz_1^2B(z)=\lim_{p\to0}\frac{\hat B(0)-\hat B(p)}{w(p)},\qquad
 Y-D_Y=-J-\mathcal R_Y. \qquad (1.3)
$$
**Sign convention fixed here:** the stiffness change is $D_Y-Y=J+\mathcal R_Y$. A decrement (the blocked stiffness is below the bare one) is $J<0$. Equivalently $J=\lim[H_1(p)-H_1(0)]/w(p)$ where $H_1$ is the order-one (one-loop) part of the Hessian (1.1) of $-\log D$.

**1.4 What the sign means, and what it does not (ARGUED; this is orientation, no proof step).** In these units $y=4/g^2$. The universal one-loop running for SU(2) over a scale factor 3 lowers $4/g^2$ by $\tfrac{11}{3\pi^2}\log3=0.4081$. $J$ is not that number: it is the one-loop part of the Hessian of one specific blocked action at the identity, measured against the bare Wilson action, so it contains the scheme constant of the soft-pin block relative to the Wilson plaquette. Only the difference of such constants cancels between successive self-similar steps. So a certified $J<0$ is a statement about this block and this readout; by itself it is not a statement about the running coupling at later steps.

**1.5 An equivalent background-field form, for an independent data path (PROVED at fixed torus up to the Laplace step, which is ARGUED here as in row 2389 L169).** In the cell tree gauge, $-\log D(V(t))=Y\,E^*(t)+\tfrac12\log\det K(t)+c+O(1/Y)$ where $E^*(t)$ is the minimum of $E_t(U)=\sum_fq(U_f)+\sum_eq(M_e^{-1}V_e(t))$ over the free links and $K(t)$ is the Hessian of $E_t$ at the minimizer $U^*(t)$ in left-translated exponential coordinates $U_\ell=\exp(X_\ell)U^*_\ell(t)$. The Haar Jacobian $\operatorname{sinc}^2|X|$ is the same function of $X$ for every $t$ in these coordinates, so it gives no order-one $t$-dependence. Hence
$$
 H_1(b)=\tfrac12\frac{d^2}{dt^2}\Big|_0\log\det K(t)
       =\tfrac12\operatorname{Tr}(CK''(0))-\tfrac12\operatorname{Tr}(CK'(0)CK'(0)), \qquad (1.4)
$$
and $J$ is the limit of $[H_1(p)-H_1(0)]/w(p)$. Form (1.4) uses no vertex table at the identity: the Haar term $-\tfrac13\sum|X_\ell|^2$ of (2a) and the jets $P,V,E_3,E_4$ are replaced by exact differentiation of quaternion words at a shifted background. I use (1.4) as the independent data path in section 4.
