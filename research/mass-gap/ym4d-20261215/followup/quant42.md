# QB42. Quantitative cost of a hidden vacuum

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, bitaxis42 and lead42. Same-family extension of [BF42](freeze42.md), using [TR42](tensor42.md), [PL42](plane42.md) and [AX42](critic42.md). Use exactly BF42 §1, including the strict slack in $E$, the order of limits, the ordinary Perron-normalized physical heat of pure isotropic Wilson SU(2), $A=A_L=1+\log Z_{2u}=o(L)$ at $2au\sim C_*\log L$, $T=L/A$. No later heat input in (1).

## 1. Statement and consequence

If $A\le L^{\delta+o(1)}$, $0\le\delta\le1$, for every fixed $0<E<(3-\delta)/C_*$ and every bounded word $F$ as there,
$$
 \boxed{\quad\int_{[0,E]}\min(Tx,1)\,d\nu_g(x)
                                    \ \lesssim\ \frac{1}{\log\log T}.\quad} \tag{1}
$$
The constants may depend on the slack and the physical support bounds. This gives tightness in energy units $1/(T\log\log T)$, including the possibility of an atom at zero. In particular the mass of $[\epsilon_L,E]$ vanishes whenever $\epsilon_L T\log\log T\to\infty$.

For **centered** words, if the band has mass at least $b>0$ along a subsequence, there must be a nonvacuum cutoff eigenvalue of $H$ at most $C_b/(T\log\log T)$ there. Indeed (1) and Markov leave positive mass below that level, and positive-time heat is trace class. Thus
$$
                  Z_{n/2}-1\ \ge\ \exp[-C_b A/(2\log\log T)] .      \tag{2}
$$
Consequently a sufficient condition, in addition to the short heat, is
$$
             \frac{\log\log T}{A}\log\frac{1}{Z_{n/2}-1}
                                     \longrightarrow+\infty .        \tag{3}
$$
Examples include $A=O(\log\log L)$ and $Z_{n/2}\to1$, or $A=o(\log\log L)$ and $\limsup Z_{n/2}<2$. Under totality and positive-time Gram matching this removes every extra vacuum and gives the physical lower edge $(3-\delta)/C_*$ as in BF42. The first example permits a fixed power of $\log L$ for $Z_{2u}$ itself. Neither the short nor the long pressure has been established on an interacting matching. This estimate controls the absolute weight of a fixed local mark. It gives no uniform relative bound on cutoff states with arbitrarily small overlaps.

## 2. A quantitative approximate bit

Below $O(T^{-c})$ may use different strictly positive exponents at successive occurrences. Put $J=\lfloor T^\alpha\rfloor$ for $\alpha>0$ sufficiently small. For clarity choose $20\alpha<\min(1,3-\delta-C_*E)$. Use the **finite** TR42 (6) under the heat hypothesis (7). Its subpower example need not apply at this choice of $J$. Take $b_x=b_y=2u$, averaging number $t=J^2$, $1/\rho=4t$, and $s\asymp 200wt^4$ there. The count is $\gtrsim L^3/(t^5\log^2 L)$, $B$ there is $O(t^7/T+1/t)$ and its $\epsilon$ is at most
$$
 L^{-(3-\delta-C_*E)/2+o(1)} t^{9/2} .
$$
Thus $\int_{[0,E]}(1-W_{J^2})d\nu_g=O(T^{-c})$, also after centering, rescaling and restoring the constant. As in PL42 §2, $W_{J^2}(x)=O(J^{-1/2})$ on $x\ge J^{-3/2}$. With $G$ the average of $J$ actual shifts in BF42 §3, the pairing with $Y$ loses at most $O(J^{-1/2})$ below that threshold and the TR42 bound on $\|G\|_2^2$ costs $O(J^{-1/2}+1/(JE))$. Hence
$$
                          \|G-Y\|_2\lesssim T^{-c}.                  \tag{4}
$$
For any spatial shift of physical size at most $2\sqrt T$, use the proof of PL42 (6) with $B\sim T^{3/4}$ there and $0<e<\min(E,1/C_*)$. The three errors there are respectively $O(T^{-1/2})$, $O(T^{-1/4})$, and $L^{(C_*e-2)/2+o(1)}T^{-1/8}$. Discard $[e,E]$ at the power cost just proved. This gives $\|G-U_\ell G\|_2\lesssim T^{-c}$ at all these shifts.

Take one common public threshold $z$ uniformly on $[-1,1]$ and the true bit $2\,1_{\{G>z\}}-1$. Every entropy below is computed **at fixed threshold** and then integrated. In particular the extra public variable is never charged once per row. Integrated probability of disagreement of two such bits is half the mean absolute difference of the corresponding readings. This uses $|G|\le1$.

## 3. Grid entropy at small spacings

Use the row in time and the two spatial axes $x,y$ of BF42 §3. At any spacing $s$ in steps with $4r\le s$, $as\le T/128$, $r=O(Jh)$ containing the temporal extent in its interior, take $N=2\lfloor n/(16s)\rfloor+1$ and $M\asymp L/\log L$ transverse rows along $x$. Here $N\gtrsim A$. In $y$, let $b$ be even with $ab\sim\sqrt T$ and reflect the grid at gap $d=\max(b,2u)$ in the convention of BF42 (6). Both cyclic gaps accommodate $2u$. Its innovation estimate gives
$$
                \overline C(d)\lesssim\sqrt{\log L/L},
$$
now averaging also over the common threshold. By the same site RP interpolation,
$$
 \overline C(b)\le 4^{1-b/d}\overline C(d)^{b/d}
                 \lesssim\exp[-c\min(\log L,\sqrt T)]
                 \lesssim T^{-c'} .
$$
In the midpoint pairing the **negative** shift $-(2h+2+b)$ of the unreflected bit has integrated error $O(T^{-c})$ by (4) and its spatial bound. Average Cauchy yields this type of bound on the mean squared innovation. The inequality $h_2(p)\le C\sqrt{p(1-p)}$ now gives $H_{\rm Sh}(\sigma)/(MN)=O(T^{-\kappa})$ after threshold averaging, for some fixed $\kappa>0$ independent of $s$. Split by rows as in BF42 (5). Thus
$$
                h_s\le C(as/T+T^{-\kappa}),                         \tag{5}
$$
where $h_s$ denotes the integrated entropy per transition. BF42 (3) still holds for integrated $q,h_s$, by including the threshold in the law of the conditional flip probability before the weighted Jensen step.

## 4. Exact dyadic recurrence

Choose $0<\gamma<\min(\kappa,1-\alpha)$, $m_0=\lceil T^{1-\gamma}/a\rceil$, $m_j=2^j m_0$, $s_j=2r+m_j$. Stop at the last $K$ with $as_K\le T/128$. Thus $K\asymp\log T$, $as_K\asymp T$, $2s_j-2r=s_{j+1}$, and $s_0\ge4r$ eventually. Write $c_j=Tq(s_j)/(a m_j)$. Equations (5) and BF42 (3) give for $j<K$
$$
           c_{j+1}\le c_j(1-e^{-C/c_j}),\qquad c_1\le C .
$$
This includes $c_j=0$ by continuity. If $c_K>0$, monotonicity gives
$c_K\le C\exp[-(K-1)e^{-C/c_K}]$.
Were $c_K\ge2C/\log K$ for large $K$, this would force $c_K\le C e^{-(K-1)/\sqrt K}$, a contradiction. Therefore $q(s_K)\lesssim1/\log\log T$. Two transitions and the integrated threshold identity imply $\mathbb E|G-U_{2s_K}G|\le4q(s_K)$. By boundedness, (4) and time transfer,
$$
   2\int_{[0,E]}(1-e^{-2as_K x})\,d\nu_g(x)
                    =\|Y-U_{2s_K}Y\|_2^2\lesssim1/\log\log T .
$$
This proves (1). An arbitrary number of exact replicas would multiply all entropy costs. The proof used one field and public deterministic placements for each separate estimate.

## 5. Tests and limitations

At energy $1/T$ with order-one mark weight, the left side of (1) is bounded below, including for the escaping spectral example of PL42. A single level at $1/(T\log\log T)$ passes (1) at the level of orders and reproduces the scale in (2). A level $o(1/L)$ can pass (1) with order-one weight when $A\gg\log\log T$ and makes (3) fail. These are scalar controls. They have no claimed Wilson realization. An exactly shared bit costs no flip entropy at any scale. The genuine massless and gapped free heat controls of BF42 still distinguish the initial hypothesis. The logarithms are limiting costs, with no finite numerical edge asserted.

The [diagnostic](quant42.py) and [output](QUANT42.txt) check finite arithmetic, including the shared threshold, padding and a saturating numerical recurrence. These calculations use the BF42 search and source record, with one public threshold shared by every reflected placement in a comparison. No sampling or independent verification. Next seek an upper bound on $Z_{n/2}-1$ relative to the short heat as in (3), with both on the same sequence. A uniform power saving in $T$ for (1) would be stronger, but does not follow just from treating conditional variance as binary entropy.
