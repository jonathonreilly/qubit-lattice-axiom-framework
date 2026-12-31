# CV309. An ordinary two-circle test for the invariant component

31 December 2026 UTC. Working proof on [RV308](renyi308.md), [VP263 §§2–3](vac263.md), [VM263 §§2–4](median263.md) and [VG264 §§1–4](vacuum264.md), including their conditioning, reflection, angular and pressure hypotheses. Same-family reading and [exact scalar checks](collision309.py) only.

Use the ordinary four-dimensional pure isotropic Wilson SU(2) law of VG264, probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face and one common finite positive coupling on all volumes at each cutoff. At dyadic spatial side $n$ write $Z_t=\operatorname{Tr}R^t$, using both spatial halves, integrated time links and the actual Perron normalization. Let $w=n/64$ and $a=30/64$. Assume $n$ sufficiently large and
$$
                 Z_{30w}^2/Z_{60w}\le K<2.                         \tag{1}
$$
Then VM263 (1) and VG264 (2)–(4) hold with constants depending on $K$ and the imported geometric bounds. In particular for **every** stationary Gibbs law with joint invariant projection $\Pi$, and every raw square-integrable reading $f$ on a dyadic even $\ell$-cube, $\ell\le n$,
$$
              \operatorname{Var}(\Pi f)
                 \le C_K(\ell/n)^2\operatorname{Var}(f).
$$
At inverse spacing $m=o(n)$ this gives simplicity with the unselected volume-first, total, bounded-raw-norm, fixed positive-buffer matching of VG264 §3. It gives no positive lower edge. The physical tuning and all these matching inputs still have to be achieved together.

## 1. Force agreement also on a shorter circle

Since $Z_{32w}\le Z_{30w}\le Z_{30w}^2/Z_{60w}$, VM263 §§2–3 apply with constant $K$. Argue by contradiction to its first bound. Use $J=n/\ell\to\infty$, $|F|\le1$, the common median $c$, the simultaneous smoothed averages $Y_\sigma$ and $t$ with $Jt\to\infty$ as there. On the infinite law the invariant event $|\Pi F-c|>5t$ has positive probability, possibly vanishing. Put $V=\max_\sigma |Y_\sigma-c|$. On the ordinary $n^4$ torus the second norm of the difference of $V$ between any two cells is $O_K(J^{-1})$. The proof of VM263 (2) uses only that the shift difference kills the joint origin and has multiplier bounded by two, and the orientation list is finite.

Average the disagreement probability of the two indicators $\{V>t'\}$ over $t'\in[3t,4t]$. Its bound is the first norm of the difference divided by $t$. Sum over the fixed cell pairs and select one deterministic threshold with total disagreement $o(1)$. Thus $U=\{V>t'\}$ is symmetric, is rare on the stationary cylinder by VM263 (3), and has probability tending to one under the infinite law conditioned on the invariant event by VM263 (4). This works for varying stationary Gibbs laws by VG264 §§1–3.

Transfer disagreement to the ordinary $60w$ period at the same spatial side. Mark a slab of width $2w$ by disagreement of any two adjacent cells in it and let $B$ be its kernel in ordinary Perron units. Cauchy–Schwarz for the Hilbert–Schmidt product gives
$$
 |\operatorname{Tr} B R^{58w}|^2
 \le \operatorname{Tr}(B^*B R^{60w})\, Z_{56w}=o(1).                \tag{2}
$$
Indeed use $B R^{30w}$ and $R^{28w}$ in the trace. The first factor counts that mark and a reflected copy on the $64w$ circle, bounded by $Z_{64w}$ times the one-mark probability. The second is at most $K$. Translate the cut when necessary. A union over the fixed connected grid of cells gives agreement up to $o(1)$ in unnormalized mass on the shorter circle.

## 2. Pressure of the deleted law

Pass to limits along subsequences as in RV308 §1. Write $C=\lim n^4(P_n-P_\infty)$, finite by the bounded half-period heat. The marked one-cell kernel $K_U$ has $\liminf\|K_U\|\ge e^{-C/64}$ by VM263 §4. Delete $U$ from all spatial cells of one slab to get the symmetric nonnegative kernel $A$ with $\|A\|\to1$ by stationary rarity. Set
$$
 x=\lim(\operatorname{Tr}A^{30}-1),\qquad
 q=\lim(Z_{30w}-\operatorname{Tr}A^{30}).
$$
Both are nonnegative with $1+x+q\le K$. A column at one fixed position forces $q\ge e^{-a C}$ by the even trace of $K_U$. Apply VP263 (4) with $p=a$ on all three extensions. Starting at zero the upper recurrence is $d\mapsto(d+\log(1+x))/(1-a)$, giving
$$
       q\ge (1+x)^{-[(1-a)^{-3}-1]}.                                \tag{3}
$$
For hard deletion first take the infinite penalty limit at fixed cutoff in the finite-penalty inequality for $C_m$ as in RV308, using Hilbert–Schmidt convergence and normalizing the excited sum by $\|A\|^{30}$ before the cutoff limit. All four axes use the same event.

Write $L=A^{15}$ and $H=R^{15w}-L$. Both kernels are symmetric and pointwise nonnegative. Every mixed word of length four in the trace of $(L+H)^4$ requires a cell without $U$ and another with $U$. By (2) these terms are $o(1)$. We have $\operatorname{Tr}L^2\to 1+x$ with one squared eigenvalue tending to one, and $\limsup\operatorname{Tr}H^2\le q$ by pointwise positivity of the mixed quadratic traces. Hence
$$
                     \limsup Z_{60w}\le 1+x^2+q^2.                  \tag{4}
$$
Neither $H$ nor $A$ has been assumed positive semidefinite.

The exponent in (3) is less than $89/15$. For $u\in[0,1]$ the function $(1-u)^{30}(1+u^2)^{89}$ is at most one. Its logarithmic derivative on the interior has numerator $-208u^2+178u-30$ with roots $3/13,5/8$. At the second root use $3^{30}89^{89}<8^{30}64^{89}$. Thus $q\ge (1-\sqrt x)^2$. Consequently
$$
 (1+x+q)^2-2(1+x^2+q^2)
       =[(1+\sqrt x)^2-q][q-(1-\sqrt x)^2]\ge0,
$$
contradicting (1) by (4). This proves the bounded-reading step. The median amplification and comparison of mixtures in VG264 §§3–4 need only that step and the imported geometry. In particular the positive-band error $C(\ell E/m)^2$ in VG264 (3) must still be kept when passing the atom through fixed positive delays.

## 3. Exact read, controls and choice

In [L29 §1](lift29.md) use two **independent** ordinary circles of period $30w$, with opposite endpoints and arcs of $15w$. If $W$ is the ratio of crossed to original products of the two fully marginalized arc kernels, the bounded read $2W/(1+W^2)$ has mean $Z_{60w}/Z_{30w}^2$. Swapping endpoints has derivative $W^2$ and inverts $W$, so averaging gives expectation $E W$ and composing four arcs proves the identity. Thus a fixed margin **above one half** suffices. The negative log of the mean is exactly [BR308](bulk308.md)'s pressure observable. All Perron factors cancel. With exact draws and integrations, $r$ independent pairs cost $2r$ circles and have variance of the mean at most $1/(4r)$. Copying one pair or reusing a common frozen label need not yield any such reduction.

* On an abstract positive spectrum with weights $1,11/50,11/50$ at period $n/2$, (1) holds strictly but RV308 (1) fails. The scalar half-period collision test itself is still blocked by $x=1/3$, $q=(1+x)^{-7}$ in the old argument. These are scalar tests only.
* An extra frozen sign attains equality. Finitely many levels with a fixed positive physical edge pass (1) as $n/m\to\infty$. A single level of physical energy $(m/n)^{1/2}$ passes as well, while its fixed-interval retention tends to one. This is why (1) cannot replace the early pressure test or whole-complement loss.

**Decision.** Use a common observable on both scales. Bound its mean above one half by a fixed margin on the indicated compact aspect ratio and control its negative log per physical volume at low temperatures as in BR308. Neither actual Wilson upper, interacting totality nor full physical loss is proved. Main and open-PR searches for Wilson pressure, vacuum collision and Rényi returned no match. The external search on lattice vacuum and collision heat returned transfer and Gibbs material without this implication in the retrieved passages. No priority claim.
