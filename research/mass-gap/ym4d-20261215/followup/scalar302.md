# SM302. Two marked half circles in the cubic scalar space

30 December 2026 UTC. Same-family working proof on [RM302](critic302.md) and the eight-octant extension of [NS110a §§2–3](neutral110full.md). [Exact tests](scalar302.py). No empirical input or independent verification.

Keep every hypothesis and quantity of RM302, including the **full** ordinary heats in $W$. Order the ratios $1=r^{\rm sc}_0\ge r^{\rm sc}_1\ge\cdots$ on the physical subspace fixed by every spatial translation, signed spatial coordinate permutation and flat center flip. Then
$$
 \sqrt\gamma\,(1-e^{C_n}(r^{\rm sc}_{b-1})^n)_+
              \le C_b W\ell/n .                                    \tag{1}
$$
This removes all other levels from the ordered test, including nonzero momentum. The restriction is made after ordinary Perron normalization.

## 1. One slab event

Use $\eta=h/n$, $w=n/L$, $L=64$, the conditioned stationary Gibbs laws $\nu_i$ and the local averages $Y_i$ of RM302 §§2–3. Replace its marked event by
$$
 \overline Y_i=n^{-3}\sum_{x\in(\mathbb Z/n)^3}\tau_xY_i,\qquad
 U_i=\{\overline Y_i>2/3\}.
$$
These events are disjoint since $\sum_i\overline Y_i\le1$. They have all the indicated spatial symmetries and time reflection about the slab midpoint. A flat flip restricts to a vertex gauge on each local box, even across a chosen seam. The ordinary four-torus estimate in RM302 (3) holds for $\overline Y_i$ by Jensen and spatial translation invariance.

Apply NS110a to each $\nu_i$ at this same side. Its extension construction uses only the stationary Gibbs property and spatial symmetries, available by [VG264 §1](vacuum264.md) also for these mixtures. In NS110a (2)–(3), retaining all eight spatial reflections inside the exponential gives the entropy bound with a prescribed average of the eight marginal histories. Reflection averaging makes each one equal to the prescribed law. Time averaging gives the forward bound for each segment. Spatial averaging preserves this bound by joint convexity. The resulting stationary law $Q_i$ is a mixture over displacements of the grid. At each placement every single open octant carries the required history. No agreement across a seam is assumed.

At most $6(w+1)/n$ of the translates, as a fraction, touch a seam, by two cuts per coordinate. Thus at least $0.89$ are safe at large $n$. For each safe translate, conditional on this placement,
$$
 E[(4/5-\tau_xY_i)_+^2]\le C\eta^2
$$
by the variance estimate in RM302 §3 and $\Pi F_i\ge4/5$ under $\nu_i$. If $U_i$ fails, the sum of these positive deficits over the safe translates divided by $n^3$ is at least $0.89(4/5)-2/3>0$, using nonnegative values elsewhere. Cauchy followed by averaging over placements gives $\epsilon_i=Q_i(U_i^c)\le C\eta^2$.

## 2. A return in bulk units

Let $H_i$ be the width-$w$ transfer with $U_i$ imposed in ordinary Perron units, $\kappa_i=\|H_i\|$ and $l_i$ the root of the row density of $Q_i$ relative to the ordinary stationary row law. Write $P_n$ for the ordinary stationary path. By [PE55 (2)](period55.md) as used in NS110a §3, the entropy of the $Q_i$ segment against $l_i(X_0)l_i(X_w)P_n$ is at most $C_n/L$. This uses equal expected endpoint log densities by stationarity, finite at fixed cutoff. The reference mass is $\langle l_i,R^w l_i\rangle\le1$. Restrict to the success bit and bound the reference failure mass by one. With $\mathcal H$ binary entropy in natural logs,
$$
 \kappa_i\ge\langle l_i,H_i l_i\rangle
 \ge \exp\left(-\frac{C_n/L+\mathcal H(\epsilon_i)}{1-\epsilon_i}\right)
 \ge e^{-C_n/L}(1-O(\eta)).                                         \tag{2}
$$
Indeed $\mathcal H(\epsilon_i)=O(\eta^2\log(1/\eta))$ and $C_n\eta^2=O(\eta)$ since $e^{C_n/2}\eta\le W\eta$ is small in the nontrivial case.

The marked operator is compact, self-adjoint by reflection and positivity preserving. Average a nonnegative maximizing eigenvector over the spatial group and normalize it again. It stays nonzero by its positive constant coefficient and remains an eigenvector by commutation. Thus (2) supplies the return needed in RM302 (4). The two tests with one and two copies in RM302 (5) still hold since a disagreement forces $\overline Y_i$ to differ by more than $1/3$. The two matrices in RM302 §5 now act on a span in the stated scalar space. Applying its minmax proof there gives (1).

**Decision.** Test $e^{C_n}(r^{\rm sc}_1)^n$ below one with fixed margin on the same growing auxiliary cube with $mW=o(n)$. This would give a simple vacuum on the unselected all-family completion in RM302 §5. A frozen sign in this scalar space still has ratio one, and a massless comparison can pass as in RM302 §6. Neither the estimates at logarithmic running, total interacting identification nor the positive physical edge follows from the extension alone.
