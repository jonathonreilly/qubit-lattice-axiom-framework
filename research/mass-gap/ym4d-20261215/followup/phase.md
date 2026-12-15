# Phase doubling lowers the one-cube cost

This is a conditional reduction on the same ordered Wilson representative as the [December notebook](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md) §§226, 250–253, 415–417. Use (1017), Theorems 524 and 528, and the conclusion from (1676) in the proof of Proposition 791 with all its matching and continuum hypotheses. The single-cube estimate below is open on the physical trajectory. Constants are absolute and unevaluated.

On one spatial cube of side $s$ measure lengths in units of $s$. Let $e_i=s E_i$ denote the excitation energies including $e_1=0$, in increasing order with multiplicity, using infinity for absent positions. Write $M(v)=\sum_i e^{-v e_i}$ and $G=\log M(1/2)$. For any fixed integer $r\ge1$, either of these conditions suffices for the same gap conclusion as Proposition 791.
$$
 e_{r+1}\ge C(r^3+G).                                         \tag{F1}
$$

$$
 e_{r+1}\ge C(r+G)\quad\text{and}\quad 4e_r<e_{r+1}.          \tag{F2}
$$
The earlier one-box note gave a fourth power in (P2) and a linear bound with a residue hypothesis. Theorem 479 in the original notebook already gave a qualitative one-cube test.

## Two consequences of phase multiplication

Write $e(k)$ for the least excitation energy at integer momentum $k\in\mathbb Z^3$ and $e_{\rm mov}$ for the infimum over $k\ne0$. By (1097), $e(jk)\le j^2e(k)$ for integer $j$ whenever $e(k)$ is finite. This follows there by replacing the phase of a transfer eigenfunction by its $j$-th power while retaining its modulus, then passing to the ordered limit. In particular
$$
 e_{r+1}\le \lceil r/2\rceil^2 e_{\rm mov}.
$$
Indeed the multiples with $|j|\le\lceil r/2\rceil$ give at least $r+1$ distinct labels for each nonzero $k$. If $4e_r<e_{r+1}$, every leading position is stationary. A nonzero $k$ occurring among them would force $2k$ among them, and hence infinitely many distinct labels by iteration. This strict factor four is attained for the abstract list $e(k)=k^2$ on $\mathbb Z$ at $r=3$. The arguments require integer labels without periodic aliasing.

## Direct transfer to (1676)

Set $v=5/8$, $t=3/4$. Under either test the omitted sum at $v$ is at most $\exp(G-e_{r+1}/8)\le1$. Thus $g=\log M(v)\le\log(r+1)$. By the preceding observations $E=\min(e_{r+1},e_{\rm mov})\ge Cr$ in both cases.

Fix once and for all a sufficiently large prime $p\ge p_*$ and the constants of §415, taking $C_1\ge p$ there. Set $n=pt$. Increase each spatial side once from $1$ to any target in $[n,Rn]$, keeping the other sides fixed during each change. For one such change to $y$ the new log count at $v$ and the new minimum obey
$$
 g'\le\frac y{1-v}g,\qquad
 E'\ge\frac{1-v}{y-v}E-\frac{g}{1-v}.
$$
Indeed crossing and monotonicity of the crossed heat count bound the new log count by $g+(y-1)\kappa(v)+v\kappa(1)\le g+(y-1+v)\kappa(v)$ after the two-axis subtraction, and $(1-v)\kappa(v)\le g$. The second bound uses (1017) with that same subtraction, including Theorem 524 for the list restricted to $k\ne0$. Missing positions remain missing. The three changes therefore give $g_{\rm final}\le C_p\log(r+1)$ and $E_{\rm final}\ge c_p E-C_p\log(r+1)$ for fixed positive constants. At $t$ each of the ordinary tail and the entire moving sum is bounded by
$$
 \exp(g_{\rm final}-(t-v)E_{\rm final})\le e^{-C_* r}
$$
upon choosing $C$ large enough. This proves (1676) throughout the required rectangle, since each nonzero-residue sum is bounded by the moving sum. Start the proof of Proposition 791 after Lemma 788. The prime stays fixed through all enlargements. All physical sizes here are fixed before passing to the ordered limits.

## Short proof of the earlier three-sum criterion

This also corrects the earlier note's statement about needing (1667) for (P4). For $Z_j=Z(js/4;s^3)$, $j=2,3,4$, with common exponential normalization in time, let $H=Z_2^2/Z_4$, $D=H(1-Z_3^2/(Z_2Z_4))$. Assume $D\le e^{-C_2 H}$ for a sufficiently large absolute $C_2$. Write $x_i=e^{-e_i/4}$ and $m_j=\sum_i x_i^j$. The ratios are unchanged with $m$ in place of $Z$. For $b=m_3/m_4$,
$$
 1\le m_2\le H,\qquad
 \sum_i x_i^2(1-bx_i)^2=m_2-m_3^2/m_4\le D.
$$
The leading term gives $1\le b\le1+\sqrt D\le3/2$. Let $r$ count $x_i>1/2$. Then $1\le r\le4H$, $e_r<4\log 2$ and $\sum_{i>r}x_i^2\le16D$. Hence $e_{r+1}\ge2\log(1/(16D))$, interpreted as infinity at zero defect. Since $G=\log m_2\le H$, both inequalities in (F2) follow. This proof uses (1097) in place of the curvature-to-translation comparison (1667).

The exact controls in [phase.py](phase.py) check the orbit counts, the strict boundary, finite cyclic aliasing and the elementary moment identities. They do not test the matched construction or its Wilson estimates.
