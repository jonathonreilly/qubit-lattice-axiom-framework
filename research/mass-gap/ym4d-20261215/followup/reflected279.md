# RF279. Replacing the Wilson seam cost by a thermal correction

29 December 2026 UTC. Working estimate and [checks](reflected279.py). Use [SG279](matching279.md) for folding, [SP278](alternative278.md) for signed products, [SH170i](heat170i.md) for the quantitative heat input and [GP274 §4](match274.md) for the static consequence. Same-family reading only. No empirical premise.

## 1. A smaller price at the prescribed side

Use the ordinary periodic four-dimensional isotropic Wilson SU(2) law $W_s$ on the four-cube of even side $s\ge8$, Haar probability and face cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive square, $0<\beta<\infty$. Let $V=s^4$, $I_s$ the raw partition and $p_\infty$ its infinite log pressure per site. Write
$$
 E_s=\log I_s-Vp_\infty,\qquad
       0\le E_s\le C\log(1+\beta)\,s^{3-p},\qquad p>0.215 .             \tag{1}
$$
Pass successively to infinity in the four directions, dividing the log partition by volume before each limit. The first difference is $s^{-4}\log\operatorname{Tr}R_s^s$ with $R_s=T_s/\|T_s\|$, both spatial half actions and integrated time links. Use the even periodic cube bound of SH170i §4. Each remaining difference is a limit of $A_1(s)/s$ there, since one direction is already infinite. Use the uniform estimate for both finite spectator periods in SH170i (1), then take the required spectator limits. This identity for $A_1$ is in [IH168i §5](heat168i.md). Deleting faces across a tiling by boxes in any subset of long directions gives log pressure per site errors bounded by $C\beta$ times the sum of inverse tile lengths in those directions, with vanishing remainder as the long sides grow. Thus the indicated partial limits agree.

For a real continuous gauge-invariant local mark $F$ bounded by one fitting a closed cube of integer side $b$, let $P=2b\le s/2$, $q=\lfloor s/P\rfloor$, $B=q^4$ and $h=F-W_s F$. Let $G_P$ consist of $q$ equally spaced centers at pitch $P$ in each direction, up to translation. Put $R_P(t)=\max_{\pm}\log W_s\exp(\pm t\sum_{z\in G_P} h_z)$. For every translation-invariant Gibbs law $\mu$ at the same coupling,
$$
            \boxed{tB|\mu h|\le E_s+R_P(t),\qquad t>0.}                \tag{2}
$$
Reflection invariance of the mean uses [CU52 (1)](continuum52.md) at each fixed cutoff. Apply that estimate to the odd part, take expectations, let the number of copies grow, then decrease its tolerance. No uniformity in the moving-operator norm is needed. Section 3 needs no such input.

## 2. Reflect before passing to large volume

In each axis of a cell of length $s$ put $2q$ consecutive slabs of width $b$ and one empty gap of length $r=s-2qb$. Fill the product of active slabs by one copy of $h$ in each box with successive reflections in the bounding axial planes. Use the usual inversions of reflected links, with the whole reading reflected. Let $S$ be the sum. Repeat this same cell on the torus of side $ns$.

For either real sign of the tilt $w$, the raw partition with exponential of the repeated sum satisfies
$$
              I_{ns}(w)^{1/n^4}\le I_s(w).                           \tag{3}
$$
In one axis let $A$ be the occupied slab kernel, including the whole array in the other axes, and $D$ the empty one-step Wilson transfer. Each kernel has the spatial halves at both ends and integrates intervening links. A reflected slab contributes $A^*$. Boundary readings can include both endpoint rows. Multiplication integrates a shared row just once. $D$ is positive semidefinite by the quaternion exponential Gram series and gauge projection as in SG279. With $Y=(AA^*)^q$,
$$
 \operatorname{Tr}\big[(Y D^r)^n\big]
       =\operatorname{Tr}\big[(D^{r/2}Y D^{r/2})^n\big]
       \le \big(\operatorname{Tr}[Y D^r]\big)^n .
$$
The middle positive operator is trace class by the bounded slab kernel. Use identity for $r=0$. The square root for an odd gap asserts no fractional-length path. This reduces one side to $s$ and preserves transverse repetitions. Repeat in each axis. The argument works also for a product of finitely many uncoupled fields with a coupled bounded source in the slab.

Apply the entropy inequality against $W_{ns}$ to the restriction of $\mu$ to the large box, identifying sites periodically. Its relative entropy costs $O(\beta(ns)^3)$ by the original Wilson seam argument of SP278 §2. Only the outer seam of the large box changes. At fixed $s$ the fraction of marks on it goes to zero. Divide by $n^4$, take $n\to\infty$ and use (3). For the sign of $\mu h$ and $|w|=t/16$ this gives
$$
                 t B|\mu h|\le E_s+\log W_s\exp(w S).
$$
Split the sixteen parity classes of the occupied cells by Hölder. Each class is a full $G_P$ of one orientation, up to reflection and translation of the torus, so the last log is at most $R_P(t)$. The gap preserves the original pitch when $P$ does not divide $s$. This argument gives no such saving for a prescribed nonstationary pinned exterior.

Set $m=m_N$, $\beta=x_N$ on [UV235](outside235.md) with $s=8\lceil m^5/8\rceil$. Use any fixed GP274 reading with the support slack of SG279 §2, $P\asymp_i m$. Take the even order
$$
         k=2\left\lceil \log(1+\beta)s^{3-p}/2\right\rceil.            \tag{4}
$$
Thus $k/B=O_i(\log(1+\beta)m^{-1-5p})$ and $E_s=O(k)$. If the absolute $k$th root of the signed distinct-subset average $D_{i,k}$ of SP278 (2) has liminf zero, the $k$-norm of the grid mean goes to zero on a further subsequence by SP278 (1). For each fixed $a>0$ choose $t=ak/B$. By [SG279 (5)](matching279.md) we get $R_P(t)/(ak)\to0$ there. Equation (2) bounds the limsup of the supremum of $|\mu h|$ by $C/a$. Send $a$ to infinity. As in SP278 §2 this suffices separately for each fixed test along a common matched subsequence to rule out two positive limiting tails of that coordinate. Conditional on the inputs there it gives simplicity on the HM273 match. The order in (4) is $o(\beta s^3)$ with the same four-cube, mark and one-field sampling. The upper on $D_{i,k}$ is open.

## 3. Smaller tilt for the four-field test

Use the GP274 list, weights $p_i$, included indices, translated four-field score $Q_z$ and normalized log moment $J_m(u)$ on side $s$. Take centers $C$ inside one half-side cube far enough from its boundaries that every included mark is contained in that cube. Thus $|C|\sim V/16$ by the radius bound $O(m\log m)$. For any two translation-invariant Gibbs laws $\mu,\nu$,
$$
 \boxed{\sum_i p_i^2|\mu F_i-\nu F_i|^2
 \le\frac{16V}{|C|}\left(J_m(u)+\frac{4E_s}{uV}\right),\quad u>0.}     \tag{5}
$$
The sum uses included indices. In (3) take one slab per half period in each axis, $r=0$. Reflect the whole $\sum_{z\in C}Q_z$ into the other fifteen boxes. Apply the large-box entropy comparison to $\mu\otimes\nu\otimes\mu\otimes\nu$ with $w=u/16$. The unreflected contribution to its mean is $|C|$ times the left side of (5). Each other reflected mean is nonnegative by independence of the two identical pairs. Hölder over the sixteen boxes bounds the log moment on the small torus by
$\log W_s^{\otimes4}\exp(u\sum_{z\in C}Q_z)$. This is at most $uVJ_m(u)$, since expanding the exponential gives nonnegative coefficients for each ordered tuple of included indices and locations. Each expectation is the square of the same real moment on the first two fields. Boundedness ensures absolute convergence. The ordinary raw correction is $4E_s$. This proves (5) without symmetry of the individual Gibbs means.

In particular one can now take **$u=m^{-6}$**. The error inside parentheses is $O(\log(1+\beta)m^{1-5p})=o(1)$ on UV235. The old boundary term $\beta/(su)$ diverges here. On SP278 (4) the unavoidable lower at this tilt is $c m^{-2}$, compatible with vanishing. In the squared-product sufficient test SP278 (3), use $U=uV$ and the even order just above $U$. Its proof only needs the stated expansion, $U\to\infty$ and $k/B_i\to0$, now $O_i(m^{-2})$ for each fixed mark. Neither argument supplies the pressure upper itself.

**Decision.** For the static test prefer (4) because it needs only one signed product and even fewer factors than $m^{-6}V$. Keep (5) when the four independent fields permit a positive expansion. These improvements concern stationary laws. They do not put the smaller error into [JD279 (1)](joining279.md) for every boundary, or [SG279 (1)](matching279.md) for arbitrary masks. In the finite controls the two-site sign law uses opposite-to-equal weight ratio 30. Ratio 3 did not reverse the one-pair comparison at the chosen tilt. A common static sign with two equiprobable phases has a grid mean of absolute value one and a four-field pressure tending to four for $uV\to\infty$. It fails both sufficient tests. The moving ultraviolet estimate does not settle the fixed readings. For the full physical edge retain [LD279 (4)](longer279.md), including the massless control there. Nontrivial total identification, unselected simplicity and a physical gap are open.

The reflection argument uses the transfer conventions and the Biskup comparison cited in SG279 §5. It retains each empty gap in every period of the large torus. The unperturbed cost alone uses SH170i. A default branch search for Wilson reflected source seam pressure signed repeated Gibbs returned no match. No priority or verification claim.
