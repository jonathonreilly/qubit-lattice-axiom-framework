# RE175i. A wider rate obstruction and a wider identified window

23 December 2026 UTC. OpenAI Codex. Working argument using [SW175i](split175i.md), [LT174i](late174i.md) and the sources specified below. Independent review open. These are restrictions on the possible running and matching. They do not supply the positive rate.

## 1. Claims

For each fixed $0<\sigma<1/72$ put $p=1/2+\sigma$. For ordinary pure isotropic Wilson SU(2) in four dimensions we obtain
$$
 \boxed{\quad \gamma_\beta\le C_\sigma\beta^{-p},\qquad
             (3-\delta_\beta)/C_\beta\le C_\sigma\beta^{-p} .\quad}          \tag{1}
$$
Use precisely LT (1)'s endpoint-rate, FR62 (7), CI62 (3) and CR62 (2) rate conventions. At every fixed sufficiently large coupling take both even sides sufficiently large, with no aspect constraint. In particular $\liminf m_\beta\gamma_\beta>0$ requires $\liminf\log m_\beta/\log\beta\ge37/72$. Indeed for every smaller fixed $p$ the physical rate would require $m_\beta\ge c_p\beta^p$. There is no claim at the endpoint $37/72$.

At $m\to\infty$, $m=O(\beta^p)$, taking the thermodynamic limit of even periodic cubes at fixed coupling first, [GL175i (1)–(7)](law175i.md) hold, with the same assumptions on the scales of the readings. In particular one fixed bounded gauge-invariant local reading in the refinement limit has a nonzero $t^{-12}$ connected tail. This result concerns the specified fields only. It does not put a gap upper on all interacting continuum constructions.

## 2. Transfer of the score bound

Take $K,L$ as in SW, $\lambda=36\sigma$, choose $0<\rho<\min(0.01,1/2-\lambda)$. For the rate claim take $J$ the dyadic floor of $\beta^p$, so $J\le C K^{18+\lambda}$. Use the compactness step of LT §2 for the finitely many needed rectangles at fixed $\beta$. This works also for every larger period and spatial side past the threshold. No probabilistic comparison to an infinite-volume correlator at the final time will be made.

For $r\ge1/\epsilon$ the deterministic mask square divided by $J^3r$ costs $O(d_r^2)$, and (2) of SW has that cost as well. Restoring $\theta^2 J^3r$ gives $O(J/r)$ for the second norm of $T$. At smaller $r$ use the frozen estimate in [FH173i §4](four173i.md), with bounded fourth norm for the unit frame gradients by SW's rectangle hypothesis. The two derivatives of the partition and the reflected splitting of [JM173i §6](adapt173i.md) therefore give JM (1), also with the self-contained fixed-fraction slabs. Neither the active initial row nor its divergence changes.

For the fourth moment and the finite maps in FH (1), in FH (7) use $R_0\le C K^{9.3}$, $\epsilon J\le C K^{0.5}$. The longer parallel walk adds at most $O(L)$ to the parallel derivative row, absorbed by $R_0$, and still uses no moving parallel columns. All transverse derivatives are unchanged. Thus
$$
 \|D\|_{\rm HS}\|E\|_{\rm HS}\le C K^{1+9.3-18+4}=C K^{-3.7},\quad
 \|F\|_{\rm op}\le C K^{0.5-18+3+9.3}=C K^{-5.2},\quad
 \|F\|_{\rm HS}\le C K^{2.5}.                                               \tag{2}
$$
Here is a detail needed for this change of powers. Bounding the cubic log remainder by the operator norm of the **whole** perturbed matrix times its squared Hilbert–Schmidt norm would no longer suffice. First remove the Schur term $-t^2 B_w E B_v D$ of FH §5 at trace-norm cost $O(K^{-3.7})$ uniformly on $|t|\le2$. Indeed $I+tB_w F$ has bounded inverse by (2), and the logarithm of the residual determinant is bounded by twice its perturbation trace norm by the convergent trace series. Both factors are invertible and the real maps are diffeomorphisms by the same degree argument. Now the cubic and higher cost for $tB_w F$ alone is $O(K^{-5.2+5})$. The first trace change due to $B_w-I$ is bounded by $C J^2\theta\epsilon K^3 K^{2.5}=O(K^{-12})$ and the second by $C\theta\epsilon K^3 K^5$. Cauchy's estimates give bounded higher log derivatives, retaining the actual second derivative for SW. The action bounds $C\beta J^4(\theta^3\epsilon(1+K^3)+\theta^4)$ are bounded as well. FH §6's fourth partition derivative and conditional splitting give FH (1).

Use [LM173i §2](motion173i.md) with averaging length $\lfloor J^{1/16}\rfloor$. Here $\epsilon\le C J^{-36/37}$. The extra crossing costs there are absorbed because
$$
      3/2+2/16<72/37,\qquad 1+2/16<72/37.
$$
The outer derivative now needs $2-1/16<72/37$, which holds, whereas $2-1/20$ would be too large. The higher-order term needs only $3/2<72/37$. The direct insertion error $O(\epsilon J^{3/4}+\epsilon L+\epsilon K^2)$ vanishes and the row zero is identical. Thus LM (1)–(2) hold. The reading itself has not been averaged in a new direction.

## 3. Positive mass at the short lag on the actual torus

The preceding inputs give [PE173i (1)–(5)](edge173i.md), [DM173i (1)](mixture173i.md) and [NL173i (1)](noise173i.md) on these tori, with their integer split and lag conditions. Specifically the fixed small fraction and its sixteenth in PE §2 use the short slabs above. The positive spectral sum there is extrapolated **on the same torus**. In DM and NL the inputs for each peeled arm are FH (1), unchanged initial-row derivatives, the support and the short lag lower. The enlarged stencils stay in the same frame box by the $10L$ strips and the fixed spatial margins. No inverse power of the signal is absorbed into the constants.

For example take $n=4d=2B$, $k=d$, $N=3s^3$, and $G$ the log heat in Perron units. With the notation of PE and NL the bounds give
$$
 j(0)\ge c\beta J^{-4} e^{-CB/J},\qquad
 G_B\ge G_B+G_{3B}-2G_{2B}\ge cN J^{-3}e^{-CB/J},                         \tag{3}
$$
and each of the two integrated noise costs of NL on $[0,T]$ is at least
$c J^{-3}\min(1,\beta T/J)e^{-CB/J}$. The first heat inequality uses monotonicity and nonnegativity. Fix $\beta$ before sending $B,s$ to infinity. Dividing the integrated lower by a duration proportional to $B$ leaves its exponential rate unchanged, including for the iterated side limit. For CR62 put $B\sim C_\beta\log s$ as in LT §3. This proves (1).

## 4. Field identification at the wider tuning

For a fixed multiple of $m$, all the powers above apply in the fixed-coupling thermodynamic laws. In [MX175i](mixed175i.md) when $\epsilon m$ stays bounded below, take a frame box of fixed multiple large enough for SW. If necessary work on a subsequence with a smaller fixed lower bound, allowing constants in $d_m=O(1)$. For $\epsilon m\to0$ the uncorrected argument there already applies. For corrected profiles replace the bulk error of MX §2 by SW (2), whose ratio to $d_m^2$ tends to zero. In the mixed trace $O(L)$ in the path count is absorbed as before. The longitudinal coordinate restriction of MX §3 concerns distance from the fixed transverse **plane**, so the $L$ steps on this plane do not enlarge it. Even using $L$ in place of $K$ in the insertion factor still gives $o(1)$. All other parts of the averaging and response proof are unchanged.

For [AV174i](planar174i.md) on the volume-first law, the original rectangle power $0.51$ gives
$$
        0.51+5/6-36/37<0.38.
$$
Thus the planar bound now costs $C_q\epsilon J^{0.38}$ in every fixed finite norm by [SP174i §1](space174i.md). The relative errors in SP (5) are $O(\epsilon(J^{0.88}+J^{0.75}))=O(J^{-0.09})$. The connector replacement costs $O(\epsilon J^{0.89})=O(J^{-0.08})$. Hence use $0.08$ as the final vanishing exponent in the spatial modulus. The dyadic continuity proof uses correspondingly larger fixed moments. In [UC175i §3](ceiling175i.md) the outer tensor costs $O(\epsilon m^{0.38})=o(m^{-1/2})$, the higher term is still $o(m^{-1})$, and the telescoping comparisons of UC §4 vanish for each fixed number of terms. This proves UC (1) in the new range. The equality and law argument in GL uses no further power comparison.

The extra reach over LT uses the two different smoothing lengths, the split product estimate and the retained trace-norm perturbation. There is still no quantitative threshold on the torus sides, or extension here of the simultaneous refinement in XR174i §1.
