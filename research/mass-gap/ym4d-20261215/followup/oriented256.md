# OW256. One long orientation suffices for the thermal vacuum comparison

29 December 2026 UTC. Working extension of [WV256](window256.md) with [CR141 §1](critic141.md) and [CP142 §2](period142.md). Pure isotropic four-dimensional SU(2), probability Haar and action $\beta(1-\operatorname{Tr}U_p/2)$, identical $\beta>0$ at all sizes of a comparison. All Perron divisors below are ordinary.

## 1. A common partition

In WV256 (1) replace the full heat by
$$
                 C_{n/2}/\lambda_n^{n/2}\le K<2                         \tag{1}
$$
on a sufficiently long but finite list $n=jb$ as in that note. Here $1<K<2$. $C_l$ is the raw partition on $l\times n^3$ averaging the eight electric twists in a **fixed long axis**, as in CP142. Then WV256 (2) and its local-law and matched-vacuum conclusions still follow. No bound on the seven ordinary nonzero flux sectors below a physical energy follows from this argument.

Keep this same twist average on arbitrary rectangles. When varying the reference length it is the neutral trace. When varying any other length it is $1/4$ times the trace on the four magnetic blocks with the even projection in the reference direction. The argument of CP142 §2 uses only the placement of the three twists, so applies also to mixed spectator lengths. In either case the normalized eigenvalues are in $[0,1]$ and an ordinary Perron one is included by CR141. On a cube the two traces after their respective coefficients agree by rotation.

At side $n$ write $Z=1+u$ for the neutral trace at time $n$ in ordinary Perron units. Write $x_i$ for the excited neutral eigenvalues raised to $n/2$, so $u=\sum x_i^2$, $v=\sum x_i$, $t=\max x_i$ and $\gamma=-2\log t$ is the neutral first loss over $n$. Denote the other list at half period **before** the factor $1/4$ by $y$, including the Perron and neutral entries. Then
$$
 \sum y^2=4Z,\quad \sum y\le4K,\quad
 Z\le K,\quad t\le\sqrt{K-1}.
$$
The ordinary half-period trace is at most $8(1+v)\le32K$ by positivity of the original twisted integrals. This will pay for the parts of WV256 using ordinary laws.

For the remaining list after deleting the entire neutral block put $E_R$ equal to the mean of $-2\log y$ with weights $y^2/(3Z)$. Define $E_N$ the same way on the neutral block with denominator $Z$. Zero entries carry zero weight. The four-direction average of the two energies is
$$
 E=\tfrac14(E_N+3(E_N+3E_R)/4)=(7E_N+9E_R)/16.
$$
If $t>0$, then
$$
 \begin{split}
 8Z(\gamma-E)
 &\ge 7[-\log t-t(v-t)/e]+9Z-3t(4K-1-v)\\
 &\ge4(1-t)(4-3t).
 \end{split}                                                           \tag{2}
$$
Indeed $\sum x_i^2\log(t/x_i)\le t(v-t)/e$ after setting aside one maximum. For the remaining magnetic and electric entries Jensen gives $E_R\le2\log[(4K-1-v)/(3Z)]$. Use $\log x\ge1-1/x$ on the resulting log ratio for $\gamma-E_R$. In the last line use $K\le2$, $Z\ge1+t^2$, $-\log t\ge1-t$ and $v\ge t$ with coefficient $t(3-7/e)>0$. In particular $\gamma-E\ge c=(1-\sqrt{K-1})/4>0$. Zero $t$ needs no selection argument.

## 2. Multiply the entire partition by four

Use **four times** the fixed twist average on every rectangle, with log pressure $P^*$. This gives four copies of the neutral list in the reference axis and one copy of the full transverse list in each other axis. The factor removes the $1/4$ coefficient before the inverse-length secants. Thus $P^*$ is convex and nondecreasing in each reciprocal length by positive spectral expansion, even though it need not be symmetric in the four axes. Its bulk limit is ordinary since the new partition lies between one half and four times the ordinary one, by inclusion of the positive untwisted term and twist deletion. At infinite time in any axis its top is the ordinary one.

Define $C_n^{\rm vac}=n^4(P_n-P_\infty)$ as in WV256, and $F_n^*=C_n^{\rm vac}+\log(4Z)$. With $A=16K$, the normalized half-period sum in each direction is at most $A$ by inclusion of the neutral entries in $y$. The secants of TV195 (1) give $0\le F_n^*\le15\log A$. Indeed going from one half period to infinity costs at most $2\log A/n^4$. Extending three spectators to infinity at most doubles the accumulated drop at each step, taking the largest of the four half-period pressures as starting upper and using convexity between inverse lengths zero, $1/n$, $2/n$. This bounds $C_n^{\rm vac}$ by $14\log A$.

For $d=b/n\le1/64$, repeating the four secants of WV256 §2 gives
$$
 F^*_{n+b}-F^*_n\ge4d(C_n^{\rm vac}-E-160\sqrt d).                      \tag{3}
$$
Here are the changes. At the old cube in a given axis write $\Psi(z)$ for the normalized positive sum at period $zn$, divided by the ordinary Perron power with the multiplicities just specified. For $3/4\le z\le1$, $\Psi(z)\ge4$ and $\Psi(1/2)\le32$. Thus the second derivative of $\log\Psi(z)/z$ is bounded in modulus by $200$ using
$$
 2\log(32)/z^3+16(4/e)/z^2+8(8/e)^2/z .
$$
The first derivative at one is minus that axis's entropy. Its absolute value is at most $2\log A<7$. The three mixed spectator drops are together at most $2\log A((1+d)^3-1)/n^4\le22d/n^4$. Use the backward length $l=\lfloor\sqrt{bn}\rfloor\ge(7/8)\sqrt{bn}$ as in WV256. The error in the slope inside the single-axis bound is at most $(100+22\cdot8/7)\sqrt d$. The four entropies average to $\log(4Z)+E$. Multiplying the telescope by $(n+b)^4$ and using $(1+d)^4\le1+5d$ proves (3).

Choose $J\ge\max(64,(640/c)^2)$ and $c\log(L/J)>15\log A$. If $\gamma-C_n^{\rm vac}<c/2$ at each starting side, then (2),(3) force increments at least $c/j$, contradicting bounded $F_n^*$. This selects one side with $\gamma-C_n^{\rm vac}\ge c/2$. The common factor four cancels between the pressure and the entropy.

## 3. Return to the ordinary law

Keep the **ordinary** compact laws in WV256 §3. Their half-period heat bound $32K$ pays for AV255 (1) and the bounded agreement costs. Every gauge-invariant mark there fits strictly inside a spatial half-cell. A flat flip can move to a cut outside the mark by a center gauge transformation on the intervening sites, constant through the slab. Thus the marked kernel commutes with all three flips. In AV255 (5) the inner vector at the Perron outer state is neutral, so the lower on the difference factor needs only the neutral $\gamma$.

The same applies to the event $U$ in WV256 (6). Average the two nonnegative maximizing singular vectors over the group of flips. The averages are nonzero by positivity and satisfy both singular equations, so their norms are equal by adjointness for $\kappa>0$. Normalize them together. Hence WV256 (8) holds with $z=\exp(-\gamma/8)$ from the neutral sector alone. This proves the stated extension, without assuming that every unmarked excited row is neutral.

For a control on the sector algebra take the common twist table eight at zero and zero elsewhere. Its ordinary eight electric charges all have weight one, whereas the long neutral average is one. This limiting table lacks strictly positive Wilson integrals. A hidden neutral static copy would double that average and fail the strict test. Independent massless signs as in WV256, with all twists acting trivially, can pass (1) at high speed while failing the separate early test. These are comparisons on spectral data only.

**Decision.** Keep the full ordinary [DP256 (1)](drift256.md) for arbitrary cutoff directions. For the local vacuum, test the long neutral partition (1) against the **ordinary** Perron power. Its crossed multiplicity cannot simply be dropped inside a logarithmic derivative. A further independent-copy power raises the partition ratio to that power and charges its full log cost per replica. Neither this compact upper nor the early heat, interacting construction or unrestricted relative loss has been obtained. This continues the common-normalization test in [the source record](sources256w.md) and the exact crossed list in CP142. Same-family working argument and [finite diagnostics](oriented256.py), no independent or formal verification.
